// node --test api/contact.test.js
import { test, beforeEach, afterEach } from "node:test";
import assert from "node:assert/strict";
import handler, { escapeHtml, validate, buildEmail } from "./contact.js";

const URL_ = "https://haciendavilleje.com/api/contact";
const good = { fname: "Ana", lname: "López", email: "ana@example.com", website: "", message: "Hola <b>boda</b> & más" };
let calls, realFetch;

function formRequest(fields, accept) {
  const headers = { "content-type": "application/x-www-form-urlencoded" };
  if (accept) headers.accept = accept;
  return new Request(URL_, { method: "POST", headers, body: new URLSearchParams(fields).toString() });
}

beforeEach(() => {
  calls = [];
  realFetch = globalThis.fetch;
  process.env.RESEND_API_KEY = "test-key";
  globalThis.fetch = async (url, init) => { calls.push({ url, init }); return new Response('{"id":"x"}', { status: 200 }); };
});
afterEach(() => { globalThis.fetch = realFetch; delete process.env.RESEND_API_KEY; });

test("escapes HTML", () => assert.equal(escapeHtml(`<a href="x">&'</a>`), "&lt;a href=&quot;x&quot;&gt;&amp;&#39;&lt;/a&gt;"));

test("validate flags missing names and a bad email", () => {
  assert.deepEqual(validate({ fname: " ", lname: "", email: "nope" }).errors, ["fname", "lname", "email"]);
  assert.deepEqual(validate(good).errors, []);
});

test("buildEmail sends to the inbox with reply-to the visitor and escaped HTML", () => {
  const e = buildEmail(validate(good).fields);
  assert.deepEqual(e.to, ["informacion@haciendavilleje.com"]);
  assert.deepEqual(e.reply_to, ["ana@example.com"]);
  assert.match(e.from, /@haciendavilleje\.com>$/);
  assert.match(e.html, /Hola &lt;b&gt;boda&lt;\/b&gt; &amp; más/);
  assert.match(e.text, /Hola <b>boda<\/b> & más/);
});

test("a good form post sends once and redirects to the thank-you state", async () => {
  const res = await handler.fetch(formRequest(good));
  assert.equal(res.status, 303);
  assert.equal(res.headers.get("location"), "https://haciendavilleje.com/contacto/?enviado=1");
  assert.equal(calls.length, 1);
  assert.equal(calls[0].url, "https://api.resend.com/emails");
  assert.equal(calls[0].init.headers.Authorization, "Bearer test-key");
});

test("JSON callers get JSON back", async () => {
  const res = await handler.fetch(formRequest(good, "application/json"));
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true, code: "ok" });
});

test("invalid fields send nothing", async () => {
  const res = await handler.fetch(formRequest({ ...good, email: "bad" }, "application/json"));
  assert.equal(res.status, 400);
  assert.equal(calls.length, 0);
});

test("the honeypot pretends success and sends nothing", async () => {
  const res = await handler.fetch(formRequest({ ...good, company: "spam inc" }));
  assert.equal(res.status, 303);
  assert.equal(calls.length, 0);
});

test("a Resend failure reports an error to the visitor", async () => {
  globalThis.fetch = async () => new Response('{"message":"domain not verified"}', { status: 403 });
  const res = await handler.fetch(formRequest(good));
  assert.equal(res.headers.get("location"), "https://haciendavilleje.com/contacto/?error=envio");
});

test("a missing key never calls Resend", async () => {
  delete process.env.RESEND_API_KEY;
  const res = await handler.fetch(formRequest(good, "application/json"));
  assert.equal(res.status, 500);
  assert.equal(calls.length, 0);
});

test("GET is refused", async () => {
  const res = await handler.fetch(new Request(URL_));
  assert.equal(res.status, 405);
});
