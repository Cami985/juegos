-- Precio estimado de los sellados (lo rellena la tarea diaria de GitHub con la API de eBay España)
-- (pegar en Supabase → SQL Editor → Run; se puede ejecutar más de una vez)
alter table public.games add column if not exists est_price numeric(10,2);
alter table public.games add column if not exists est_n integer;
alter table public.games add column if not exists est_at timestamptz;
