-- Fichas con más de una página, trabajos adicionales y precio normal cuando hay descuento
ALTER TABLE sites ADD COLUMN extra_urls TEXT;   -- otras páginas incluidas en la ficha, una por línea
ALTER TABLE sites ADD COLUMN extras TEXT;       -- trabajos adicionales que ve el cliente, uno por línea
ALTER TABLE sites ADD COLUMN normal_fee INTEGER; -- mensualidad normal (CLP) si se cobra menos; vacío si no hay descuento
