# Juegos

Inventario personal de juegos de consola. Privado: cada cuenta solo ve sus propios juegos. Se puede entrar o crear una cuenta nueva (es la misma cuenta que en la web de cartas).

- **Web:** GitHub Pages (`index.html`), sin dominio propio.
- **Datos:** la misma Supabase que la web de cartas (`Cami985/tcg`), en una tabla propia `games`
  (tabla y reglas de seguridad en `supabase/juegos.sql`). Cada usuario solo ve y cambia sus propios juegos.
- **Pestañas:** «Todo» y «Sellados». El selector de orden tiene A–Z, Z–A, por fecha (lista seguida) y «Por consola» o «Por género», que separan los juegos en secciones con botones para saltar a cada una. Los precios solo se usan en «Sellados» y se escriben a mano.
- **Autorrelleno:** al escribir el título (como sea: «fc27», «zelda tears», «tlou2») y la consola, se busca el juego en Wikipedia y Wikidata y se rellenan el nombre oficial, la carátula y el género. Se puede elegir otro de la lista o dejarlo tal cual.
