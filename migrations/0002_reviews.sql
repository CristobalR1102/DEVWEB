-- Seguimiento de reseñas de Google: null = sin pedir, 'pedida', 'dejada'
ALTER TABLE sites ADD COLUMN review_status TEXT;
