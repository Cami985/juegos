-- Juegos: tabla privada del inventario de juegos de consola
-- (pegar entero en Supabase → SQL Editor → Run; se puede ejecutar más de una vez)
-- Cada usuario solo ve y cambia sus propios juegos. Nadie sin sesión puede leer nada.

create table if not exists public.games (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  title text not null check (length(title) between 1 and 200),
  platform text not null default '',
  genre text not null default '',
  sealed boolean not null default false,
  price numeric(10,2) check (price is null or price >= 0),
  cover text,
  notes text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists games_user_idx on public.games (user_id);

alter table public.games enable row level security;

drop policy if exists "leer mis juegos" on public.games;
create policy "leer mis juegos" on public.games for select
  using (user_id = auth.uid());
drop policy if exists "crear mis juegos" on public.games;
create policy "crear mis juegos" on public.games for insert
  with check (user_id = auth.uid());
drop policy if exists "editar mis juegos" on public.games;
create policy "editar mis juegos" on public.games for update
  using (user_id = auth.uid()) with check (user_id = auth.uid());
drop policy if exists "borrar mis juegos" on public.games;
create policy "borrar mis juegos" on public.games for delete
  using (user_id = auth.uid());

revoke all on public.games from anon;
grant select, insert, update, delete on public.games to authenticated;
grant all on public.games to service_role;
