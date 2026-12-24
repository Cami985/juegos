# Juegos

Inventario personal de juegos de consola. Privado: cada cuenta solo ve sus propios juegos. Se puede entrar o crear una cuenta nueva (es la misma cuenta que en la web de cartas).

- **Web:** Cloudflare (`index.html`, publicada desde `main`), en https://juegos.tcgtracker.es/.
- **Datos:** la misma Supabase que la web de cartas (`Cartuka/tcg`), en una tabla propia `games`
  (tabla y reglas de seguridad en `supabase/juegos.sql`). Cada usuario solo ve y cambia sus propios juegos.
- **Límites por usuario** (`supabase/limites.sql`): 2.000 juegos y unos 40 MB de fotos, porque los 500 MB gratuitos de Supabase se comparten con la web de cartas. Si se llega al límite, la web lo avisa al guardar.
- **Pestañas:** «Todo» y «Sellados». El selector de orden tiene A–Z, Z–A, por fecha (lista seguida) y «Por consola» o «Por género», que separan los juegos en secciones con botones para saltar a cada una. Los precios solo se usan en «Sellados» y se escriben a mano.
- **Autorrelleno:** al escribir el título (como sea: «fc27», «zelda tears», «tlou2») y la consola, se busca el juego en Wikipedia y Wikidata y se rellenan el nombre oficial, la carátula y el género. Se puede elegir otro de la lista o dejarlo tal cual.
- **Precio estimado de los sellados:** `.github/workflows/precios.yml` ejecuta `scripts/precio_ebay.py` cada día (todos los sellados) y cada hora (solo los nuevos). Usa la API oficial de eBay España: mediana de los anuncios «Nuevo» de compra inmediata con envío a España. En cada sellado, el carrito abre su búsqueda en PriceCharting, eBay España y Wallapop.

Secretos del repositorio (Settings → Secrets and variables → Actions):
- `SUPABASE_SECRET_KEY`: la Secret key del proyecto de Supabase (la misma que en la web de cartas).
- `EBAY_CLIENT_ID` y `EBAY_CLIENT_SECRET`: App ID y Cert ID del keyset de producción de developer.ebay.com.
- **Consolas:** al añadir se elige «Juego» o «Consola». Las consolas tienen su pestaña «Consolas» (también salen en «Todo», y en «Sellados» si están precintadas). Al escribirla (ps5 slim, switch oled…) se busca en Wikipedia: nombre correcto, modelo y foto (si el artículo solo tiene logo, la foto principal de Wikidata). Columna `kind` de `games`: `supabase/consolas.sql`.
