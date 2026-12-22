-- Límites por usuario en la tabla de juegos (pegar entero en Supabase → SQL Editor → Run; se puede ejecutar más de una vez)
--
-- Ejecútalo DESPUÉS de juegos.sql. El plan gratuito de Supabase tiene 500 MB, que comparten esta web y la de cartas:
-- esto evita que un solo usuario los llene.
--   * Máximo 2.000 juegos por usuario y unos 40 MB de fotos en total.
--   * Consola y género: 100 caracteres. Notas: 1.000. Cada foto o enlace de portada: 250.000 (la web reduce las fotos a menos).
-- La tarea automática de precios no cuenta para el máximo de juegos ni de fotos.
-- NOT VALID: los juegos ya guardados no se comprueban ahora, solo cuando se cambien.

alter table public.games drop constraint if exists games_text_limits;
alter table public.games add constraint games_text_limits check (
  length(platform) <= 100 and length(genre) <= 100
  and length(coalesce(notes, '')) <= 1000
  and length(coalesce(cover, '')) <= 250000
) not valid;

create or replace function public.check_game_limit()
returns trigger
language plpgsql set search_path = ''
as $$
declare
  n bigint;
  bytes bigint;
begin
  if current_user in ('service_role', 'postgres') then
    return new;
  end if;
  select count(*), coalesce(sum(pg_column_size(g.cover)), 0) into n, bytes
    from public.games g where g.user_id = new.user_id and g.id <> new.id;
  if tg_op = 'INSERT' and n >= 2000 then
    raise exception 'Has llegado al límite de 2.000 juegos';
  end if;
  if new.cover is not null and bytes + octet_length(new.cover) > 40000000 then
    raise exception 'Has llegado al límite de espacio para fotos';
  end if;
  return new;
end
$$;

drop trigger if exists check_game_limit on public.games;
create trigger check_game_limit before insert or update of cover on public.games
  for each row execute function public.check_game_limit();

-- Comprobación (solo lee): juegos ya guardados que pasan de los límites de texto o de foto. Debe salir 0.
-- Si no sale 0, esos juegos se siguen viendo, pero no se podrán cambiar hasta acortar lo que sobra.
select count(*) as juegos_fuera_de_limite from public.games
  where length(platform) > 100 or length(genre) > 100
     or length(coalesce(notes, '')) > 1000 or length(coalesce(cover, '')) > 250000;
