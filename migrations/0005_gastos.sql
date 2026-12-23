-- Gastos del emprendimiento
CREATE TABLE expenses (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,                    -- en qué se gastó
  category TEXT,
  amount INTEGER NOT NULL,               -- CLP
  frequency TEXT NOT NULL DEFAULT 'una vez', -- una vez | mensual | anual
  spent_on TEXT NOT NULL,                -- YYYY-MM-DD (primer cobro si se repite)
  end_month TEXT,                        -- YYYY-MM último mes si se repite (null = sigue)
  notes TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
