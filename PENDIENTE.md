# Pendiente

## Precio estimado de los sellados (eBay España)

Todo el código está hecho y subido: la web ya muestra el carrito de tiendas y el hueco del precio estimado,
y Supabase tiene las columnas `est_price`, `est_n` y `est_at`. Falta solo activar la tarea diaria
(`.github/workflows/precios.yml`), que hasta entonces termina sin hacer nada.

Pasos de la dueña (son sus claves; nunca en el chat ni en el código):
1. Crear una cuenta gratis en developer.ebay.com y una aplicación. En «Application Keys», keyset de **Production**:
   copiar el **App ID (Client ID)** y el **Cert ID (Client Secret)**.
   Al activar producción, eBay pide el aviso de borrado de cuentas: elegir que **no se guardan datos de usuarios de eBay**.
2. En GitHub → repositorio `juegos` → Settings → Secrets and variables → Actions, crear:
   - `EBAY_CLIENT_ID` (App ID)
   - `EBAY_CLIENT_SECRET` (Cert ID)
   - `SUPABASE_SECRET_KEY` (Supabase → Project Settings → API Keys → Secret key; la misma que en la web de cartas)

Después (Claude):
- Lanzar la tarea a mano (Actions → «Precio estimado de los sellados» → Run workflow) y revisar el registro.
- Comprobar que los precios tienen sentido y ajustar el filtro de anuncios de `scripts/precio_ebay.py` si hace falta
  (palabras del título que deben coincidir, anuncios que no son el juego, precios disparatados).
