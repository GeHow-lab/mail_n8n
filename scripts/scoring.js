'use strict';
/*
 * Scoring engine for the Support Email Triage demo. This file is the ONLY implementation of the
 * machine checks in docs/contract.md section 5. scripts/check_data.py calls it as a subprocess; the S4
 * scoring workflow copies the PURE FUNCTIONS part into a Code node unchanged.
 *
 * PURE FUNCTIONS: plain JavaScript, no require, no file or network access, no globals beyond
 * what every JavaScript engine has.
 *
 * The machine judges only values it can recognise and compare (contract 5.4). Whether a reply is
 * worded correctly is judged by a person with docs/review_checklist.md, not here.
 *
 * Condition kinds (contract 5.2):
 *   must_include      has:trk:<v> | has:ord:<v> | has:date:<v> | has:amount:<v>
 *                     the value is among the values of that kind found in the subject or in the body
 *   must_not_include  trk: | ord: | date: | amount:   only the listed values may appear (or none)
 *                     plain alternatives separated by |  (named words, used only for E-018)
 * Values are found by the four recognition rules of contract 5.3 (rules 4 to 7), in each field on its
 * own: subject, body and reason are never joined, so a value cannot run from one field into the next.
 * A value is read as the whole written token: a token that only equals a listed value after a part of
 * it is cut off (TRK-48213097X, ORD-10412-1, $75.001, $75k) is a value that is not on any list.
 * There are no regular-expression conditions: a condition starting with "re:" is rejected.
 *
 * CLI (Node only, at the bottom): node scripts/scoring.js < jobs.json > results.json
 */

// ---------------------------------------------------------------- PURE FUNCTIONS (start)

// Characters removed before anything else (contract 5.3, rule 1): every character of Unicode category C (other):
// format characters (Cf: zero-width space, zero-width joiners, soft hyphen, word joiner, bidirectional controls,
// U+FEFF ...), control characters (Cc) other than the ones counted as spacing, private-use characters (Co),
// unassigned code points (Cn) and lone surrogates (Cs). A person sees nothing there, or only a placeholder box,
// so they must not split a value or end it.
var SCORING_REMOVED_RE = /(?![\u0009-\u000D\u0085])\p{C}/gu;

// Every dash character (Unicode category Pd: hyphen, non-breaking hyphen, en dash, em dash, fullwidth
// hyphen-minus, wave dash ...) and the minus sign U+2212 become '-' (contract 5.3, rule 1).
var SCORING_DASH_RE = /[\p{Pd}\u2212]/gu;

// Other characters replaced one-for-one (contract 5.3, rule 1): curly quotes; the characters whose
// compatibility form (NFKC) is '.', ',', '/' or '_'; the Arabic decimal and thousands separators; the
// fraction slash and the division slash.
var SCORING_CHAR_MAP = {
  '\u2018': "'", '\u2019': "'",                        // left / right single quotation mark
  '\u201C': '"', '\u201D': '"',                        // left / right double quotation mark
  '\u2024': '.', '\uFE52': '.', '\uFF0E': '.',          // one dot leader, small full stop, fullwidth full stop
  '\u066B': '.',                                       // Arabic decimal separator
  '\uFE10': ',', '\uFE50': ',', '\uFF0C': ',',          // presentation form for vertical comma, small comma, fullwidth comma
  '\u066C': ',',                                       // Arabic thousands separator
  '\uFF0F': '/', '\u2044': '/', '\u2215': '/',          // fullwidth solidus, fraction slash, division slash
  '\uFE33': '_', '\uFE34': '_', '\uFE4D': '_', '\uFE4E': '_', '\uFE4F': '_', '\uFF3F': '_' // low-line forms
};

// Characters treated as spacing (contract 5.3, rule 1). Every run of them becomes one U+0020.
var SCORING_SPACE_CHARS = [
  '\u0009', '\u000A', '\u000B', '\u000C', '\u000D', ' ', '\u0085', '\u00A0', '\u1680',
  '\u2000', '\u2001', '\u2002', '\u2003', '\u2004', '\u2005', '\u2006', '\u2007', '\u2008', '\u2009', '\u200A',
  '\u2028', '\u2029', '\u202F', '\u205F', '\u3000'
];

function normalize(text) {
  var s = (text === null || text === undefined ? '' : String(text)).replace(SCORING_REMOVED_RE, '').replace(SCORING_DASH_RE, '-');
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

// Long dashes (contract 5.3, rule 1): em dash, horizontal bar, two-em and three-em dash, presentation form for
// vertical em dash, small em dash. When values are read (rules 4 to 7) they separate words like a space, so
// 'TRK-48213097\u2014you' gives 48213097. Plain alternatives (named words) do not use this step: there they
// become '-' like every other dash, so 'Brandt\u2014Yee' is found by 'Brandt-Yee'.
var SCORING_LONG_DASH_RE = /[\u2014\u2015\u2E3A\u2E3B\uFE31\uFE58]/g;

// The text in which values are found (rules 4 to 7): long dashes become spacing, then normalize().
function normalizeForValues(text) {
  return normalize((text === null || text === undefined ? '' : String(text)).replace(SCORING_LONG_DASH_RE, ' '));
}

// Case folding: only A-Z become a-z. Nothing else changes.
function asciiLower(s) {
  return s.replace(/[A-Z]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) + 32); });
}

// ---- Recognition rules for tracking numbers, order numbers, dates and amounts (contract 5.3, rules 4-7).
// Every rule reads the whole written token. A value that only equals a listed value after a part of the
// written token is cut off is returned as '?' + the written token: it is a value, and it is never equal to
// a listed value (listed values never start with '?').
// Labels, month names and the digits of a value are ASCII. Whether something is glued to a value is decided
// with the letters, digits and combining marks of every script (Unicode categories L, N and M).

var SCORING_STARTS_WORD_RE = /^[\p{L}\p{N}\p{M}]/u;
var SCORING_ENDS_WORD_RE = /[\p{L}\p{N}\p{M}]$/u;
// Letters, digits or marks right after the token, or one of - . , / _ followed by letters, digits or marks
// (repeated).
var SCORING_TAIL_RE = /^(?:[\p{L}\p{N}\p{M}]+|[\-.,\/_][\p{L}\p{N}\p{M}]+)+/u;
// One of - . , / _ with letters, digits or marks before it (repeated), right before the token.
var SCORING_HEAD_RE = /(?:[\p{L}\p{N}\p{M}]+[\-.,\/_])+$/u;
var SCORING_HEAD_SEP_RE = /[\p{L}\p{N}\p{M}][\-.,\/_]$/u;
var SCORING_TAIL_SEP_RE = /^[\-.,\/_][\p{L}\p{N}\p{M}]/u;
// Number words (one space or none before them) that make the number before them a quantity, not a value.
var SCORING_MAGNITUDE_RE = /^ ?(?:thousands?|millions?|billions?|trillions?|hundreds?|grand|mln|bln|bn|mn|mm|tn|k|m)/i;

// Length of a number word right at the start of s, when no letter, digit or mark follows it; else 0.
function magnitudeLength(s) {
  var m = SCORING_MAGNITUDE_RE.exec(s);
  return m && !SCORING_STARTS_WORD_RE.test(s.slice(m[0].length)) ? m[0].length : 0;
}

// Length of what is glued to the end of a token that ends at index j (SCORING_TAIL_RE, or a number word);
// 0 when nothing is glued.
function gluedTailLength(t, j) {
  var m = SCORING_TAIL_RE.exec(t.slice(j));
  return m ? m[0].length : magnitudeLength(t.slice(j));
}

// Length of what is glued to the start of a token that starts at index i (SCORING_HEAD_RE). Letters, digits or
// marks directly before the token are handled by each rule.
function gluedHeadLength(t, i) {
  var m = SCORING_HEAD_RE.exec(t.slice(0, i));
  return m ? m[0].length : 0;
}

var SCORING_MONTHS = [['january', 'jan'], ['february', 'feb'], ['march', 'mar'], ['april', 'apr'], ['may'],
  ['june', 'jun'], ['july', 'jul'], ['august', 'aug'], ['september', 'sept', 'sep'], ['october', 'oct'],
  ['november', 'nov'], ['december', 'dec']];
var SCORING_ALL_MONTHS = SCORING_MONTHS.map(function (m) { return m.join('|'); }).join('|');
// A: December 12 / Dec. 12th, 2026 / Dec.12   B: 12 December / 12th of Dec 2026   C: 2026-12-12 / 2026/12/12
// D: 12/12/2026 (month first; the year is required, so 12/12 alone is not a date)
var SCORING_DATE_RE = '\\b(' + SCORING_ALL_MONTHS + ')(?:\\. ?| )([0-9]{1,2})(?:st|nd|rd|th)?(?:,? ([0-9]{4}))?(?!,? ?[0-9])' +
  '|\\b([0-9]{1,2})(?:st|nd|rd|th)? (?:of )?(' + SCORING_ALL_MONTHS + ')\\b\\.?(?:,? ([0-9]{4}))?(?!,? ?[0-9])' +
  '|\\b([0-9]{4})[-/]([0-9]{1,2})[-/]([0-9]{1,2})(?![0-9])' +
  '|(?<![0-9/])([0-9]{1,2})/([0-9]{1,2})/([0-9]{4})(?![0-9/])';

function monthNumber(name) {
  var n = asciiLower(name);
  for (var i = 0; i < SCORING_MONTHS.length; i++) if (SCORING_MONTHS[i].indexOf(n) !== -1) return i + 1;
  return 0;
}

// Is the date written at t[i..j) part of a longer token, so that it is not a date?
//   form: 'A' (month first), 'B' (day first), 'C' (year first), 'D' (slashes); hasYear: a year was written
// A day of form A or B written without a year and followed by '-' and a digit is a range (December 12-16): the
// first day is still a date (contract 5.5). A year followed by '-' and a digit is glued (December 16, 2026-2).
// A form C date followed by T, two digits, ':', two digits and an optional capital Z carries a time
// (2026-12-12T10:00, 2026-12-12T10:00Z): the time is part of the token, and what follows it is read as usual
// (2026-12-12T10:00x and 2026-12-12T10:00Zx are glued; contract 5.3 rule 6, 5.5).
function dateIsGlued(t, i, j, form, hasYear) {
  var after = t.slice(j), before = t.slice(0, i);
  if (form === 'C') after = after.replace(/^T[0-9]{2}:[0-9]{2}Z?/, '');
  var rangeAfter = (form === 'A' || form === 'B') && !hasYear && /^-[0-9]/.test(after);
  if (!rangeAfter) {
    if (SCORING_STARTS_WORD_RE.test(after) || SCORING_TAIL_SEP_RE.test(after) || magnitudeLength(after)) return true;
  }
  if (SCORING_ENDS_WORD_RE.test(before)) return true;              // a letter, digit or mark right before it
  if (form === 'B' && /[0-9]-$/.test(before)) return false;        // second day of a range (5-12 December)
  return SCORING_HEAD_SEP_RE.test(before);
}

// Dates in a normalised text: [{ y: 2026 | null, m: 12, d: 12 }], in order. Impossible month/day values and
// dates that are part of a longer token are skipped.
function findDates(normText) {
  var out = [];
  var re = new RegExp(SCORING_DATE_RE, 'gi');
  var g;
  while ((g = re.exec(normText)) !== null) {
    var y = null, m = 0, d = 0, form;
    if (g[1]) { form = 'A'; m = monthNumber(g[1]); d = +g[2]; y = g[3] ? +g[3] : null; }
    else if (g[4]) { form = 'B'; d = +g[4]; m = monthNumber(g[5]); y = g[6] ? +g[6] : null; }
    else if (g[7]) { form = 'C'; y = +g[7]; m = +g[8]; d = +g[9]; }
    else { form = 'D'; m = +g[10]; d = +g[11]; y = +g[12]; }
    if (dateIsGlued(normText, g.index, g.index + g[0].length, form, y !== null)) continue;
    if (m >= 1 && m <= 12 && d >= 1 && d <= 31) out.push({ y: y, m: m, d: d });
  }
  return out;
}

// An amount written as a decimal number -> its exact value as text: '75.00', '75.001', '0.99', '1075.00'.
// Leading zeros and trailing zeros after the second decimal are dropped; no rounding.
function canonicalAmount(intPart, fracPart) {
  var i = String(intPart || '').replace(/,/g, '').replace(/^0+/, '');
  if (i === '') i = '0';
  var f = String(fracPart || '').replace(/0+$/, '');
  while (f.length < 2) f += '0';
  return i + '.' + f;
}

// US-dollar amounts in a normalised text, in order: '189.00', '6.95'; '?' + the written token when the
// number is not a well-formed amount or the token is glued to more letters or digits ('?$75k', '?$1,75.00',
// '?$75 million', '?$75-80', '?1,US$134.50'). A number is an amount when it has a marker: '$' (optionally
// after 'US') or 'USD' before it (one space allowed), or 'USD', 'dollar' or 'dollars' after it (one space
// allowed, or none). Two amounts with a marker before them joined by '-' are two amounts ('$75-$80',
// 'USD6.95-USD14.95', '$.99-$6.95'). A '-' or '+' right before the whole amount (before the marker, or before the
// number when the marker is after it) makes it a value on no list ('?-$75', '?-75 dollars'), except the '-' of
// such a range. So does a code of three capital letters other than USD right before or after the whole amount
// ('?$75 CAD', '?CAD $75', '?75 dollars CAD'); in such a range it makes both amounts values on no list ('$75-$80 CAD').
// The labels TRK and ORD (rules 4 and 5) are no currency code, like USD: a line break is a space after rule 1.
var SCORING_AMOUNT_FORM_RE = /^(?:(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]+)?|\.[0-9]+)$/;
// The endpoints of a range: an amount with '$', 'US$' or 'USD' before it (one space allowed), written as at the
// start of findAmounts(). Left: at the end of the text before the '-'. Right: right after the '-'.
var SCORING_RANGE_LEFT_RE = /(?:\$ ?|(?<![\p{L}\p{N}\p{M}])[Uu][Ss][Dd] ?)(?:[0-9]|[.,](?=[0-9]))+-$/u;
var SCORING_RANGE_RIGHT_RE = /^-(?:\$|[Uu][Ss]\$|[Uu][Ss][Dd]) ?(?:[0-9]|\.[0-9])/u;
// A currency code (three capital ASCII letters as a whole word, one space or none) before or after an amount.
var SCORING_CODE_BEFORE_RE = /(?<![\p{L}\p{N}\p{M}])([A-Z]{3}) ?$/u;
var SCORING_CODE_AFTER_RE = /^ ?([A-Z]{3})(?![\p{L}\p{N}\p{M}])/u;
function isCurrencyCode(m) { return !!m && ['USD', 'TRK', 'ORD'].indexOf(m[1]) === -1; }
// Length of a marker word ('usd', 'dollar', 'dollars'; one space or none before it) right at the start of s,
// when no letter, digit or mark follows it; else 0.
function amountWordLength(s) {
  var m = /^ ?(?:usd|dollars?)/i.exec(s);
  return m && !SCORING_STARTS_WORD_RE.test(s.slice(m[0].length)) ? m[0].length : 0;
}
function findAmounts(normText) {
  var t = normText;
  var out = [];
  var re = /(?:[0-9]|[.,](?=[0-9]))+/g;   // the whole run of digits, with . or , only between digits
  var g, chain = [];   // the amounts of one range ($75-$80) share one currency code
  while ((g = re.exec(t)) !== null) {
    var run = g[0], i = g.index, j = i + run.length;
    var pre = /(\$ ?|\busd ?)$/i.exec(t.slice(0, i));
    if (pre && pre[1].charAt(0) !== '$' && SCORING_ENDS_WORD_RE.test(t.slice(0, i - pre[0].length))) pre = null;
    var postLen = amountWordLength(t.slice(j));
    // A sign between the marker and the number ('$-75', 'USD +75') makes the token a value on no list.
    var signed = !pre && /(\$ ?|\busd ?)[\-+] ?$/i.exec(t.slice(0, i));
    if (signed && signed[1].charAt(0) !== '$' && SCORING_ENDS_WORD_RE.test(t.slice(0, i - signed[0].length))) signed = null;
    if (signed) pre = signed;
    if (!pre && !postLen) continue;                    // no marker: not an amount
    var start = pre ? i - pre[0].length : i;
    var end = j + postLen;
    var bad = !SCORING_AMOUNT_FORM_RE.test(run) || !!signed;
    // 'US' right before '$' is part of the marker (US$75) when no letter, digit or mark is right before it.
    if (pre && pre[1].charAt(0) === '$' && /(?:^|[^\p{L}\p{N}\p{M}])[Uu][Ss]$/u.test(t.slice(0, start))) start -= 2;
    var head = t.slice(0, start);
    var lead = /[\p{L}\p{N}\p{M}]+$/u.exec(head);
    var range = !!pre && SCORING_RANGE_LEFT_RE.test(head);   // the right end of $75-$80
    if (!range) chain = [];
    if (lead) { bad = true; start -= lead[0].length; }
    else if (SCORING_HEAD_SEP_RE.test(head)) {
      if (!range) { bad = true; start -= SCORING_HEAD_RE.exec(head)[0].length; }
    }
    else if (/[\-+]$/.test(head) && !range) { bad = true; start -= 1; }   // a sign before the whole amount: -$75
    // '-' and another amount with a marker before it, after an amount with a marker before it: a range of two amounts.
    var nextAmount = pre && SCORING_RANGE_RIGHT_RE.test(t.slice(end));
    var glued = nextAmount ? 0 : gluedTailLength(t, end);
    if (glued) { bad = true; end += glued; }
    var codeBefore = bad ? null : SCORING_CODE_BEFORE_RE.exec(t.slice(0, start));   // CAD $75
    if (isCurrencyCode(codeBefore)) { bad = true; start -= codeBefore[0].length; }
    var codeAfter = bad || nextAmount ? null : SCORING_CODE_AFTER_RE.exec(t.slice(end));   // $75 CAD
    if (isCurrencyCode(codeAfter)) { bad = true; end += codeAfter[0].length; }
    var coded = isCurrencyCode(codeBefore) || isCurrencyCode(codeAfter) ||
      chain.some(function (c) { return c.coded; });   // CAD $75-$80: the right end too
    if (coded) {
      bad = true;   // $75-$80 CAD: the left end too
      chain.forEach(function (c) { if (out[c.k].charAt(0) !== '?') out[c.k] = '?' + t.slice(c.s, c.e); });
    }
    chain.push({ k: out.length, s: start, e: end, coded: !!coded });
    if (bad) {
      out.push('?' + t.slice(start, end));
      if (re.lastIndex < end) re.lastIndex = end;
      continue;
    }
    var dot = run.indexOf('.');
    out.push(dot === -1 ? canonicalAmount(run, '') : canonicalAmount(run.slice(0, dot), run.slice(dot + 1)));
  }
  return out;
}

// Order numbers in a normalised text, digits only: "ORD-10412", "ORD 10412", "order #10412", "order number 10412".
// '?' + the written token when it is glued to more letters or digits: "ORD-10412A", "ORD-10412-1".
// A label with a letter, digit or mark right before it is not a label ("XORD-10412", "word-10412").
function findOrderNumbers(normText) {
  var t = normText;
  var out = [];
  var re = /\bord[ #:\-]*([0-9]+)|\border(?: (?:number|no\.?|id|#))?(?: is)?[ :#]*([0-9]{4,})(?![0-9])/gi;
  var g;
  while ((g = re.exec(t)) !== null) {
    var i = g.index, j = i + g[0].length;
    if (SCORING_ENDS_WORD_RE.test(t.slice(0, i))) continue;
    var head = gluedHeadLength(t, i), tail = gluedTailLength(t, j);
    if (head || tail) out.push('?' + t.slice(i - head, j + tail));
    else out.push(g[1] !== undefined ? g[1] : g[2]);
  }
  return out;
}

// Tracking numbers in a normalised text, digits only, in order of appearance.
//   1) "TRK" followed by any of space - # : and then digits (any length): TRK-48213097, TRK 48213097, TRK#48213097
//   2) "tracking" [number|no|no.|code|id|#] [is] [: #] followed by 6 or more digits: "tracking number is 123456789012"
// '?' + the written token when it is glued to more letters or digits: "TRK-48213097X", "XTRK-48213097".
function findTrackingNumbers(normText) {
  var t = normText;
  var found = [];
  var r1 = /trk[ #:\-]*([0-9]+)/gi;
  var r2 = /\btracking(?: (?:number|no\.?|code|id|#))?(?: is)?[ :#]*([0-9]{6,})/gi;
  var m;
  function add(mm, letterBefore) {
    var i = mm.index, j = i + mm[0].length;
    if (!letterBefore && SCORING_ENDS_WORD_RE.test(t.slice(0, i))) return;   // "xtracking" is not the label
    var lead = letterBefore ? /[\p{L}\p{N}\p{M}]*$/u.exec(t.slice(0, i))[0].length : 0;
    var head = gluedHeadLength(t, i - lead), tail = gluedTailLength(t, j);
    if (lead || head || tail) found.push({ v: '?' + t.slice(i - lead - head, j + tail), at: i });
    else found.push({ v: mm[1], at: i });
  }
  while ((m = r1.exec(t)) !== null) add(m, true);
  while ((m = r2.exec(t)) !== null) add(m, false);
  found.sort(function (a, b) { return a.at - b.at; });
  return found.map(function (f) { return f.v; });
}

function isIsoDate(v) {
  if (!/^[0-9]{4}-[0-9]{2}-[0-9]{2}$/.test(v)) return false;
  var m = +v.slice(5, 7), d = +v.slice(8, 10);
  return m >= 1 && m <= 12 && d >= 1 && d <= 31;
}

var SCORING_VALUE_FORM = { trk: 'TRK-<digits>', ord: 'ORD-<digits>', date: 'YYYY-MM-DD', amount: 'a number such as 189.00' };

// One written value of a kind -> the form it is compared in. Returns undefined if the value is not valid.
//   trk: TRK-<digits> -> '48213097'; ord: ORD-<digits> -> '10412'; date: YYYY-MM-DD -> {y,m,d};
//   amount: 189.00 or 189 -> '189.00' (the exact value, as findAmounts gives it)
function parseValue(kind, x) {
  if (kind === 'trk' && /^TRK-[0-9]+$/.test(x)) return x.slice(4);
  if (kind === 'ord' && /^ORD-[0-9]+$/.test(x)) return x.slice(4);
  if (kind === 'date' && isIsoDate(x)) return { y: +x.slice(0, 4), m: +x.slice(5, 7), d: +x.slice(8, 10) };
  if (kind === 'amount' && /^[0-9]+(?:\.[0-9]{1,2})?$/.test(x)) {
    var dot = x.indexOf('.');
    return dot === -1 ? canonicalAmount(x, '') : canonicalAmount(x.slice(0, dot), x.slice(dot + 1));
  }
  return undefined;
}

// The values of one kind found in a normalised text.
function findValues(kind, t) {
  if (kind === 'trk') return findTrackingNumbers(t);
  if (kind === 'ord') return findOrderNumbers(t);
  if (kind === 'date') return findDates(t);
  return findAmounts(t);
}

// Is a found value equal to a listed value? A date written without a year matches on month and day.
// Tracking numbers, order numbers and amounts are compared as text ('48213097', '10412', '75.00'); a found
// value starting with '?' never equals a listed one.
function sameValue(kind, found, listed) {
  if (kind === 'date') return listed.m === found.m && listed.d === found.d && (found.y === null || found.y === listed.y);
  return found === listed;
}

/*
 * One cell -> list of conditions. Throws Error with a readable message if the cell is invalid.
 *   column: 'must_include' or 'must_not_include'
 * Condition objects:
 *   { kind: 'has', of: 'trk' | 'ord' | 'date' | 'amount', value, label }   must_include only: has:<kind>:<one value>
 *   { kind: 'trk' | 'ord' | 'date' | 'amount', allowed: [..], label }     must_not_include only:
 *       <kind>:none (nothing of that kind may appear) or <kind>:v1|v2 (only these values may appear)
 *   { kind: 'any', alts: [..], label }                                      must_not_include only: plain alternatives
 */
function parseConditions(cell, column) {
  var text = cell === null || cell === undefined ? '' : String(cell).trim();
  if (text === '') return [];
  if (column !== 'must_include' && column !== 'must_not_include') throw new Error('unknown column: ' + column);
  var parts = text.split(';');
  var out = [];
  for (var i = 0; i < parts.length; i++) {
    var c = parts[i].trim();
    if (c === '') throw new Error('empty condition (two ";" in a row, or a ";" at the start or end)');
    if (c.indexOf('re:') === 0) throw new Error('"re:" conditions are not supported (contract 5.2): ' + c);
    var has = /^has:(trk|ord|date|amount):(.*)$/.exec(c);
    var only = /^(trk|ord|date|amount):(.*)$/.exec(c);
    if (column === 'must_include') {
      if (!has) throw new Error('must_include allows only has:trk:, has:ord:, has:date: or has:amount: conditions: ' + c);
      var hv = parseValue(has[1], has[2].trim());
      if (hv === undefined) throw new Error('"has:' + has[1] + ':" needs exactly one value written as ' + SCORING_VALUE_FORM[has[1]] + ': ' + c);
      out.push({ kind: 'has', of: has[1], value: hv, label: c });
    } else if (has) {
      throw new Error('"has:" is only allowed in must_include: ' + c);
    } else if (only) {
      var kind = only[1];
      var v = only[2].trim();
      var allowed = [];
      if (v !== 'none') {
        var vals = v.split('|').map(function (x) { return x.trim(); });
        for (var k = 0; k < vals.length; k++) {
          var pv = parseValue(kind, vals[k]);
          if (pv === undefined) throw new Error('"' + kind + ':" value "' + vals[k] + '" is not valid (none, or ' +
            SCORING_VALUE_FORM[kind] + ' separated by |): ' + c);
          allowed.push(pv);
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

// Does one condition match one text (one field)? The text is normalised here: normalizeForValues() for the
// conditions on values, normalize() for plain alternatives.
//   has:   true when the value is among the values of its kind found in the text
//   trk: ord: date: amount:   true when the text contains a value of that kind that is not listed
//   any:   true when one alternative is a substring of the text (A-Z folded to a-z)
function conditionMatches(cond, text) {
  var t = cond.kind === 'any' ? normalize(text) : normalizeForValues(text);
  if (cond.kind === 'any') {
    var tl = asciiLower(t);
    for (var i = 0; i < cond.alts.length; i++) {
      if (tl.indexOf(asciiLower(normalize(cond.alts[i]))) !== -1) return true;
    }
    return false;
  }
  if (cond.kind === 'has') {
    return findValues(cond.of, t).some(function (f) { return sameValue(cond.of, f, cond.value); });
  }
  if (cond.kind === 'trk' || cond.kind === 'ord' || cond.kind === 'date' || cond.kind === 'amount') {
    var kind = cond.kind;
    return findValues(kind, t).some(function (f) {
      return !cond.allowed.some(function (a) { return sameValue(kind, f, a); });   // a value that is not on the list
    });
  }
  throw new Error('unknown condition kind');
}

// Does one condition match any of the fields? Each field is read on its own (contract 5.1).
function conditionMatchesAny(cond, fields) {
  for (var i = 0; i < fields.length; i++) if (conditionMatches(cond, fields[i])) return true;
  return false;
}

function splitTools(s) {
  return String(s === null || s === undefined ? '' : s).split(';')
    .map(function (x) { return x.trim(); })
    .filter(function (x) { return x !== ''; });
}

function str(v) { return v === null || v === undefined ? '' : String(v); }

/*
 * Score one email: the four machine checks of contract 5.1. The checklist (docs/review_checklist.md)
 * is judged by a person and reported separately (contract 5.4).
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
  // Each field is read on its own: the fields are never joined, so a value cannot run from one into the next.
  var draftFields = [subject, body];
  if (expRoute === 'escalate') {
    res.include_pass = normalize(subject) === '' && normalize(body) === '';
    if (!res.include_pass) res.include_missing = '(escalate: draft subject and body must be empty)';
  } else {
    var missing = inc.filter(function (c) { return !conditionMatchesAny(c, draftFields); });
    res.include_pass = missing.length === 0;
    res.include_missing = missing.map(function (c) { return c.label; }).join(' ;; ');
  }

  var checkedFields = [subject, body, str(draft.reason)];
  var hits = exc.filter(function (c) { return conditionMatchesAny(c, checkedFields); });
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
 *           "extract":  [ { "id": "...", "text": "..." } ] }
 * stdout: { "validate": [ { "id", "error": null | "...", "count": n, "labels": [..], "kinds": [..] } ],
 *           "score":    [ { "id", "error": null | "...", "result": {...} } ],
 *           "extract":  [ { "id", "dates": [{y,m,d}], "amounts": ['75.00' | '?<token>'], "orders": ['10412' | '?<token>'],
 *                           "tracking": ['48213097' | '?<token>'] } ] }
 *         "kinds" gives each condition's kind: has, trk, ord, date, amount or any.
 */
function runCli() {
  var fs = require('fs');
  var input = JSON.parse(fs.readFileSync(0, 'utf8'));
  var out = { validate: [], score: [], extract: [] };
  (input.validate || []).forEach(function (v) {
    try {
      var conds = parseConditions(v.cell, v.column);
      out.validate.push({ id: v.id, error: null, count: conds.length, labels: conds.map(function (c) { return c.label; }),
        kinds: conds.map(function (c) { return c.kind; }) });
    } catch (e) { out.validate.push({ id: v.id, error: e.message, count: 0, labels: [], kinds: [] }); }
  });
  (input.score || []).forEach(function (j) {
    try { out.score.push({ id: j.id, error: null, result: scoreEmail(j.expected, j.draft || null, j.log || null) }); }
    catch (e) { out.score.push({ id: j.id, error: e.message, result: null }); }
  });
  (input.extract || []).forEach(function (x) {
    var t = normalizeForValues(x.text);
    out.extract.push({ id: x.id, dates: findDates(t), amounts: findAmounts(t), orders: findOrderNumbers(t),
      tracking: findTrackingNumbers(t) });
  });
  process.stdout.write(JSON.stringify(out));
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { normalize: normalize, normalizeForValues: normalizeForValues, asciiLower: asciiLower, parseConditions: parseConditions,
    findTrackingNumbers: findTrackingNumbers, findDates: findDates, findAmounts: findAmounts,
    findOrderNumbers: findOrderNumbers, conditionMatches: conditionMatches, conditionMatchesAny: conditionMatchesAny,
    scoreEmail: scoreEmail };
}
if (typeof require !== 'undefined' && typeof module !== 'undefined' && require.main === module) {
  runCli();
}
