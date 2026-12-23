// Worker de DevWeb: sirve el sitio estático y protege /admin, /api y /clientes.
// /clientes usa Cloudflare Access (código al correo): variables ACCESS_TEAM y ACCESS_AUD.
// Secreto necesario: ADMIN_PASSWORD (npx wrangler secret put ADMIN_PASSWORD)

const COOKIE = "dw_admin";
const SESSION_DAYS = 30;
const MAX_FAILS = 8;          // intentos fallidos permitidos...
const FAIL_WINDOW = 15 * 60;  // ...en esta ventana (segundos)

const SECURITY_HEADERS = {
  "Cache-Control": "no-store",
  "X-Robots-Tag": "noindex, nofollow",
  "X-Frame-Options": "DENY",
  "X-Content-Type-Options": "nosniff",
  "Referrer-Policy": "same-origin",
};

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const path = url.pathname;
    try {
      if (path === "/resena" || path === "/resena/") {
        // Enlace corto para que los clientes dejen su reseña en Google
        return Response.redirect(env.REVIEW_URL || url.origin + "/", 302);
      }
      if (path.startsWith("/api/")) return await api(req, env, url);
      if (path === "/clientes" || path.startsWith("/clientes/")) return await clientArea(req, env, url);
      if (path === "/admin" || path.startsWith("/admin/")) return await adminPage(req, env, url);
    } catch (err) {
      console.error(err);
      return json({ error: "Error interno" }, 500);
    }
    return env.ASSETS.fetch(req);
  },
};

/* ---------- Páginas ---------- */

async function adminPage(req, env, url) {
  if (url.pathname === "/admin") return Response.redirect(url.origin + "/admin/", 302);
  if (!(await isAuthed(req, env))) {
    return withHeaders(new Response(LOGIN_HTML, { headers: { "Content-Type": "text/html; charset=utf-8" } }));
  }
  // /admin/ver/?id=N muestra la pantalla del cliente, con la sesión del panel.
  const page = url.pathname.startsWith("/admin/ver") ? "/clientes/" : "/admin/";
  const res = await env.ASSETS.fetch(new Request(url.origin + page, req));
  return withHeaders(res);
}

/* ---------- Área de clientes ---------- */

// Cada persona ve solo las páginas registradas con el correo que Access verificó.
async function clientArea(req, env, url) {
  const path = url.pathname;
  if (path === "/clientes") return Response.redirect(url.origin + "/clientes/", 302);
  const email = await accessEmail(req, env);
  if (!email) return withHeaders(new Response("Acceso no autorizado", { status: 403, headers: { "Content-Type": "text/plain; charset=utf-8" } }));

  if (!path.startsWith("/clientes/api/")) {
    return withHeaders(await env.ASSETS.fetch(new Request(url.origin + "/clientes/", req)));
  }

  const sites = await clientSites(env, "email=?", email);

  if (path === "/clientes/api/data" && req.method === "GET") {
    return json({ email, sites: await withDetails(env, sites) });
  }

  if (path === "/clientes/api/requests" && req.method === "POST") {
    if (!sameOrigin(req, url)) return json({ error: "Origen no permitido" }, 403);
    const b = await readBody(req);
    const site = sites.find((s) => s.id === Number(b.site_id));
    if (!site) return json({ error: "No encontrado" }, 404);
    const text = str(b.text, 500);
    if (!text) return json({ error: "Escribe lo que necesitas" }, 400);
    const { n } = await env.DB.prepare("SELECT COUNT(*) AS n FROM requests WHERE site_id=? AND status<>'listo'").bind(site.id).first();
    if (n >= 20) return json({ error: "Tienes muchos pedidos abiertos. Escríbeme por WhatsApp." }, 429);
    await env.DB.prepare("INSERT INTO requests (site_id, kind, text) VALUES (?, ?, ?)")
      .bind(site.id, b.kind === "datos" ? "datos" : "cambio", text).run();
    return json({ ok: true }, 201);
  }
  return json({ error: "No encontrado" }, 404);
}

// Solo las columnas que el cliente puede ver: las notas del panel no salen.
async function clientSites(env, where, value) {
  const { results } = await env.DB.prepare(
    `SELECT id, name, client, phone, url, plan, setup_fee, monthly_fee, billing_day, start_month, end_month, domain_expires, hosting, extra_urls, extras, normal_fee
     FROM sites WHERE ${where} ORDER BY name COLLATE NOCASE`
  ).bind(value).all();
  return results;
}

async function withDetails(env, sites) {
  for (const s of sites) {
    const [payments, requests] = await env.DB.batch([
      env.DB.prepare("SELECT kind, period, amount, paid_on FROM payments WHERE site_id=? ORDER BY paid_on DESC, id DESC").bind(s.id),
      env.DB.prepare("SELECT kind, text, status, created_at FROM requests WHERE site_id=? ORDER BY id DESC").bind(s.id),
    ]);
    s.payments = payments.results;
    s.requests = requests.results;
  }
  return sites;
}

// Comprueba la firma del token que agrega Access. Si falta configuración, no entra nadie.
async function accessEmail(req, env) {
  const token = req.headers.get("Cf-Access-Jwt-Assertion");
  if (!token || !env.ACCESS_TEAM || !env.ACCESS_AUD) return null;
  const bytes = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
  const parse = (s) => JSON.parse(new TextDecoder().decode(bytes(s)));
  try {
    const [h, p, sig] = token.split(".");
    const head = parse(h), body = parse(p);
    if (head.alg !== "RS256" || ![].concat(body.aud).includes(env.ACCESS_AUD)) return null;
    if (body.iss !== `https://${env.ACCESS_TEAM}` || !(body.exp > Date.now() / 1000)) return null;
    const { keys } = await (await fetch(`https://${env.ACCESS_TEAM}/cdn-cgi/access/certs`)).json();
    const jwk = keys.find((k) => k.kid === head.kid);
    if (!jwk) return null;
    const key = await crypto.subtle.importKey("jwk", jwk, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["verify"]);
    const ok = await crypto.subtle.verify("RSASSA-PKCS1-v1_5", key, bytes(sig), new TextEncoder().encode(`${h}.${p}`));
    return ok && typeof body.email === "string" ? body.email.trim().toLowerCase() : null;
  } catch {
    return null;
  }
}

/* ---------- API ---------- */

async function api(req, env, url) {
  const path = url.pathname;
  const method = req.method;

  if (method !== "GET" && !sameOrigin(req, url)) return json({ error: "Origen no permitido" }, 403);

  if (path === "/api/login" && method === "POST") return login(req, env);
  if (path === "/api/logout" && method === "POST") {
    return json({ ok: true }, 200, { "Set-Cookie": `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=0` });
  }

  if (!(await isAuthed(req, env))) return json({ error: "No autorizado" }, 401);

  if (path === "/api/data" && method === "GET") {
    const [sites, payments, requests, expenses] = await env.DB.batch([
      env.DB.prepare("SELECT * FROM sites ORDER BY name COLLATE NOCASE"),
      env.DB.prepare("SELECT * FROM payments ORDER BY paid_on DESC, id DESC"),
      env.DB.prepare("SELECT * FROM requests ORDER BY status='listo', id DESC"),
      env.DB.prepare("SELECT * FROM expenses ORDER BY spent_on DESC, id DESC"),
    ]);
    return json({ sites: sites.results, payments: payments.results, requests: requests.results, expenses: expenses.results, review_ready: !!env.REVIEW_URL });
  }

  let m;
  if ((m = path.match(/^\/api\/preview\/(\d+)$/)) && method === "GET") {
    const site = await env.DB.prepare("SELECT email FROM sites WHERE id=?").bind(Number(m[1])).first();
    if (!site) return json({ error: "No encontrado" }, 404);
    // Con correo, el cliente ve todas las páginas que lo comparten.
    const sites = site.email ? await clientSites(env, "email=?", site.email) : await clientSites(env, "id=?", Number(m[1]));
    return json({ email: site.email, sites: await withDetails(env, sites) });
  }
  if ((m = path.match(/^\/api\/sites\/(\d+)\/review$/)) && method === "PATCH") {
    const { status } = await readBody(req);
    const value = status === "pedida" || status === "dejada" ? status : null;
    const row = await env.DB.prepare("UPDATE sites SET review_status=? WHERE id=? RETURNING *").bind(value, Number(m[1])).first();
    return row ? json(row) : json({ error: "No encontrado" }, 404);
  }
  if ((m = path.match(/^\/api\/requests\/(\d+)$/)) && method === "PATCH") {
    const { status } = await readBody(req);
    if (!["recibido", "en proceso", "listo"].includes(status)) return json({ error: "Estado inválido" }, 400);
    const row = await env.DB.prepare("UPDATE requests SET status=? WHERE id=? RETURNING *").bind(status, Number(m[1])).first();
    return row ? json(row) : json({ error: "No encontrado" }, 404);
  }
  if ((m = path.match(/^\/api\/(sites|payments|expenses)(?:\/(\d+))?$/))) {
    const [, table, idStr] = m;
    const id = idStr ? Number(idStr) : null;
    const clean = { sites: cleanSite, payments: cleanPayment, expenses: cleanExpense }[table];

    if (method === "POST" && !id) {
      const data = clean(await readBody(req));
      if (data.error) return json(data, 400);
      if (table === "payments" && !(await siteExists(env, data.site_id))) return json({ error: "Página no existe" }, 400);
      const cols = Object.keys(data);
      const row = await env.DB.prepare(
        `INSERT INTO ${table} (${cols.join(",")}) VALUES (${cols.map(() => "?").join(",")}) RETURNING *`
      ).bind(...Object.values(data)).first();
      return json(row, 201);
    }
    if (method === "PUT" && id) {
      const data = clean(await readBody(req));
      if (data.error) return json(data, 400);
      if (table === "payments" && !(await siteExists(env, data.site_id))) return json({ error: "Página no existe" }, 400);
      const cols = Object.keys(data);
      const row = await env.DB.prepare(
        `UPDATE ${table} SET ${cols.map((c) => `${c}=?`).join(",")} WHERE id=? RETURNING *`
      ).bind(...Object.values(data), id).first();
      return row ? json(row) : json({ error: "No encontrado" }, 404);
    }
    if (method === "DELETE" && id) {
      const stmts = [];
      if (table === "sites") stmts.push(
        env.DB.prepare("DELETE FROM payments WHERE site_id=?").bind(id),
        env.DB.prepare("DELETE FROM requests WHERE site_id=?").bind(id)
      );
      stmts.push(env.DB.prepare(`DELETE FROM ${table} WHERE id=?`).bind(id));
      await env.DB.batch(stmts);
      return json({ ok: true });
    }
  }
  return json({ error: "No encontrado" }, 404);
}

async function siteExists(env, id) {
  return !!(await env.DB.prepare("SELECT 1 FROM sites WHERE id=?").bind(id).first());
}

/* ---------- Validación ---------- */

const MONTH = /^\d{4}-(0[1-9]|1[0-2])$/;
const DATE = /^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/;

function str(v, max = 200) {
  if (v === undefined || v === null) return null;
  const s = String(v).trim().slice(0, max);
  return s === "" ? null : s;
}
function int(v, min, max) {
  const n = Number(v);
  if (!Number.isFinite(n)) return null;
  const r = Math.round(n);
  return r < min || r > max ? null : r;
}

function cleanSite(b) {
  const out = {
    name: str(b.name, 120),
    client: str(b.client, 120),
    phone: str(b.phone, 40),
    url: str(b.url, 300),
    plan: str(b.plan, 80),
    setup_fee: int(b.setup_fee ?? 0, 0, 100_000_000) ?? 0,
    monthly_fee: int(b.monthly_fee ?? 0, 0, 100_000_000),
    billing_day: int(b.billing_day ?? 5, 1, 31),
    start_month: str(b.start_month, 7),
    end_month: str(b.end_month, 7),
    domain_expires: str(b.domain_expires, 10),
    notes: str(b.notes, 2000),
    email: str(b.email, 200)?.toLowerCase() ?? null,
    hosting: str(b.hosting, 60),
    extra_urls: str(b.extra_urls, 500),
    extras: str(b.extras, 1000),
    normal_fee: int(b.normal_fee, 1, 100_000_000), // vacío o 0 = sin descuento
  };
  if (!out.name) return { error: "Falta el nombre" };
  if (out.email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(out.email)) return { error: "Correo inválido" };
  if (out.monthly_fee === null) return { error: "Mensualidad inválida" };
  if (out.billing_day === null) return { error: "Día de cobro inválido" };
  if (!out.start_month || !MONTH.test(out.start_month)) return { error: "Mes de inicio inválido" };
  if (out.end_month && !MONTH.test(out.end_month)) return { error: "Mes de término inválido" };
  if (out.end_month && out.end_month < out.start_month) return { error: "El término es antes del inicio" };
  if (out.domain_expires && !DATE.test(out.domain_expires)) return { error: "Fecha de dominio inválida" };
  if (out.url && !/^https?:\/\//i.test(out.url)) out.url = "https://" + out.url;
  return out;
}

const KINDS = ["mensualidad", "inicial", "dominio", "otro"];
function cleanPayment(b) {
  const out = {
    site_id: int(b.site_id, 1, Number.MAX_SAFE_INTEGER),
    kind: KINDS.includes(b.kind) ? b.kind : "mensualidad",
    period: str(b.period, 7),
    amount: int(b.amount, 0, 100_000_000),
    paid_on: str(b.paid_on, 10),
    method: str(b.method, 60),
    notes: str(b.notes, 1000),
  };
  if (!out.site_id) return { error: "Elige la página" };
  if (out.amount === null) return { error: "Monto inválido" };
  if (!out.paid_on || !DATE.test(out.paid_on)) return { error: "Fecha de pago inválida" };
  if (out.kind === "mensualidad") {
    if (!out.period || !MONTH.test(out.period)) return { error: "Indica el mes que se paga" };
  } else out.period = null;
  return out;
}

const FREQUENCIES = ["una vez", "mensual", "anual"];
function cleanExpense(b) {
  const out = {
    name: str(b.name, 120),
    category: str(b.category, 60),
    amount: int(b.amount, 1, 100_000_000),
    frequency: FREQUENCIES.includes(b.frequency) ? b.frequency : "una vez",
    spent_on: str(b.spent_on, 10),
    end_month: str(b.end_month, 7),
    notes: str(b.notes, 1000),
  };
  if (!out.name) return { error: "Indica en qué gastaste" };
  if (!b.amount || out.amount === null) return { error: "Monto inválido" };
  if (!out.spent_on || !DATE.test(out.spent_on)) return { error: "Fecha inválida" };
  if (out.frequency === "una vez") out.end_month = null;
  else if (out.end_month && !MONTH.test(out.end_month)) return { error: "Mes de término inválido" };
  else if (out.end_month && out.end_month < out.spent_on.slice(0, 7)) return { error: "El término es antes del inicio" };
  return out;
}

async function readBody(req) {
  const ct = req.headers.get("Content-Type") || "";
  if (!ct.includes("application/json")) return {};
  try { return (await req.json()) || {}; } catch { return {}; }
}

/* ---------- Sesión ---------- */

async function login(req, env) {
  if (!env.ADMIN_PASSWORD) return json({ error: "Falta configurar ADMIN_PASSWORD" }, 500);
  const ip = req.headers.get("CF-Connecting-IP") || "local";
  const now = Math.floor(Date.now() / 1000);

  const { n } = await env.DB.prepare("SELECT COUNT(*) AS n FROM login_attempts WHERE ip=? AND at>?")
    .bind(ip, now - FAIL_WINDOW).first();
  if (n >= MAX_FAILS) return json({ error: "Demasiados intentos. Espera 15 minutos." }, 429);

  const { password } = await readBody(req);
  const key = await hmacKey(env);
  const ok = typeof password === "string" && (await safeEqual(key, password, env.ADMIN_PASSWORD));
  if (!ok) {
    await env.DB.batch([
      env.DB.prepare("DELETE FROM login_attempts WHERE at<?").bind(now - FAIL_WINDOW),
      env.DB.prepare("INSERT INTO login_attempts (ip, at) VALUES (?, ?)").bind(ip, now),
    ]);
    return json({ error: "Contraseña incorrecta" }, 401);
  }
  await env.DB.prepare("DELETE FROM login_attempts WHERE ip=?").bind(ip).run();

  const exp = now + SESSION_DAYS * 86400;
  const token = `${exp}.${await sign(key, String(exp))}`;
  return json({ ok: true }, 200, {
    "Set-Cookie": `${COOKIE}=${token}; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age=${SESSION_DAYS * 86400}`,
  });
}

async function isAuthed(req, env) {
  if (!env.ADMIN_PASSWORD) return false;
  const cookie = req.headers.get("Cookie") || "";
  const m = cookie.match(new RegExp(`(?:^|;\\s*)${COOKIE}=(\\d+)\\.([A-Za-z0-9_-]+)`));
  if (!m) return false;
  const exp = Number(m[1]);
  if (exp < Date.now() / 1000) return false;
  const key = await hmacKey(env);
  return (await sign(key, m[1])) === m[2];
}

// La llave de sesión sale de la contraseña: si la cambias, se cierran todas las sesiones.
async function hmacKey(env) {
  const raw = await crypto.subtle.digest("SHA-256", new TextEncoder().encode("devweb-admin:" + env.ADMIN_PASSWORD));
  return crypto.subtle.importKey("raw", raw, { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
}
async function sign(key, msg) {
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(msg));
  return btoa(String.fromCharCode(...new Uint8Array(sig))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
async function safeEqual(key, a, b) {
  const [x, y] = await Promise.all([sign(key, "cmp:" + a), sign(key, "cmp:" + b)]);
  let diff = x.length ^ y.length;
  for (let i = 0; i < Math.min(x.length, y.length); i++) diff |= x.charCodeAt(i) ^ y.charCodeAt(i);
  return diff === 0;
}

function sameOrigin(req, url) {
  const origin = req.headers.get("Origin");
  return !origin || origin === url.origin;
}

/* ---------- Utilidades ---------- */

function json(data, status = 200, extra = {}) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "Content-Type": "application/json; charset=utf-8", ...SECURITY_HEADERS, ...extra },
  });
}
function withHeaders(res) {
  const r = new Response(res.body, res);
  for (const [k, v] of Object.entries(SECURITY_HEADERS)) r.headers.set(k, v);
  return r;
}

const LOGIN_HTML = `<!DOCTYPE html>
<html lang="es"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Admin · DevWeb</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0}
body{min-height:100vh;display:grid;place-items:center;background:#050505;color:#f4f4f5;font-family:"Space Grotesk",system-ui,sans-serif;padding:20px}
form{width:100%;max-width:360px;border:1px solid #1f1f23;background:#0d0d0f;border-radius:18px;padding:30px;display:grid;gap:16px}
.eyebrow{font-family:"JetBrains Mono",monospace;font-size:.75rem;letter-spacing:.18em;text-transform:uppercase;color:#c8ff3d}
h1{font-size:1.5rem}
input{width:100%;padding:13px 14px;border-radius:12px;border:1px solid #2c2c32;background:#050505;color:#f4f4f5;font:inherit;font-size:1rem}
input:focus{outline:2px solid #c8ff3d;outline-offset:1px}
button{padding:13px;border:0;border-radius:999px;background:#c8ff3d;color:#000;font:inherit;font-weight:600;font-size:1rem;cursor:pointer}
button:disabled{opacity:.6}
.err{color:#ff6b6b;font-size:.9rem;min-height:1.2em}
</style></head><body>
<form id="f">
  <span class="eyebrow">// DevWeb admin</span>
  <h1>Entrar</h1>
  <input type="password" id="pw" placeholder="Contraseña" autocomplete="current-password" required autofocus>
  <div class="err" id="err" role="alert"></div>
  <button id="btn">Entrar</button>
</form>
<script>
document.getElementById("f").onsubmit = async e => {
  e.preventDefault();
  const btn = document.getElementById("btn"), err = document.getElementById("err");
  btn.disabled = true; err.textContent = "";
  try {
    const r = await fetch("/api/login", { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ password: document.getElementById("pw").value }) });
    if (r.ok) return location.reload();
    err.textContent = (await r.json().catch(() => ({}))).error || "No se pudo entrar";
  } catch { err.textContent = "Sin conexión"; }
  btn.disabled = false;
};
</script></body></html>`;
