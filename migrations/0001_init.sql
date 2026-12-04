-- Panel de admin: páginas hechas y cobros
CREATE TABLE sites (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,              -- nombre del negocio / página
  client TEXT,                     -- nombre del cliente
  phone TEXT,                      -- WhatsApp del cliente
  url TEXT,
  plan TEXT,
  setup_fee INTEGER NOT NULL DEFAULT 0,    -- pago inicial (CLP)
  monthly_fee INTEGER NOT NULL DEFAULT 0,  -- mensualidad (CLP)
  billing_day INTEGER NOT NULL DEFAULT 5,  -- día del mes en que se cobra
  start_month TEXT NOT NULL,       -- YYYY-MM primera mensualidad
  end_month TEXT,                  -- YYYY-MM última mensualidad (null = sigue activa)
  domain_expires TEXT,             -- YYYY-MM-DD vencimiento del dominio
  notes TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE payments (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  site_id INTEGER NOT NULL REFERENCES sites(id) ON DELETE CASCADE,
  kind TEXT NOT NULL DEFAULT 'mensualidad', -- mensualidad | inicial | dominio | otro
  period TEXT,                     -- YYYY-MM (solo mensualidades)
  amount INTEGER NOT NULL,
  paid_on TEXT NOT NULL,           -- YYYY-MM-DD
  method TEXT,
  notes TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX idx_payments_site ON payments(site_id);
CREATE INDEX idx_payments_paid_on ON payments(paid_on);

CREATE TABLE login_attempts (
  ip TEXT NOT NULL,
  at INTEGER NOT NULL
);
CREATE INDEX idx_login_attempts ON login_attempts(ip, at);
