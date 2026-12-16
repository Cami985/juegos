-- Consolas en el inventario: cada fila es un juego o una consola
-- (pegar en Supabase → SQL Editor → Run; se puede ejecutar más de una vez)
alter table public.games add column if not exists kind text not null default 'game';
alter table public.games drop constraint if exists games_kind_check;
alter table public.games add constraint games_kind_check check (kind in ('game', 'console'));
