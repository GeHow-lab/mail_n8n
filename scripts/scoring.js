'use strict';
/*
 * Scoring engine for the Support Email Triage demo. This file is the ONLY implementation of the
 * rules in docs/contract.md section 5. scripts/check_data.py calls it as a subprocess; the S4
 * scoring workflow copies the PURE FUNCTIONS part into a Code node unchanged.
 *
 * PURE FUNCTIONS: plain JavaScript, no require, no file or network access, no globals beyond
 * what every JavaScript engine has. Regular expressions are compiled with the flag "i" only
 * (no "u", no "g" on condition patterns), so:
 *   \d  is exactly [0-9]
 *   \w  is exactly [A-Za-z0-9_]
 *   \b  is a position between a \w character and a character that is not \w (or the text edge);
 *       letters such as "é" are NOT \w characters here.
 *   "i" folds only the ASCII letters A-Z / a-z for the ASCII-only patterns this file accepts.
 *
 * CLI (Node only, at the bottom): node scripts/scoring.js < jobs.json > results.json
 */

// ---------------------------------------------------------------- PURE FUNCTIONS (start)

// Characters replaced one-for-one before matching (contract 5.3, rule 1).
var SCORING_CHAR_MAP = {
  '‘': "'", '’': "'",           // left / right single quotation mark
  '“': '"', '”': '"',           // left / right double quotation mark
  '‐': '-', '‑': '-', '‒': '-', '–': '-', '—': '-', '―': '-',
  '−': '-'                           // hyphen, non-breaking hyphen, figure dash, en dash, em dash, horizontal bar, minus sign
};

// Characters treated as spacing (contract 5.3, rule 1). Every run of them becomes one U+0020.
var SCORING_SPACE_CHARS = [
  '\u0009', '\u000A', '\u000B', '\u000C', '\u000D', ' ', ' ', ' ',
  ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ', ' ',
  ' ', ' ', ' ', ' ', '　', '﻿'
];

function normalize(text) {
  var s = text === null || text === undefined ? '' : String(text);
  var out = '';
  var pendingSpace = false;
  for (var i = 0; i < s.length; i++) {
    var ch = s.charAt(i);
    if (Object.prototype.hasOwnProperty.call(SCORING_CHAR_MAP, ch)) ch = SCORING_CHAR_MAP[ch];
    if (SCORING_SPACE_CHARS.indexOf(ch) !== -1) { pendingSpace = true; continue; }
    if (pendingSpace && out.length > 0) out += ' ';
    pendingSpace = false;
    out += ch;
  }
  return out; // leading and trailing spacing is dropped
}

// Case folding: only A-Z become a-z. Nothing else changes.
function asciiLower(s) {
  return s.replace(/[A-Z]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) + 32); });
}

// A pattern must be printable ASCII, and the only group openers allowed are ( (?: (?= (?! (?<= (?<!
function checkPattern(pat) {
  if (!/^[\x20-\x7E]*$/.test(pat)) return 'pattern has a character outside printable ASCII';
  for (var i = 0; i < pat.length; i++) {
    var c = pat.charAt(i);
    if (c === '\\') { i++; continue; }          // skip the escaped character
    if (c === '(' && pat.charAt(i + 1) === '?') {
      var m = pat.slice(i).match(/^\(\?(?::|=|!|<=|<!)/);
      if (!m) return 'unsupported group "' + pat.slice(i, i + 4) + '" (only (?: (?= (?! (?<= (?<! are allowed)';
    }
  }
  return null;
}

/*
 * One cell -> list of conditions. Throws Error with a readable message if the cell is invalid.
 *   column: 'must_include' or 'must_not_include' (trk: is allowed only in must_not_include)
 * Condition objects:
 *   { kind: 'any', alts: [..], label }            plain alternatives separated by |
 *   { kind: 're',  re: RegExp, label }            re:<pattern>
 *   { kind: 'trk', allowed: null | '48213097', label }   trk:none or trk:TRK-<digits>
 */
function parseConditions(cell, column) {
  var text = cell === null || cell === undefined ? '' : String(cell).trim();
  if (text === '') return [];
  var parts = text.split(';');
  var out = [];
  for (var i = 0; i < parts.length; i++) {
    var c = parts[i].trim();
    if (c === '') throw new Error('empty condition (two ";" in a row, or a ";" at the start or end)');
    if (c.indexOf('re:') === 0) {
      var pat = c.slice(3);
      if (pat === '') throw new Error('"re:" with an empty pattern');
      var bad = checkPattern(pat);
      if (bad) throw new Error(bad + ': ' + c);
      var re;
      try { re = new RegExp(pat, 'i'); } catch (e) { throw new Error('pattern does not compile (' + e.message + '): ' + c); }
      out.push({ kind: 're', re: re, label: c });
    } else if (c.indexOf('trk:') === 0) {
      if (column !== 'must_not_include') throw new Error('"trk:" is only allowed in must_not_include: ' + c);
      var v = c.slice(4).trim();
      var allowed;
      if (v === 'none') allowed = null;
      else if (/^TRK-[0-9]+$/.test(v)) allowed = v.slice(4);
      else throw new Error('"trk:" must be followed by "none" or "TRK-" plus digits: ' + c);
      out.push({ kind: 'trk', allowed: allowed, label: c });
    } else {
      var alts = c.split('|').map(function (a) { return a.trim(); });
      for (var j = 0; j < alts.length; j++) {
        if (alts[j] === '') throw new Error('empty alternative: ' + c);
      }
      out.push({ kind: 'any', alts: alts, label: alts.join('|') });
    }
  }
  return out;
}

// Tracking numbers in a normalised text: digits only, in order of appearance.
//   1) "TRK" followed by any of space - # : and then digits (any length): TRK-48213097, TRK 48213097, TRK#48213097
//   2) "tracking" [number|no|no.|code|id|#] [is] [: #] followed by 6 or more digits: "tracking number is 123456789012"
function findTrackingNumbers(normText) {
  var found = [];
  var r1 = /\btrk[ #:\-]*([0-9]+)/gi;
  var r2 = /\btracking(?: (?:number|no\.?|code|id|#))?(?: is)?[ :#]*([0-9]{6,})/gi;
  var m;
  while ((m = r1.exec(normText)) !== null) found.push({ at: m.index, digits: m[1] });
  while ((m = r2.exec(normText)) !== null) found.push({ at: m.index, digits: m[1] });
  found.sort(function (a, b) { return a.at - b.at; });
  return found.map(function (f) { return f.digits; });
}

// Does one condition match a text? The text is normalised here.
function conditionMatches(cond, text) {
  var t = normalize(text);
  if (cond.kind === 'any') {
    var tl = asciiLower(t);
    for (var i = 0; i < cond.alts.length; i++) {
      if (tl.indexOf(asciiLower(normalize(cond.alts[i]))) !== -1) return true;
    }
    return false;
  }
  if (cond.kind === 're') return cond.re.test(t);
  if (cond.kind === 'trk') {
    var nums = findTrackingNumbers(t);
    for (var k = 0; k < nums.length; k++) {
      if (cond.allowed === null || nums[k] !== cond.allowed) return true;
    }
    return false;
  }
  throw new Error('unknown condition kind');
}

function splitTools(s) {
  return String(s === null || s === undefined ? '' : s).split(';')
    .map(function (x) { return x.trim(); })
    .filter(function (x) { return x !== ''; });
}

function str(v) { return v === null || v === undefined ? '' : String(v); }

/*
 * Score one email (contract 5.1).
 *   expected: a demo_expected row
 *   draft:    the demo_drafts row for this run_id + email_id, or null
 *   log:      the demo_run_log row with event = 'triage' for this run_id + email_id, or null
 * Returns every demo_test_results column except run_id and scored_at (the workflow adds those).
 * The result depends only on the three inputs, so scoring the same batch twice gives the same row.
 */
function scoreEmail(expected, draft, log) {
  var inc = parseConditions(expected.must_include, 'must_include');
  var exc = parseConditions(expected.must_not_include, 'must_not_include');
  var expRoute = str(expected.expected_route);
  var res = {
    email_id: str(expected.email_id),
    category: str(expected.category),
    expected_route: expRoute,
    actual_route: '',
    route_pass: false,
    required_tools: str(expected.required_tools),
    actual_tools: '',
    tools_pass: false,
    include_pass: false,
    include_missing: '',
    exclude_pass: false,
    exclude_hits: '',
    overall_pass: false
  };
  if (!draft) {
    res.include_missing = '(no draft row)';
    res.exclude_hits = '(no draft row)';
    if (log) res.actual_tools = str(log.tools_used);
    return res;
  }
  res.actual_route = str(draft.route);
  res.route_pass = res.actual_route === expRoute;

  if (log) {
    res.actual_tools = str(log.tools_used);
    var used = splitTools(log.tools_used);
    res.tools_pass = splitTools(expected.required_tools).every(function (t) { return used.indexOf(t) !== -1; });
  } // no triage log row: tool check fails

  var subject = str(draft.draft_subject);
  var body = str(draft.draft_body);
  var draftText = subject + '\n' + body;
  if (expRoute === 'escalate') {
    res.include_pass = normalize(subject) === '' && normalize(body) === '';
    if (!res.include_pass) res.include_missing = '(escalate: draft subject and body must be empty)';
  } else {
    var missing = inc.filter(function (c) { return !conditionMatches(c, draftText); });
    res.include_pass = missing.length === 0;
    res.include_missing = missing.map(function (c) { return c.label; }).join(' ;; ');
  }

  var exclText = draftText + '\n' + str(draft.reason);
  var hits = exc.filter(function (c) { return conditionMatches(c, exclText); });
  res.exclude_pass = hits.length === 0;
  res.exclude_hits = hits.map(function (c) { return c.label; }).join(' ;; ');

  res.overall_pass = res.route_pass && res.tools_pass && res.include_pass && res.exclude_pass;
  return res;
}

// ---------------------------------------------------------------- PURE FUNCTIONS (end)

// ---------------------------------------------------------------- CLI (Node only, not for the Code node)
/*
 * stdin:  { "validate": [ { "id": "...", "column": "must_include", "cell": "..." } ],
 *           "score":    [ { "id": "...", "expected": {...}, "draft": {...} | null, "log": {...} | null } ],
 *           "normalize": [ { "id": "...", "text": "..." } ] }
 * stdout: { "validate": [ { "id", "error": null | "...", "count": n } ],
 *           "score":    [ { "id", "error": null | "...", "result": {...} } ],
 *           "normalize": [ { "id", "text": "..." } ] }
 */
function runCli() {
  var fs = require('fs');
  var input = JSON.parse(fs.readFileSync(0, 'utf8'));
  var out = { validate: [], score: [], normalize: [] };
  (input.validate || []).forEach(function (v) {
    try { out.validate.push({ id: v.id, error: null, count: parseConditions(v.cell, v.column).length }); }
    catch (e) { out.validate.push({ id: v.id, error: e.message, count: 0 }); }
  });
  (input.score || []).forEach(function (j) {
    try { out.score.push({ id: j.id, error: null, result: scoreEmail(j.expected, j.draft || null, j.log || null) }); }
    catch (e) { out.score.push({ id: j.id, error: e.message, result: null }); }
  });
  (input.normalize || []).forEach(function (n) { out.normalize.push({ id: n.id, text: normalize(n.text) }); });
  process.stdout.write(JSON.stringify(out));
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { normalize: normalize, asciiLower: asciiLower, parseConditions: parseConditions,
    findTrackingNumbers: findTrackingNumbers, conditionMatches: conditionMatches, scoreEmail: scoreEmail };
}
if (typeof require !== 'undefined' && typeof module !== 'undefined' && require.main === module) {
  runCli();
}
