-- Área de clientes: correo con el que entra cada uno, dónde funciona su web y sus solicitudes
ALTER TABLE sites ADD COLUMN email TEXT;    -- en minúsculas; sin correo no puede entrar
ALTER TABLE sites ADD COLUMN hosting TEXT;  -- Cloudflare | Vercel | Otro
CREATE INDEX idx_sites_email ON sites(email);

CREATE TABLE requests (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  site_id INTEGER NOT NULL REFERENCES sites(id) ON DELETE CASCADE,
  kind TEXT NOT NULL DEFAULT 'cambio',      -- cambio | datos (Ley 21.719)
  text TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'recibido',  -- recibido | en proceso | listo
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX idx_requests_site ON requests(site_id);
