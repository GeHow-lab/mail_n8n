#!/usr/bin/env node
// Fake Anthropic Messages API for the pairing_fix test (evidence/pairing_fix/brief.md section 5.2).
// Node standard library only. It never calls a real model and never makes an outbound request.
//
// usage: node fake_model.js --port <port> --answers <file>[,<file>...] --log <requests.jsonl> [--host 127.0.0.1]
//
// Fixed input, fixed answer: the email_id is read from the first user message (the Triage Agent puts the email
// there as JSON, "email_id" first) and looked up in the answer tables. An email_id that is in no table gets an
// error (HTTP 400, Anthropic error shape); there is no default answer.
// Round 1 (no tool_result in the request): if the entry has tool_calls, answer with all of them as tool_use
// blocks in one turn (stop_reason tool_use); n8n then runs the tool nodes itself and calls again. Otherwise the
// final answer right away. Round 2 (the request carries tool_result blocks): the final answer.
// The final answer is a tool_use of format_final_json_response (the tool n8n's agent adds for its output parser
// and tells the model to use) carrying route, reason, draft_subject and draft_body from the table. If the
// format tool's input schema has a single property "output", the four fields are wrapped in it.
// Tool results are never made up here: they come only from what n8n sends back in the tool_result blocks.
//
// Every request is logged as one JSON line: seq, time, email_id, round, what was answered (tool_call, final or
// error), the tool names and inputs answered, and for round 2 a digest of each tool_result received (order ids
// or faq ids found in it, or its error text).
'use strict';
const http = require('http');
const fs = require('fs');

function arg(name, def) {
  const i = process.argv.indexOf('--' + name);
  return i >= 0 && i + 1 < process.argv.length ? process.argv[i + 1] : def;
}
const PORT = Number(arg('port', '0'));
const HOST = arg('host', '127.0.0.1');
const LOG = arg('log', '');
const ANSWER_FILES = String(arg('answers', '')).split(',').filter((s) => s !== '');
if (!PORT || !LOG || ANSWER_FILES.length === 0) {
  console.error('usage: node fake_model.js --port <port> --answers <file>[,<file>] --log <file> [--host 127.0.0.1]');
  process.exit(2);
}
const ANSWERS = {};
for (const f of ANSWER_FILES) {
  const table = JSON.parse(fs.readFileSync(f, 'utf8'));
  for (const [id, entry] of Object.entries(table.answers)) {
    if (ANSWERS[id] !== undefined) {
      console.error('email_id ' + id + ' is in more than one answer table');
      process.exit(2);
    }
    ANSWERS[id] = entry;
  }
}
let seq = 0;

function log(obj) {
  fs.appendFileSync(LOG, JSON.stringify(obj) + '\n');
}

function textOf(content) {
  if (typeof content === 'string') return content;
  if (Array.isArray(content)) {
    return content.map((b) => (b && b.type === 'text' ? b.text : '')).join('');
  }
  return '';
}

function findEmailId(body) {
  const msgs = Array.isArray(body.messages) ? body.messages : [];
  const firstUser = msgs.find((m) => m.role === 'user');
  if (!firstUser) return null;
  const m = /"email_id":\s*"([^"\\]+)"/.exec(textOf(firstUser.content));
  return m ? m[1] : null;
}

function toolResults(body) {
  // tool_result blocks in the request, with the tool name taken from the matching tool_use block
  const names = {};
  const out = [];
  for (const m of body.messages || []) {
    if (!Array.isArray(m.content)) continue;
    for (const b of m.content) {
      if (b && b.type === 'tool_use') names[b.id] = b.name;
      if (b && b.type === 'tool_result') out.push({ id: b.tool_use_id, block: b });
    }
  }
  return out.map((r) => ({ tool: names[r.id] || null, digest: digest(r.block) }));
}

function digest(block) {
  const raw = typeof block.content === 'string' ? block.content : textOf(block.content);
  const d = { is_error: block.is_error === true, chars: raw.length };
  let v;
  try {
    v = JSON.parse(raw);
  } catch (e) {
    d.text = raw.slice(0, 300);
    return d;
  }
  const rows = Array.isArray(v) ? v : [v];
  const orderIds = rows.map((r) => (r && typeof r === 'object' ? r.order_id : undefined)).filter((x) => x !== undefined);
  const faqIds = rows.map((r) => (r && typeof r === 'object' ? r.faq_id : undefined)).filter((x) => x !== undefined);
  const errors = rows.map((r) => (r && typeof r === 'object' ? r.error : undefined)).filter((x) => x !== undefined);
  d.rows = Array.isArray(v) ? v.length : null;
  if (orderIds.length) d.order_ids = orderIds;
  if (faqIds.length) d.faq_ids = faqIds;
  if (errors.length) d.errors = errors.map((e) => String(e).slice(0, 300));
  if (!orderIds.length && !faqIds.length && !errors.length) d.text = raw.slice(0, 300);
  return d;
}

function finalInput(body, entry) {
  const four = {
    route: entry.final.route,
    reason: entry.final.reason,
    draft_subject: entry.final.draft_subject,
    draft_body: entry.final.draft_body,
  };
  const tool = (body.tools || []).find((t) => t.name === 'format_final_json_response');
  const props = tool && tool.input_schema && tool.input_schema.properties ? Object.keys(tool.input_schema.properties) : [];
  return props.length === 1 && props[0] === 'output' ? { output: four } : four;
}

function message(body, content, stopReason) {
  return {
    id: 'msg_fake_' + String(seq).padStart(4, '0'),
    type: 'message',
    role: 'assistant',
    model: body.model || 'fake',
    content,
    stop_reason: stopReason,
    stop_sequence: null,
    usage: { input_tokens: 100, output_tokens: 20 },
  };
}

function sendJson(res, status, obj) {
  const s = JSON.stringify(obj);
  res.writeHead(status, { 'content-type': 'application/json', 'content-length': Buffer.byteLength(s) });
  res.end(s);
}

function sendSse(res, msg) {
  res.writeHead(200, { 'content-type': 'text/event-stream', 'cache-control': 'no-cache' });
  const ev = (type, data) => res.write('event: ' + type + '\ndata: ' + JSON.stringify(Object.assign({ type }, data)) + '\n\n');
  ev('message_start', { message: Object.assign({}, msg, { content: [], stop_reason: null, usage: { input_tokens: 100, output_tokens: 0 } }) });
  msg.content.forEach((b, i) => {
    if (b.type === 'tool_use') {
      ev('content_block_start', { index: i, content_block: { type: 'tool_use', id: b.id, name: b.name, input: {} } });
      ev('content_block_delta', { index: i, delta: { type: 'input_json_delta', partial_json: JSON.stringify(b.input) } });
    } else {
      ev('content_block_start', { index: i, content_block: { type: 'text', text: '' } });
      ev('content_block_delta', { index: i, delta: { type: 'text_delta', text: b.text } });
    }
    ev('content_block_stop', { index: i });
  });
  ev('message_delta', { delta: { stop_reason: msg.stop_reason, stop_sequence: null }, usage: { output_tokens: 20 } });
  ev('message_stop', {});
  res.end();
}

function handleMessages(req, res, raw) {
  seq += 1;
  const entryLog = { seq, time: new Date().toISOString(), path: req.url };
  let body;
  try {
    body = JSON.parse(raw);
  } catch (e) {
    entryLog.answer = 'error';
    entryLog.error = 'request body is not JSON';
    log(entryLog);
    return sendJson(res, 400, { type: 'error', error: { type: 'invalid_request_error', message: 'fake model: request body is not JSON' } });
  }
  const emailId = findEmailId(body);
  const results = toolResults(body);
  const round = results.length === 0 ? 1 : 2;
  Object.assign(entryLog, {
    email_id: emailId,
    round,
    model: body.model,
    stream: body.stream === true,
    tools_offered: (body.tools || []).map((t) => t.name),
  });
  if (round === 2) entryLog.tool_results_received = results;
  const entry = emailId === null ? undefined : ANSWERS[emailId];
  if (entry === undefined) {
    entryLog.answer = 'error';
    entryLog.error = 'no answer for email_id ' + JSON.stringify(emailId);
    log(entryLog);
    return sendJson(res, 400, {
      type: 'error',
      error: { type: 'invalid_request_error', message: 'fake model: no answer for email_id ' + JSON.stringify(emailId) },
    });
  }
  let msg;
  const calls = Array.isArray(entry.tool_calls) ? entry.tool_calls : [];
  if (round === 1 && calls.length > 0) {
    const content = calls.map((c, i) => ({
      type: 'tool_use',
      id: 'toolu_fake_' + emailId.replace(/[^A-Za-z0-9]/g, '') + '_' + (i + 1),
      name: c.tool,
      input: c.input,
    }));
    msg = message(body, content, 'tool_use');
    entryLog.answer = 'tool_call';
    entryLog.tool_calls = calls.map((c) => ({ tool: c.tool, input: c.input }));
  } else {
    const input = finalInput(body, entry);
    msg = message(body, [{
      type: 'tool_use',
      id: 'toolu_fake_' + emailId.replace(/[^A-Za-z0-9]/g, '') + '_final',
      name: 'format_final_json_response',
      input,
    }], 'tool_use');
    entryLog.answer = 'final';
    entryLog.final_route = entry.final.route;
    entryLog.final_wrapped_in_output = Object.prototype.hasOwnProperty.call(input, 'output');
  }
  log(entryLog);
  if (body.stream === true) return sendSse(res, msg);
  return sendJson(res, 200, msg);
}

const server = http.createServer((req, res) => {
  const chunks = [];
  req.on('data', (c) => chunks.push(c));
  req.on('end', () => {
    const raw = Buffer.concat(chunks).toString('utf8');
    if (req.method === 'POST' && req.url.startsWith('/v1/messages')) return handleMessages(req, res, raw);
    if (req.method === 'GET' && req.url.startsWith('/v1/models')) {
      return sendJson(res, 200, { data: [{ type: 'model', id: 'claude-haiku-5-5', display_name: 'fake' }], has_more: false });
    }
    seq += 1;
    log({ seq, time: new Date().toISOString(), path: req.url, method: req.method, answer: 'error', error: 'unknown path' });
    return sendJson(res, 404, { type: 'error', error: { type: 'not_found_error', message: 'fake model: unknown path' } });
  });
});
server.listen(PORT, HOST, () => {
  log({ seq: 0, time: new Date().toISOString(), event: 'listening', host: HOST, port: PORT,
    answer_files: ANSWER_FILES.map((f) => f.split('/').pop()), email_ids: Object.keys(ANSWERS).sort() });
});
