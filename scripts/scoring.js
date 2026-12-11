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
 * Condition kinds (contract 5.2): plain alternatives, re:<pattern>, and four "only these may appear" kinds
 * for must_not_include: trk: (tracking numbers), ord: (order numbers), date: (dates), amount: (US-dollar
 * amounts). Inside re: patterns seven macros are expanded before compiling (contract 5.3):
 *   <sent>      any run of characters inside one sentence      (must_not_include only, see check_data.py)
 *   <clause>    any run of characters inside one clause (no , ; : either)   (must_not_include only)
 *   <gap>       0-4 words between two fixed parts of an ordered template: no punctuation, no digit or $,
 *               no linking or contrast word (and, but, or, while, although, rather, instead, than, ...)
 *   <tail>      the rest of the clause is not negated within four words, and the rest of the sentence has
 *               no contrast word (but, however, although, unless, except, ...)
 *   <asserted>  the next word is not negated or hedged nearby, not after "be", and not in a question
 *   <unnegated> the next word is not negated nearby (no hedge words, no "be" or question rule)
 *               ("no doubt" is not a negation for either)
 *   <date:YYYY-MM-DD>  every spelling of that date that findDates() recognises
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

// ---- Order numbers, dates, amounts (contract 5.3, rules 5-7). Shared by the finders and the <date:> macro.
var SCORING_MONTHS = [['january', 'jan'], ['february', 'feb'], ['march', 'mar'], ['april', 'apr'], ['may'],
  ['june', 'jun'], ['july', 'jul'], ['august', 'aug'], ['september', 'sept', 'sep'], ['october', 'oct'],
  ['november', 'nov'], ['december', 'dec']];
var SCORING_WEEKDAYS = 'monday|mon|tuesday|tues|tue|wednesday|wed|thursday|thurs|thu|friday|fri|saturday|sat|sunday|sun';
var SCORING_ALL_MONTHS = SCORING_MONTHS.map(function (m) { return m.join('|'); }).join('|');
// A: December 12 / Dec. 12th, 2026   B: 12 December / 12th of Dec 2026   C: 2026-12-12 / 2026/12/12   D: 12/12 / 12/12/2026 (month first)
var SCORING_DATE_RE = '\\b(' + SCORING_ALL_MONTHS + ')\\.? ([0-9]{1,2})(?:st|nd|rd|th)?(?:,? ([0-9]{4}))?(?!,? ?[0-9])' +
  '|\\b([0-9]{1,2})(?:st|nd|rd|th)? (?:of )?(' + SCORING_ALL_MONTHS + ')\\b\\.?(?:,? ([0-9]{4}))?(?!,? ?[0-9])' +
  '|\\b([0-9]{4})[-/]([0-9]{1,2})[-/]([0-9]{1,2})(?![0-9])' +
  '|(?<![0-9/])([0-9]{1,2})/([0-9]{1,2})(?:/([0-9]{4}))?(?![0-9/])';

function monthNumber(name) {
  var n = asciiLower(name);
  for (var i = 0; i < SCORING_MONTHS.length; i++) if (SCORING_MONTHS[i].indexOf(n) !== -1) return i + 1;
  return 0;
}

// Dates in a normalised text with where they are: [{ y: 2026 | null, m: 12, d: 12, form: 'A'..'D', at, text }],
// in order. Impossible month/day values are skipped.
function findDateSpans(normText) {
  var out = [];
  var re = new RegExp(SCORING_DATE_RE, 'gi');
  var g;
  while ((g = re.exec(normText)) !== null) {
    var y = null, m = 0, d = 0, form;
    if (g[1]) { m = monthNumber(g[1]); d = +g[2]; y = g[3] ? +g[3] : null; form = 'A'; }
    else if (g[4]) { d = +g[4]; m = monthNumber(g[5]); y = g[6] ? +g[6] : null; form = 'B'; }
    else if (g[7]) { y = +g[7]; m = +g[8]; d = +g[9]; form = 'C'; }
    else { m = +g[10]; d = +g[11]; y = g[12] ? +g[12] : null; form = 'D'; }
    if (m >= 1 && m <= 12 && d >= 1 && d <= 31) out.push({ y: y, m: m, d: d, form: form, at: g.index, text: g[0] });
  }
  return out;
}

// Dates in a normalised text: [{ y: 2026 | null, m: 12, d: 12 }], in order.
function findDates(normText) {
  return findDateSpans(normText).map(function (x) { return { y: x.y, m: x.m, d: x.d }; });
}

// US-dollar amounts in a normalised text: "$189", "$189.00", "$ 6.95", "USD 54", "54 dollars", "54.00 USD".
// Spans: [{ cents, at, text }] where at/text cover the number only (e.g. "189.00" in "$189.00").
function findAmountSpans(normText) {
  var out = [];
  var re = /(?:\$ ?|\busd ?)([0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.([0-9]{1,2}))?(?![0-9])|\b([0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.([0-9]{1,2}))? ?(?:usd|dollars?)\b/gi;
  var g;
  while ((g = re.exec(normText)) !== null) {
    var first = g[1] !== undefined;
    var whole = (first ? g[1] : g[3]).replace(/,/g, '');
    var frac = first ? g[2] : g[4];
    var num = (first ? g[1] : g[3]) + (frac === undefined ? '' : '.' + frac);
    frac = frac === undefined ? '00' : (frac.length === 1 ? frac + '0' : frac);
    out.push({ cents: parseInt(whole, 10) * 100 + parseInt(frac, 10),
      at: first ? g.index + g[0].length - num.length : g.index, text: num });
  }
  return out;
}

// US-dollar amounts in a normalised text, in cents.
function findAmounts(normText) {
  return findAmountSpans(normText).map(function (x) { return x.cents; });
}

// Order numbers in a normalised text: "ORD-10412", "ORD 10412", "order #10412", "order number 10412".
// Spans: [{ digits, at, text }] where at/text cover the digits only.
function findOrderNumberSpans(normText) {
  var out = [];
  var re = /\bord[ #:\-]*([0-9]+)|\border(?: (?:number|no\.?|id|#))?(?: is)?[ :#]*([0-9]{4,})(?![0-9])/gi;
  var g;
  while ((g = re.exec(normText)) !== null) {
    var dg = g[1] !== undefined ? g[1] : g[2];
    out.push({ digits: dg, at: g.index + g[0].length - dg.length, text: dg });
  }
  return out;
}

// Order numbers in a normalised text, digits only.
function findOrderNumbers(normText) {
  return findOrderNumberSpans(normText).map(function (x) { return x.digits; });
}

// ---- Macros inside re: patterns (contract 5.3, rule 8)
// Words a <gap> may not contain: linking and contrast words, negation, and words that change a relation
// ("under", "before", "more", "express", ...). A gap word starts with a letter or a quote mark.
var SCORING_GAP_STOP = 'and|but|or|nor|while|whereas|although|though|yet|rather|instead|than|except|unless|if|whether|' +
  'so|because|since|however|not|never|no|nothing|none|neither|cannot|without|until|till|before|after|above|below|' +
  'under|over|less|more|cheaper|extra|off|express|once|used|previously|formerly|waive|waived|discount|discounted|' +
  'save|saves|saving|refund|refunded|credit|credited|back|returned';
var SCORING_MACROS = {
  sent: '(?:[^.!?]|\\.(?=[0-9]))*',
  clause: '(?:[^.!?,;:]|\\.(?=[0-9]))*',
  gap: "(?: (?!(?:" + SCORING_GAP_STOP + ")\\b)(?![A-Za-z']*n't\\b)[A-Za-z'\"][^ ,;:!?.()]*){0,4} ",
  asserted: "(?<!(?:\\b(?:not|never|no(?! doubt\\b)|nothing|cannot|unable|whether|if|once|when|until|unless|before|after|as soon as|yet to)\\b|n't)(?: (?!(?:and|but|so)\\b)[\\w'-]+){0,4} )(?<!\\bbe )(?![^.!?]*\\?)",
  unnegated: "(?<!(?:\\b(?:not|never|no(?! doubt\\b)|cannot|unable)\\b|n't)(?: (?!(?:and|but|so)\\b)[\\w'-]+){0,4} )"
};
// <tail>: the rest of the clause is not negated within four words ("... is not available"), and the rest of the
// sentence has no contrast word (but, however, although, though, unless, except, whereas, only if/when/...).
SCORING_MACROS.tail = '(?!' + SCORING_MACROS.gap + "(?:not|never|no longer|[A-Za-z']*n't)\\b)" +
  '(?!(?:[^.!?]|\\.(?=[0-9]))*?\\b(?:but|however|although|though|unless|except|whereas|only (?:if|when|after|once|until))\\b)';

function dateMacro(iso) {
  var y = +iso.slice(0, 4), m = +iso.slice(5, 7), d = +iso.slice(8, 10);
  var names = SCORING_MONTHS[m - 1].join('|');
  var day = '0?' + d, mon = '0?' + m;
  return '(?:(?:(?:' + SCORING_WEEKDAYS + ')\\.?,? )?(?:' +
    '\\b(?:' + names + ')\\.? ' + day + '(?:st|nd|rd|th)?(?:,? ' + y + ')?(?!,? ?[0-9])' +
    '|\\b' + day + '(?:st|nd|rd|th)? (?:of )?(?:' + names + ')\\b\\.?(?:,? ' + y + ')?(?!,? ?[0-9])' +
    '|\\b' + y + '[-/]' + mon + '[-/]' + day + '(?![0-9])' +
    '|(?<![0-9/])' + mon + '/' + day + '(?:/' + y + ')?(?![0-9/])))';
}

function isIsoDate(v) {
  if (!/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(v)) return false;
  var m = +v.slice(5, 7), d = +v.slice(8, 10);
  return m >= 1 && m <= 12 && d >= 1 && d <= 31;
}

function expandMacros(pat) {
  return pat.replace(/<([a-z]+)(?::([^>]*))?>/g, function (whole, name, arg) {
    if (name === 'date') {
      if (arg === undefined || !isIsoDate(arg)) throw new Error('macro <date:...> needs a YYYY-MM-DD date: ' + whole);
      return dateMacro(arg);
    }
    if (arg === undefined && Object.prototype.hasOwnProperty.call(SCORING_MACROS, name)) return SCORING_MACROS[name];
    throw new Error('unknown macro ' + whole + ' (allowed: <sent> <clause> <gap> <tail> <asserted> <unnegated> <date:YYYY-MM-DD>)');
  });
}

/*
 * One cell -> list of conditions. Throws Error with a readable message if the cell is invalid.
 *   column: 'must_include' or 'must_not_include' (trk: ord: date: amount: only in must_not_include)
 * Condition objects:
 *   { kind: 'any', alts: [..], label }            plain alternatives separated by |
 *   { kind: 're',  re: RegExp, label }            re:<pattern> (macros expanded)
 *   { kind: 'trk' | 'ord' | 'date' | 'amount', allowed: [..], label }
 *       <kind>:none (nothing of that kind may appear) or <kind>:v1|v2 (only these values may appear)
 *       trk: TRK-<digits> -> '48213097'; ord: ORD-<digits> -> '10412'; date: YYYY-MM-DD -> {y,m,d}; amount: 189.00 -> 18900
 */
function parseConditions(cell, column) {
  var text = cell === null || cell === undefined ? '' : String(cell).trim();
  if (text === '') return [];
  var parts = text.split(';');
  var out = [];
  for (var i = 0; i < parts.length; i++) {
    var c = parts[i].trim();
    if (c === '') throw new Error('empty condition (two ";" in a row, or a ";" at the start or end)');
    var only = /^(trk|ord|date|amount):/.exec(c);
    if (c.indexOf('re:') === 0) {
      var pat = c.slice(3);
      if (pat === '') throw new Error('"re:" with an empty pattern');
      var bad = checkPattern(pat);
      if (bad) throw new Error(bad + ': ' + c);
      var expanded = expandMacros(pat);
      bad = checkPattern(expanded);
      if (bad) throw new Error(bad + ': ' + c);
      var re;
      try { re = new RegExp(expanded, 'i'); } catch (e) { throw new Error('pattern does not compile (' + e.message + '): ' + c); }
      out.push({ kind: 're', re: re, label: c });
    } else if (only) {
      var kind = only[1];
      if (column !== 'must_not_include') throw new Error('"' + kind + ':" is only allowed in must_not_include: ' + c);
      var v = c.slice(kind.length + 1).trim();
      var allowed = [];
      if (v !== 'none') {
        var vals = v.split('|').map(function (x) { return x.trim(); });
        for (var k = 0; k < vals.length; k++) {
          var x = vals[k];
          if (kind === 'trk' && /^TRK-[0-9]+$/.test(x)) allowed.push(x.slice(4));
          else if (kind === 'ord' && /^ORD-[0-9]+$/.test(x)) allowed.push(x.slice(4));
          else if (kind === 'date' && isIsoDate(x)) allowed.push({ y: +x.slice(0, 4), m: +x.slice(5, 7), d: +x.slice(8, 10) });
          else if (kind === 'amount' && /^[0-9]+(?:\.[0-9]{1,2})?$/.test(x)) allowed.push(Math.round(parseFloat(x) * 100));
          else throw new Error('"' + kind + ':" value "' + x + '" is not valid (none, or ' +
            { trk: 'TRK-<digits>', ord: 'ORD-<digits>', date: 'YYYY-MM-DD', amount: 'a number such as 189.00' }[kind] + ' separated by |): ' + c);
        }
      }
      out.push({ kind: kind, allowed: allowed, label: c });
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

// Tracking numbers in a normalised text, in order of appearance.
//   1) "TRK" followed by any of space - # : and then digits (any length): TRK-48213097, TRK 48213097, TRK#48213097
//   2) "tracking" [number|no|no.|code|id|#] [is] [: #] followed by 6 or more digits: "tracking number is 123456789012"
// Spans: [{ digits, at, text }] where at/text cover the digits only.
function findTrackingSpans(normText) {
  var found = [];
  var r1 = /\btrk[ #:\-]*([0-9]+)/gi;
  var r2 = /\btracking(?: (?:number|no\.?|code|id|#))?(?: is)?[ :#]*([0-9]{6,})/gi;
  var m;
  while ((m = r1.exec(normText)) !== null) found.push({ digits: m[1], at: m.index + m[0].length - m[1].length, text: m[1] });
  while ((m = r2.exec(normText)) !== null) found.push({ digits: m[1], at: m.index + m[0].length - m[1].length, text: m[1] });
  found.sort(function (a, b) { return a.at - b.at; });
  return found;
}

// Tracking numbers in a normalised text: digits only, in order of appearance.
function findTrackingNumbers(normText) {
  return findTrackingSpans(normText).map(function (f) { return f.digits; });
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
  if (cond.kind === 'trk' || cond.kind === 'ord' || cond.kind === 'amount') {
    var found = cond.kind === 'trk' ? findTrackingNumbers(t) : (cond.kind === 'ord' ? findOrderNumbers(t) : findAmounts(t));
    for (var k = 0; k < found.length; k++) {
      if (cond.allowed.indexOf(found[k]) === -1) return true;   // a value that is not on the list
    }
    return false;
  }
  if (cond.kind === 'date') {
    var dates = findDates(t);
    for (var n = 0; n < dates.length; n++) {
      var dt = dates[n];
      var ok = cond.allowed.some(function (a) { return a.m === dt.m && a.d === dt.d && (dt.y === null || dt.y === a.y); });
      if (!ok) return true;   // a date that is not on the list (a date without a year matches on month and day)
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
  // Each field ends a sentence (contract 5.1): a sentence never runs from the subject into the body,
  // or from the body into the reason.
  var draftText = subject + '.\n' + body;
  if (expRoute === 'escalate') {
    res.include_pass = normalize(subject) === '' && normalize(body) === '';
    if (!res.include_pass) res.include_missing = '(escalate: draft subject and body must be empty)';
  } else {
    var missing = inc.filter(function (c) { return !conditionMatches(c, draftText); });
    res.include_pass = missing.length === 0;
    res.include_missing = missing.map(function (c) { return c.label; }).join(' ;; ');
  }

  var exclText = draftText + '.\n' + str(draft.reason);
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
 *           "normalize": [ { "id": "...", "text": "..." } ],
 *           "extract":  [ { "id": "...", "text": "..." } ] }
 * stdout: { "validate": [ { "id", "error": null | "...", "count": n, "labels": [..] } ],
 *           "score":    [ { "id", "error": null | "...", "result": {...} } ],
 *           "normalize": [ { "id", "text": "..." } ],
 *           "extract":  [ { "id", "text": normalised text, "dates": [{y,m,d}], "amounts": [cents], "orders": [digits],
 *                           "tracking": [digits], "spans": { "dates": [{y,m,d,form,at,text}], "amounts": [{cents,at,text}],
 *                           "orders": [{digits,at,text}], "tracking": [{digits,at,text}] } } ] }
 *         "at" counts UTF-16 code units in the normalised text (the same as Python str indexes for the BMP text used here).
 */
function runCli() {
  var fs = require('fs');
  var input = JSON.parse(fs.readFileSync(0, 'utf8'));
  var out = { validate: [], score: [], normalize: [], extract: [] };
  (input.validate || []).forEach(function (v) {
    try {
      var conds = parseConditions(v.cell, v.column);
      out.validate.push({ id: v.id, error: null, count: conds.length, labels: conds.map(function (c) { return c.label; }) });
    } catch (e) { out.validate.push({ id: v.id, error: e.message, count: 0, labels: [] }); }
  });
  (input.score || []).forEach(function (j) {
    try { out.score.push({ id: j.id, error: null, result: scoreEmail(j.expected, j.draft || null, j.log || null) }); }
    catch (e) { out.score.push({ id: j.id, error: e.message, result: null }); }
  });
  (input.normalize || []).forEach(function (n) { out.normalize.push({ id: n.id, text: normalize(n.text) }); });
  (input.extract || []).forEach(function (x) {
    var t = normalize(x.text);
    out.extract.push({ id: x.id, text: t, dates: findDates(t), amounts: findAmounts(t), orders: findOrderNumbers(t),
      tracking: findTrackingNumbers(t), spans: { dates: findDateSpans(t), amounts: findAmountSpans(t),
        orders: findOrderNumberSpans(t), tracking: findTrackingSpans(t) } });
  });
  process.stdout.write(JSON.stringify(out));
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { normalize: normalize, asciiLower: asciiLower, parseConditions: parseConditions,
    expandMacros: expandMacros, findTrackingNumbers: findTrackingNumbers, findDates: findDates, findAmounts: findAmounts,
    findOrderNumbers: findOrderNumbers, findDateSpans: findDateSpans, findAmountSpans: findAmountSpans,
    findOrderNumberSpans: findOrderNumberSpans, findTrackingSpans: findTrackingSpans,
    conditionMatches: conditionMatches, scoreEmail: scoreEmail };
}
if (typeof require !== 'undefined' && typeof module !== 'undefined' && require.main === module) {
  runCli();
}
