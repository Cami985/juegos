"""Precio estimado de los juegos sellados, sacado de eBay España con su API oficial (Browse API).

Para cada juego sellado busca anuncios «Nuevo» de compra inmediata que se envían a España,
se queda con los que llevan todas las palabras del título y guarda la mediana de sus precios.
No es un precio de venta cerrada: es lo que piden ahora los vendedores.

Env: SUPABASE_URL, SUPABASE_SECRET_KEY (salta las reglas de las filas), EBAY_CLIENT_ID, EBAY_CLIENT_SECRET.
Opción --new: solo los sellados sin estimado o con más de 20 horas.
"""
import base64, json, os, re, statistics, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

URL = os.environ["SUPABASE_URL"].rstrip("/")
KEY = os.environ["SUPABASE_SECRET_KEY"]
EBAY_ID = os.environ["EBAY_CLIENT_ID"]
EBAY_SECRET = os.environ["EBAY_CLIENT_SECRET"]
ONLY_NEW = "--new" in sys.argv


def http(method, url, body=None, headers=None):
    data = body if isinstance(body, (bytes, type(None))) else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    with urllib.request.urlopen(req, timeout=40) as r:
        raw = r.read()
        return json.loads(raw) if raw else None


def db(method, path, body=None, prefer=None):
    h = {"apikey": KEY, "Content-Type": "application/json"}
    if KEY.count(".") == 2:
        h["Authorization"] = "Bearer " + KEY  # legacy JWT keys
    if prefer:
        h["Prefer"] = prefer
    return http(method, URL + path, body, h)


def ebay_token():
    basic = base64.b64encode(f"{EBAY_ID}:{EBAY_SECRET}".encode()).decode()
    body = urllib.parse.urlencode({"grant_type": "client_credentials", "scope": "https://api.ebay.com/oauth/api_scope"}).encode()
    r = http("POST", "https://api.ebay.com/identity/v1/oauth2/token", body,
             {"Authorization": "Basic " + basic, "Content-Type": "application/x-www-form-urlencoded"})
    return r["access_token"]


ROMAN = {"ii": "2", "iii": "3", "iv": "4", "v": "5", "vi": "6", "vii": "7", "viii": "8", "ix": "9", "x": "10"}
STOP = {"the", "of", "and", "a", "an", "de", "del", "la", "el", "los", "las", "y", "edition", "edicion"}
# Listings that are not the sealed game itself
JUNK = re.compile(r"\b(funda|caratula|car[aá]tula|solo caja|caja vac[ií]a|sin juego|empty box|case only|box only|manual|gu[ií]a|guide|poster|p[oó]ster|amiibo|figura|steelbook only|c[oó]digo|code|dlc|key|llavero|camiseta|lote|bundle|pack de)\b", re.I)


def words(s):
    s = unicodedata.normalize("NFD", s or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    s = re.sub(r"([a-z])(\d)", r"\1 \2", s)
    return [ROMAN.get(w, w) for w in re.sub(r"[^a-z0-9]+", " ", s).split() if w and w not in STOP]


def estimate(token, title, platform):
    q = " ".join(x for x in [title, platform] if x)
    params = {"q": q[:100], "limit": "100",
              "filter": "conditionIds:{1000},buyingOptions:{FIXED_PRICE},priceCurrency:EUR,deliveryCountry:ES"}
    r = http("GET", "https://api.ebay.com/buy/browse/v1/item_summary/search?" + urllib.parse.urlencode(params), None,
             {"Authorization": "Bearer " + token, "X-EBAY-C-MARKETPLACE-ID": "EBAY_ES", "Accept-Language": "es-ES"})
    need = set(words(title))
    prices = []
    for it in (r or {}).get("itemSummaries", []):
        t = it.get("title", "")
        # At least three quarters of the title's words (many listings drop "The Legend of"…)
        if JUNK.search(t) or (need and len(need & set(words(t))) / len(need) < 0.75):
            continue
        p = it.get("price") or {}
        if p.get("currency") == "EUR":
            try:
                prices.append(float(p["value"]))
            except (KeyError, ValueError):
                pass
    if len(prices) < 2:
        return None, len(prices)
    # Drop what is far from the rest (lots, collector editions, wrong listings), then the median
    m = statistics.median(prices)
    core = [x for x in prices if m / 2 <= x <= m * 2] or prices
    return round(statistics.median(core), 2), len(core)


def main():
    rows = db("GET", "/rest/v1/games?select=id,kind,title,platform,est_at&sealed=eq.true&limit=10000") or []
    if ONLY_NEW:
        old = datetime.now(timezone.utc) - timedelta(hours=20)
        rows = [g for g in rows if not g.get("est_at") or datetime.fromisoformat(g["est_at"].replace("Z", "+00:00")) < old]
    if not rows:
        print("Nada que actualizar")
        return
    token = ebay_token()
    ok = 0
    for g in rows:
        try:
            # A console's name already says the console
            price, n = estimate(token, g["title"], "" if g.get("kind") == "console" else g.get("platform") or "")
        except urllib.error.HTTPError as e:
            print(f"eBay respondió {e.code} con «{g['title']}»: {e.read()[:200]!r}")
            continue
        db("PATCH", "/rest/v1/games?id=eq." + g["id"],
           {"est_price": price, "est_n": n, "est_at": datetime.now(timezone.utc).isoformat()}, "return=minimal")
        ok += price is not None
        print(f"{g['title']} ({g.get('platform') or '—'}): {price if price is not None else 'sin datos'} € · {n} anuncios")
        time.sleep(0.3)
    print(f"Hecho: {ok} de {len(rows)} con precio estimado")


if __name__ == "__main__":
    main()
