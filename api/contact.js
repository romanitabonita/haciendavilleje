// Contact form for haciendavilleje.com: POST /api/contact -> one email through Resend.
// The form posts application/x-www-form-urlencoded; the page script may post JSON and ask for JSON back.
// Env: RESEND_API_KEY (required, Secret), CONTACT_TO, CONTACT_FROM (optional overrides).

const TO = process.env.CONTACT_TO || "informacion@haciendavilleje.com";
const FROM = process.env.CONTACT_FROM || "Formulario web Hacienda Villejé <formulario@haciendavilleje.com>";
const LIMITS = { fname: 100, lname: 100, email: 200, website: 100, message: 5000 };
const EMAIL_RE = /^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]{2,}$/;

export function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
}

export async function readFields(request) {
  const type = request.headers.get("content-type") || "";
  if (type.includes("application/json")) {
    const body = await request.json().catch(() => ({}));
    return body && typeof body === "object" ? body : {};
  }
  const form = await request.formData().catch(() => null);
  return form ? Object.fromEntries(form.entries()) : {};
}

export function validate(raw) {
  const f = {};
  for (const k of Object.keys(LIMITS)) f[k] = typeof raw[k] === "string" ? raw[k].trim() : "";
  const errors = [];
  if (!f.fname) errors.push("fname");
  if (!f.lname) errors.push("lname");
  if (!EMAIL_RE.test(f.email)) errors.push("email");
  for (const [k, max] of Object.entries(LIMITS)) if (f[k].length > max) errors.push(k);
  // Honeypot: a hidden field people never see; bots fill it.
  const spam = typeof raw.company === "string" && raw.company.trim() !== "";
  return { fields: f, errors: [...new Set(errors)], spam };
}

export function buildEmail(f) {
  const name = `${f.fname} ${f.lname}`.replace(/[\r\n]+/g, " ");
  const rows = [["Nombre", name], ["Correo", f.email], ["Cupón de descuento", f.website || "(ninguno)"]];
  const text = rows.map(([k, v]) => `${k}: ${v}`).join("\n") + `\n\nMensaje:\n${f.message || "(sin mensaje)"}\n`;
  const html =
    "<table>" + rows.map(([k, v]) => `<tr><td><b>${escapeHtml(k)}</b></td><td>${escapeHtml(v)}</td></tr>`).join("") + "</table>" +
    `<p><b>Mensaje</b></p><p style="white-space:pre-wrap">${escapeHtml(f.message || "(sin mensaje)")}</p>`;
  return { from: FROM, to: [TO], reply_to: [f.email], subject: `Mensaje de la web: ${name}`.slice(0, 200), text, html };
}

function reply(request, status, ok, code) {
  const wantsJson = (request.headers.get("accept") || "").includes("application/json");
  if (wantsJson) return Response.json({ ok, code }, { status });
  const url = new URL("/contacto/", request.url);
  url.searchParams.set(ok ? "enviado" : "error", ok ? "1" : code);
  return Response.redirect(url.toString(), 303);
}

export default {
  async fetch(request) {
    if (request.method !== "POST") {
      return new Response("Method Not Allowed", { status: 405, headers: { Allow: "POST" } });
    }
    const { fields, errors, spam } = validate(await readFields(request));
    if (spam) return reply(request, 200, true, "ok"); // pretend success, send nothing
    if (errors.length) return reply(request, 400, false, "campos");
    const key = process.env.RESEND_API_KEY;
    if (!key) {
      console.error("contact: RESEND_API_KEY is not set");
      return reply(request, 500, false, "envio");
    }
    try {
      const res = await fetch("https://api.resend.com/emails", {
        method: "POST",
        headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
        body: JSON.stringify(buildEmail(fields)),
      });
      if (!res.ok) {
        console.error("contact: Resend answered", res.status, (await res.text()).slice(0, 300));
        return reply(request, 502, false, "envio");
      }
      return reply(request, 200, true, "ok");
    } catch (err) {
      console.error("contact: Resend unreachable", String(err));
      return reply(request, 502, false, "envio");
    }
  },
};
