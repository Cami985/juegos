# Juegos

Inventario personal de juegos de consola. Privado: cada cuenta solo ve sus propios juegos. Se puede entrar o crear una cuenta nueva (es la misma cuenta que en la web de cartas).

- **Web:** GitHub Pages (`index.html`), sin dominio propio.
- **Datos:** la misma Supabase que la web de cartas (`Cami985/tcg`), en una tabla propia `games`
  (tabla y reglas de seguridad en `supabase/juegos.sql`). Cada usuario solo ve y cambia sus propios juegos.
- **Pestañas:** por consola, por género y «Sellados». Los precios solo se usan en «Sellados» y se escriben a mano.
- **Portadas:** si no pones una, se busca sola en Wikipedia (la imagen principal del artículo del juego).
