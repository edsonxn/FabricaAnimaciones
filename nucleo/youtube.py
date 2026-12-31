# -*- coding: utf-8 -*-
"""Conexión con YouTube (Data API v3) — portado de RemoGravity/scripts/youtube_manager.js a Python, sin
dependencias extra (solo requests).

Credenciales:
  - Cliente OAuth: canales/youtube_client_secrets.json (o la ruta en FAB_YT_SECRETS).
  - Tokens por canal: canales/tokens/youtube_tokens_<UC...>.json (mismo formato que RemoGravity/googleimagenes:
    access_token, refresh_token, scope, token_type, expiry_date en ms). Si no existe ahí, se busca en las carpetas
    de EXTERNOS; al renovarse, el token se guarda en canales/tokens (el original no se toca).
  - Un canal se nombra por su ID (UC...) o por el nombre de su archivo en canales/ (p. ej. just_homo_sapiens).

Uso (desde C:\\FabricaAnimaciones):
  python fab.py yt conectar [puerto]              abre el navegador para autorizar un canal (el usuario inicia sesión)
  python fab.py yt canales                        canales conectados y su estado
  python fab.py yt videos <canal>                 últimos videos del canal (incluye privados/borradores)
  python fab.py yt metricas <canal> [dias]        radiografía del canal (Analytics) -> canales/metricas/*.json
  python fab.py yt ingresos [dias]                dinero de TODOS los canales monetizados (28 d, por mes, top videos)
                                                  -> canales/metricas/ingresos_<fecha>.json (permiso monetario, 12-dic)
  python fab.py yt comentarios <canal> [dias]     comentarios recientes y sin contestar -> canales/comentarios/<alias>.json
  python fab.py yt comentario <video> <canal> <id>  tarjeta del comentario REAL como pegatina (videos/<v>/pegatinas/com_<id>.png)
  python fab.py yt canal <canal>                  aplica canales/<canal>.json: descripción, palabras clave, idioma,
                                                  país y banner (el nombre y la foto de perfil solo se cambian en Studio)
  python fab.py yt aplicar <video> <canal> <id>   aplica videos/<video>/youtube.json a un video ya subido
  python fab.py yt subir <video> <canal> [private|unlisted|public] [--publicar 2026-10-01T15:00:00Z]
  python fab.py yt miniaturas_idioma [--sin-api] | miniatura_idioma <id> [idioma …]   miniatura de cada idioma traducido (§R70 11-dic) | marcar hecha
  python fab.py yt monetizacion | monetizado <id>   pendientes de monetización en Studio (REGLA DE ORO 17-nov) | marcar uno hecho
  python fab.py yt publicar <canal> <id> [public|unlisted|private] [--programar 2026-10-01T15:00:00Z]
"""
import glob
import http.server
import json
import os
import sys
import re
import threading
import time
import urllib.parse
import webbrowser

import requests

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANALES = os.path.join(RAIZ, "canales")
TOKENS = os.path.join(CANALES, "tokens")
EXTERNOS = ["C:/googleimagenes", os.path.expanduser("~/OneDrive/Documents/RemoGravity")]
SCOPES = ["https://www.googleapis.com/auth/youtube", "https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/yt-analytics.readonly",
          "https://www.googleapis.com/auth/youtube.force-ssl",      # force-ssl: necesario para subir subtítulos
          "https://www.googleapis.com/auth/yt-analytics-monetary.readonly",   # ingresos en MXN (12-dic-2026)
          "https://www.googleapis.com/auth/youtube.channel-memberships.creator"]   # lista de miembros del canal
PERMISO_INGRESOS = "yt-analytics-monetary.readonly"
API = "https://www.googleapis.com/youtube/v3"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3"


# ---------------------------------------------------------------- credenciales
def secretos():
    rutas = [os.environ.get("FAB_YT_SECRETS"), os.path.join(CANALES, "youtube_client_secrets.json")]
    for r in rutas:
        if r and os.path.isfile(r):
            d = json.load(open(r, encoding="utf-8"))
            c = d.get("installed") or d.get("web") or {}
            return c["client_id"], c["client_secret"]
    sys.exit("Falta canales/youtube_client_secrets.json (cliente OAuth de Google Cloud).")


def resolver_canal(canal):
    """UC... o alias (nombre de un canales/<alias>.json con 'canal_id')."""
    if canal.startswith("UC"):
        return canal
    ruta = os.path.join(CANALES, canal + ".json")
    if os.path.isfile(ruta):
        return json.load(open(ruta, encoding="utf-8"))["canal_id"]
    sys.exit(f"Canal desconocido '{canal}': usa su ID (UC...) o crea canales/{canal}.json")


def ruta_token(cid):
    propio = os.path.join(TOKENS, f"youtube_tokens_{cid}.json")
    if os.path.isfile(propio):
        return propio
    for d in EXTERNOS:
        r = os.path.join(d, f"youtube_tokens_{cid}.json")
        if os.path.isfile(r):
            return r
    sys.exit(f"No hay token para {cid}. Conéctalo con: python fab.py yt conectar")


def guardar_token(cid, tok):
    os.makedirs(TOKENS, exist_ok=True)
    json.dump(tok, open(os.path.join(TOKENS, f"youtube_tokens_{cid}.json"), "w", encoding="utf-8"), indent=2)


def access_token(cid):
    tok = json.load(open(ruta_token(cid), encoding="utf-8"))
    if tok.get("expiry_date", 0) / 1000 - time.time() > 90:
        return tok["access_token"]
    if not tok.get("refresh_token"):
        sys.exit(f"El token de {cid} caducó y no tiene refresh_token: vuelve a conectar el canal.")
    cid_oauth, secreto = secretos()
    r = requests.post("https://oauth2.googleapis.com/token", data=dict(
        client_id=cid_oauth, client_secret=secreto, refresh_token=tok["refresh_token"], grant_type="refresh_token"))
    if r.status_code != 200:
        err = r.json().get("error", r.text)
        sys.exit(f"No se pudo renovar el token de {cid} ({err}). Si el token lo creó otra app (otro cliente OAuth), "
                 "reconecta el canal con: python fab.py yt conectar")
    nuevo = r.json()
    tok.update(access_token=nuevo["access_token"], expiry_date=int((time.time() + nuevo["expires_in"]) * 1000),
               token_type=nuevo.get("token_type", "Bearer"))
    if "scope" in nuevo:
        tok["scope"] = nuevo["scope"]
    guardar_token(cid, tok)
    return tok["access_token"]


def api(cid, metodo, ruta, base=API, **kw):
    h = kw.pop("headers", {})
    h["Authorization"] = "Bearer " + access_token(cid)
    espera = kw.pop("timeout", 120)
    for intento in range(4 if metodo == "GET" else 1):          # lecturas: YouTube a veces contesta un 401 pasajero con token válido (LogIA)
        r = requests.request(metodo, base + ruta, headers=h, timeout=espera, **kw)
        if r.status_code != 401:
            break
        time.sleep(0.6 * (intento + 1))
    if r.status_code >= 400:
        try:
            msg = r.json()["error"]["message"]
        except Exception:
            msg = r.text[:400]
        raise RuntimeError(f"YouTube API {metodo} {ruta}: HTTP {r.status_code}: {msg}")
    return r.json() if r.content else {}


# ---------------------------------------------------------------- conectar (OAuth local)
def conectar(puerto=3000):
    cid_oauth, secreto = secretos()
    redirect = f"http://localhost:{puerto}/oauth2callback"
    url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode(dict(
        client_id=cid_oauth, redirect_uri=redirect, response_type="code", scope=" ".join(SCOPES),
        access_type="offline", prompt="consent select_account"))
    listo = threading.Event()

    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            q = urllib.parse.urlparse(self.path)
            if q.path != "/oauth2callback":
                self.send_response(302)
                self.send_header("Location", url)
                self.end_headers()
                return
            code = urllib.parse.parse_qs(q.query).get("code", [None])[0]
            if not code:
                self._html("<h2>Falta el código de autorización.</h2>")
                return
            r = requests.post("https://oauth2.googleapis.com/token", data=dict(
                code=code, client_id=cid_oauth, client_secret=secreto, redirect_uri=redirect,
                grant_type="authorization_code"))
            if r.status_code != 200:
                self._html(f"<h2>Error obteniendo el token: {r.text[:300]}</h2>")
                return
            t = r.json()
            tok = dict(access_token=t["access_token"], refresh_token=t.get("refresh_token"), scope=t.get("scope"),
                       token_type=t.get("token_type", "Bearer"),
                       expiry_date=int((time.time() + t["expires_in"]) * 1000))
            ch = requests.get(API + "/channels", params=dict(part="snippet", mine="true"),
                              headers={"Authorization": "Bearer " + tok["access_token"]}).json()
            item = (ch.get("items") or [{}])[0]
            chid, nombre = item.get("id", "main"), item.get("snippet", {}).get("title", "Canal")
            guardar_token(chid, tok)
            print(f"Conectado: {nombre} ({chid}) -> canales/tokens/youtube_tokens_{chid}.json")
            self._html(f"<h2>&#9989; {nombre} conectado</h2><p>Ya puedes cerrar esta ventana.</p>")
            listo.set()

        def _html(self, cuerpo):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(f"<html><body style='font-family:sans-serif;padding:40px'>{cuerpo}</body></html>".encode())

    srv = http.server.ThreadingHTTPServer(("localhost", puerto), H)   # con hilos: las conexiones vacías de Chrome trababan la vuelta
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    print(f"Abre este enlace, elige la cuenta y el canal, y acepta los permisos:\n  http://localhost:{puerto}/auth")
    webbrowser.open(f"http://localhost:{puerto}/auth")
    listo.wait()
    srv.shutdown()


# ---------------------------------------------------------------- consultas
def ids_con_token():
    """Canales de este proyecto: tokens propios + los que tienen su canales/<alias>.json (no toca otros canales)."""
    ids = {os.path.basename(f)[len("youtube_tokens_"):-5] for f in glob.glob(os.path.join(TOKENS, "youtube_tokens_UC*.json"))}
    for f in glob.glob(os.path.join(CANALES, "*.json")):
        try:
            ids.add(json.load(open(f, encoding="utf-8"))["canal_id"])
        except (KeyError, ValueError, TypeError):
            pass
    return sorted(ids)


def canales():
    for cid in ids_con_token():
        try:
            it = api(cid, "GET", "/channels", params=dict(part="snippet,statistics,brandingSettings", id=cid))["items"][0]
            idioma = it.get("brandingSettings", {}).get("channel", {}).get("defaultLanguage", "-")
            print(f"OK   {cid}  {it['snippet']['title']}  subs={it['statistics'].get('subscriberCount')}  idioma={idioma}")
        except (RuntimeError, SystemExit) as e:
            print(f"--   {cid}  {e}")


def videos(cid, n=25):
    up = api(cid, "GET", "/channels", params=dict(part="contentDetails", id=cid))["items"][0]
    pl = up["contentDetails"]["relatedPlaylists"]["uploads"]
    items = api(cid, "GET", "/playlistItems", params=dict(part="contentDetails", playlistId=pl, maxResults=n)).get("items", [])
    ids = [i["contentDetails"]["videoId"] for i in items]
    if not ids:
        print("(sin videos)")
        return []
    vs = api(cid, "GET", "/videos", params=dict(part="snippet,status,contentDetails", id=",".join(ids))).get("items", [])
    for v in vs:
        st = v["status"]
        print(f"{v['id']}  {st['privacyStatus']:8s} {st.get('uploadStatus', ''):9s} {v['contentDetails'].get('duration', '')}"
              f"  {v['snippet']['title']}")
    return vs


# ---------------------------------------------------------------- escritura
def _branding(cid):
    it = api(cid, "GET", "/channels", params=dict(part="brandingSettings", id=cid))["items"][0]
    return it.get("brandingSettings", {})


def configurar_canal(cid, cfg):
    """channels.update exige el brandingSettings completo: se lee el actual y se combina."""
    b = _branding(cid)
    ch = b.setdefault("channel", {})
    if cfg.get("descripcion") is not None:
        ch["description"] = cfg["descripcion"]
    if cfg.get("palabras_clave"):
        ch["keywords"] = " ".join(f'"{k}"' if " " in k else k for k in cfg["palabras_clave"])
    if cfg.get("idioma"):
        ch["defaultLanguage"] = cfg["idioma"]
    if cfg.get("pais"):
        ch["country"] = cfg["pais"]
    if cfg.get("banner"):
        ruta = cfg["banner"] if os.path.isabs(cfg["banner"]) else os.path.join(RAIZ, cfg["banner"])
        r = api(cid, "POST", "/channelBanners/insert", base=UPLOAD, params=dict(uploadType="media"),
                data=open(ruta, "rb").read(), headers={"Content-Type": "image/jpeg"})
        b.setdefault("image", {})["bannerExternalUrl"] = r["url"]
        print("banner subido")
    api(cid, "PUT", "/channels", params=dict(part="brandingSettings"), json=dict(id=cid, brandingSettings=b))
    print("canal actualizado: descripción, palabras clave, idioma" + (", país" if cfg.get("pais") else ""))


def revisar_titulo(t):
    """REGLA DE TÍTULOS (el usuario, 18-nov-2026; docs/publicacion.md § «TÍTULOS»). Devuelve (errores, avisos)."""
    limpio = re.sub(r"#\w+", "", t).strip()
    short = "#shorts" in t.lower()
    tope, ideal = (40, 40) if short else (60, 55)
    err, avi = [], []
    if re.search(r"[()\[\]{}]", limpio):
        err.append("lleva paréntesis o corchetes: se ve raro y alarga; el dato extra va en la miniatura o en la descripción")
    if len(limpio) > tope:
        err.append(f"mide {len(limpio)} caracteres (tope {tope}; en el celular se corta hacia los 50-55)")
    elif len(limpio) > ideal:
        avi.append(f"mide {len(limpio)} caracteres: ideal ≤ {ideal}")
    if "|" in limpio or " – " in limpio or " - " in limpio:
        avi.append("lleva '|' o guion separador: suena a SEO viejo; mejor una sola frase")
    if re.search(r"[\U0001F300-\U0001FAFF☀-➿]", limpio):
        avi.append("lleva emoji: en nuestros canales los títulos con emoji son de los que menos rinden")
    mayus = [w for w in re.findall(r"[A-ZÁÉÍÓÚÑ]{3,}", limpio)]
    if len(mayus) > 2:
        avi.append(f"{len(mayus)} palabras en MAYÚSCULAS: como mucho 1-2")
    return err, avi


def _meta(carpeta):
    m = json.load(open(os.path.join(carpeta, "youtube.json"), encoding="utf-8"))
    err, avi = revisar_titulo(m.get("titulo", ""))
    for a in avi:
        print("  (título) aviso:", a)
    if err and os.environ.get("FAB_TITULO_OK") != "1":
        print(f"✗ TÍTULO RECHAZADO «{m.get('titulo')}»:\n   - " + "\n   - ".join(err) +
              "\n   Reescríbelo en youtube.json (docs/publicacion.md § «TÍTULOS»). Solo con el OK del usuario: FAB_TITULO_OK=1")
        sys.exit(2)
    return m


def _alias(cid):
    return next((os.path.basename(p)[:-5] for p in glob.glob(os.path.join(CANALES, "*.json"))
                 if isinstance(_leer(p), dict) and _leer(p).get("canal_id") == cid), cid)


def _leer(p):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _cfg_canal(cid):
    return next((c for c in (json.load(open(p, encoding="utf-8")) for p in glob.glob(os.path.join(CANALES, "*.json")))
                 if isinstance(c, dict) and c.get("canal_id") == cid), {})


MONET_PEND = os.path.join(CANALES, "monetizacion_pendiente.json")


def _monet_lista():
    try:
        return json.load(open(MONET_PEND, encoding="utf-8"))
    except (OSError, ValueError):
        return []


def _monet_pendiente(vid, canal, carpeta):
    """REGLA DE ORO (el usuario, 17-nov-2026): todo video subido a un canal con «monetizado»: true queda con la monetización
    ACTIVADA y la casilla de anuncios MID-ROLL marcada, en la misma sesión (Studio, navegador; la API no lo expone). La subida
    lo apunta aquí y `canales --actualizar` lo recuerda hasta que se marque con `yt monetizado <id>`."""
    lista = [x for x in _monet_lista() if x.get("id") != vid]
    lista.append({"id": vid, "canal": canal, "video": os.path.basename(os.path.normpath(carpeta)),
                  "subido": time.strftime("%Y-%m-%d %H:%M")})
    json.dump(lista, open(MONET_PEND, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def monetizacion(marcar=None):
    """Sin argumento: lista los videos con la monetización pendiente. Con <id>: lo da por hecho (anuncios activados + mid-roll)."""
    lista = _monet_lista()
    if marcar:
        quedan = [x for x in lista if x.get("id") != marcar]
        json.dump(quedan, open(MONET_PEND, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"monetización de {marcar} marcada como HECHA (anuncios activados + mid-roll). Quedan {len(quedan)} pendientes.")
        return
    if not lista:
        print("Monetización: sin pendientes.")
        return
    print(f"⚠ MONETIZACIÓN PENDIENTE EN STUDIO ({len(lista)}): REGLA DE ORO, activar anuncios + casilla MID-ROLL + cuestionario")
    for x in lista:
        print(f"  - {x['canal']}: {x['video']} → https://studio.youtube.com/video/{x['id']}/monetization  (subido {x['subido']})")
    print("  al terminar cada uno: python fab.py yt monetizado <id>")


MINI_IDIOMA = os.path.join(CANALES, "miniaturas_idioma.json")


def _mini_reg():
    try:
        return json.load(open(MINI_IDIOMA, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _mini_guardar(reg):
    json.dump(reg, open(MINI_IDIOMA, "w", encoding="utf-8"), ensure_ascii=False, indent=2)


def _base(lang):
    return (lang or "").split("-")[0].lower()


RETRO_DESDE = "2026-12-11"   # §R70-miniaturas: lo publicado antes queda como retro opcional, no como pendiente


def idiomas_canal(alias):
    """Idiomas a los que YouTube traduce/dobla los videos de este canal (códigos EXACTOS de `localizations` vistos en sus
    videos recientes; los guarda `yt miniaturas_idioma`). Sin datos: inglés (§R70)."""
    return _mini_reg().get("_canales", {}).get(alias) or ["en"]


def _mini_pendiente(vid, canal, carpeta, idiomas_m):
    """§R70 (el usuario, 11-dic-2026): cada idioma al que se traduce el video lleva SU miniatura. La API no la acepta, así que
    `yt subir/aplicar` la apuntan aquí y `fab.py canales` / `yt miniaturas_idioma` la recuerdan hasta marcarla hecha."""
    reg = _mini_reg()
    e = reg.setdefault(vid, {"video": "", "canal": canal, "hechas": {}, "archivos": {}})
    e["video"] = os.path.basename(os.path.normpath(carpeta)) if carpeta else e.get("video", "")
    e["canal"] = canal
    for k, v in (idiomas_m or {}).items():
        if v.get("miniatura"):
            e["archivos"][k] = v["miniatura"]
        if k not in e["hechas"] and k not in e.setdefault("pendientes", []):
            e["pendientes"].append(k)
    _mini_guardar(reg)


def miniaturas_idioma(marcar=None, langs=None, revisar=True, dias=14):
    """Sin argumento: revisa con la API los videos PROGRAMADOS y los publicados en los últimos `dias` de todos los canales.
    Cada idioma de `localizations` (los de youtube.json y los que YouTube pone solo al publicar: doblaje automático a
    en-US, pt-BR, ar…; en Studio son filas aparte con la columna Miniatura vacía) sin miniatura marcada = PENDIENTE.
    Con <id> [idioma …]: los da por hechos (comprobados en Studio tras recargar)."""
    reg = _mini_reg()
    if marcar:
        e = reg.setdefault(marcar, {"video": "", "canal": "", "hechas": {}, "archivos": {}})
        hoy = time.strftime("%Y-%m-%d")
        for lg in (langs or list(e.get("pendientes", []))):
            e["hechas"][lg] = hoy
            e["pendientes"] = [x for x in e.get("pendientes", []) if x != lg]
        _mini_guardar(reg)
        print(f"miniatura por idioma de {marcar}: hechas {sorted(e['hechas'])}; pendientes {e.get('pendientes', [])}")
        return
    retro = []
    if revisar:
        limite = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - dias * 86400))
        canales_l = {}
        for cid in ids_con_token():
            al = _alias(cid)
            try:
                up = api(cid, "GET", "/channels", params=dict(part="contentDetails", id=cid))["items"][0]
                pl = up["contentDetails"]["relatedPlaylists"]["uploads"]
                ids = [i["contentDetails"]["videoId"] for i in api(cid, "GET", "/playlistItems", params=dict(
                    part="contentDetails", playlistId=pl, maxResults=15)).get("items", [])]
                vs = api(cid, "GET", "/videos", params=dict(part="snippet,status,contentDetails,localizations",
                                                            id=",".join(ids))).get("items", []) if ids else []
            except (RuntimeError, SystemExit, KeyError, IndexError):
                continue
            for v in vs:
                st, sn = v["status"], v["snippet"]
                vivo = bool(st.get("publishAt")) or (st["privacyStatus"] == "public" and sn.get("publishedAt", "") >= limite)
                if not vivo or "#shorts" in sn["title"].lower() or not re.search(r"\d+M|\d+H", v["contentDetails"].get("duration", "")):
                    continue     # solo largos: Studio no deja miniatura por idioma en Shorts
                orig = _base(sn.get("defaultLanguage") or "es")
                langs_v = sorted(k for k in (v.get("localizations") or {}) if _base(k) != orig)
                if st["privacyStatus"] == "public":
                    c = canales_l.setdefault(al, {"_n": 0})
                    c["_n"] += 1
                    for k in langs_v:
                        c[k] = c.get(k, 0) + 1
                fecha = st.get("publishAt") or sn.get("publishedAt") or ""
                if fecha < RETRO_DESDE:
                    retro.append((al, v["id"], len(langs_v)))
                    continue
                e = reg.setdefault(v["id"], {"video": "", "canal": al, "hechas": {}, "archivos": {}})
                e["canal"], e["titulo"], e["fecha"] = al, sn["title"], fecha
                e["pendientes"] = sorted((set(e.get("pendientes", [])) | set(langs_v)) - set(e["hechas"]))
                if langs_v:
                    e.pop("sin_traduccion", None)
                else:
                    e["sin_traduccion"] = True     # ni título traducido: falta `idiomas` en youtube.json (§R70)
        # idioma del canal = el que sale en ≥ la mitad de sus largos públicos recientes (id/ru a veces «no se pudo procesar»)
        reg["_canales"] = {**reg.get("_canales", {}), **{
            al: sorted(k for k, n in c.items() if k != "_n" and n * 2 >= c["_n"]) for al, c in canales_l.items()
            if any(k != "_n" for k in c)}}
        _mini_guardar(reg)
    pend = {k: e for k, e in reg.items() if not k.startswith("_") and (e.get("pendientes") or e.get("sin_traduccion"))}
    if retro:
        print(f"(retro opcional: {len(retro)} largos publicados antes del {RETRO_DESDE} sin miniatura por idioma; no cuentan)")
    if not pend:
        print("Miniaturas por idioma: sin pendientes.")
        return
    print(f"⚠ MINIATURA POR IDIOMA PENDIENTE EN STUDIO ({len(pend)}) — §R70: cada idioma al que se traduce lleva su miniatura")
    for vid, e in sorted(pend.items(), key=lambda x: x[1].get("fecha") or ""):
        que = ("SIN TRADUCCIÓN (falta \"idiomas\" en youtube.json → yt aplicar)" if not e.get("pendientes")
               else ", ".join(f"{lg} ({e.get('archivos', {}).get(lg) or e.get('archivos', {}).get(_base(lg)) or 'sin archivo: Flow con el texto traducido o, si no tiene texto, la misma'})"
                              for lg in e["pendientes"]))
        print(f"  - {e.get('canal')}: {e.get('video') or e.get('titulo', '')[:50]} [{(e.get('fecha') or '')[:16]}] → {que}"
              f"\n      https://studio.youtube.com/video/{vid}/translations")
    print("  al terminar (comprobado tras recargar: en la tabla sale vi_lc/<id>/mqdefault_<idioma>.jpg): "
          "python fab.py yt miniatura_idioma <id> [idioma …]")


def _con_campana(m, cid):
    """Campaña de suscripción (el usuario, 30-oct-2026): «campana_subs» en canales/<alias>.json mete tras el primer párrafo de
    la descripción una línea con el enlace que abre el aviso de suscribirse. Ver docs/estilo_secuencia_yt.md § CAMPAÑA."""
    cfg = _cfg_canal(cid)
    lineas = []
    c = cfg.get("campana_subs")
    if c and "sub_confirmation" not in m["descripcion"]:
        lineas.append(f"{c['linea']}: https://www.youtube.com/channel/{cid}?sub_confirmation=1")
    # Canal hermano (el usuario, 17-nov-2026: Tamriel recomienda Radio Yermo, el canal de Fallout): «promo_canal» = {linea, url}
    p = cfg.get("promo_canal")
    if p and p["url"] not in m["descripcion"]:
        lineas.append(f"{p['linea']}: {p['url']}")
    if lineas:
        intro, _, resto = m["descripcion"].partition("\n\n")
        m = dict(m, descripcion=f"{intro}\n\n" + "\n".join(lineas) + (f"\n\n{resto}" if resto else ""))
    # 9-dic-2026 (tes_tesoros_escondidos): YouTube cuenta BYTES (UTF-8, tope 5000), no caracteres; 4857 caracteres + estas
    # dos líneas = 5212 bytes y la API solo dijo «invalidDescription». Avisar antes de subir, con cuánto sobra.
    nb = len(m["descripcion"].encode("utf-8"))
    if nb > 5000:
        raise SystemExit(f"la descripción final (con campaña y canal hermano) pesa {nb} bytes UTF-8 y YouTube acepta 5000: "
                         f"recorta ~{nb - 4950} bytes de youtube.json")
    return m


def _snippet(m, previo=None):
    s = dict(previo or {})
    s.update(title=m["titulo"], description=m["descripcion"], tags=m.get("etiquetas", []),
             categoryId=str(m.get("categoria", 27)), defaultLanguage=m.get("idioma", "es"),
             defaultAudioLanguage=m.get("idioma_audio", m.get("idioma", "es")))
    for k in ("thumbnails", "localized", "channelTitle", "publishedAt", "channelId", "liveBroadcastContent"):
        s.pop(k, None)
    return s


def promocion_pagada(cid, vid, m):
    """Marca «incluye promoción pagada» (obligatorio en YouTube) si el video tiene patrocinio (31-oct-2026)."""
    # «no está patrocinado ni avalado» (aviso de marca, lego_carpintero 4-nov) NO cuenta como patrocinio
    desc = re.sub(r"NO\s+(ESTÁ\s+|ES\s+)?PATROCINADO", "", m.get("descripcion", "").upper())
    if m.get("promocion_pagada", "PATROCINADO" in desc):
        api(cid, "PUT", "/videos", params=dict(part="paidProductPlacementDetails"),
            json=dict(id=vid, paidProductPlacementDetails=dict(hasPaidProductPlacement=True)))
        print("promoción pagada: marcada")


def idiomas(cid, vid, carpeta, m):
    """§R70 (el usuario, 10-dic-2026, TODOS los canales): título y descripción en otros idiomas, empezando por inglés.
    youtube.json: "idiomas": {"en": {"titulo": "...", "descripcion": "...", "miniatura": "salida/miniatura_en.jpg"}}.
    Título/descripción van por la API (localizations, no piden pista de audio); la miniatura por idioma la API no la
    acepta: se sube en Studio > Contenido > video > Idiomas > <idioma> > Miniatura > Añadir (solo videos largos)."""
    loc = {k: dict(title=v["titulo"], description=v.get("descripcion", "")) for k, v in (m.get("idiomas") or {}).items()
           if v.get("titulo")}   # un idioma solo con "miniatura" (título lo traduce YouTube) no va a la API
    if not m.get("idiomas"):
        print("idiomas: youtube.json sin \"idiomas\" (§R70: al menos inglés)")
        return
    for k, v in loc.items():
        if len(v["title"]) > 100 or len(v["description"].encode("utf-8")) > 5000:
            raise SystemExit(f"idiomas[{k}]: título > 100 caracteres o descripción > 5000 bytes")
    if loc:
        api(cid, "PUT", "/videos", params=dict(part="localizations"), json=dict(id=vid, localizations=loc))
    print("idiomas aplicados (título y descripción):", ", ".join(sorted(loc)))
    _mini_pendiente(vid, _alias(cid), carpeta, m["idiomas"])
    falta = [k for k, v in m["idiomas"].items() if not v.get("miniatura") or not os.path.isfile(os.path.join(carpeta, v["miniatura"]))]
    if falta:
        print("  ⛔ idiomas SIN archivo de miniatura (§R70, 11-dic):", ", ".join(falta))
    print("  ⚠ miniatura por idioma = Studio > Idiomas > pulsar el NOMBRE del idioma > Miniatura > Añadir (pendiente en "
          "canales/miniaturas_idioma.json hasta `yt miniatura_idioma " + vid + "`)")


def miniatura_y_subtitulos(cid, vid, carpeta, m):
    promocion_pagada(cid, vid, m)
    idiomas(cid, vid, carpeta, m)
    if m.get("miniatura") and not os.path.isfile(os.path.join(carpeta, m["miniatura"])):
        print("miniatura NO aplicada: todavía no existe", m["miniatura"], "(se pone luego con 'yt aplicar')")
    elif m.get("miniatura"):
        ruta = os.path.join(carpeta, m["miniatura"])
        tipo = "image/png" if ruta.endswith(".png") else "image/jpeg"
        api(cid, "POST", "/thumbnails/set", base=UPLOAD, params=dict(videoId=vid, uploadType="media"),
            data=open(ruta, "rb").read(), headers={"Content-Type": tipo})
        print("miniatura aplicada:", os.path.basename(ruta))
    if m.get("subtitulos"):
        try:
            existentes = api(cid, "GET", "/captions", params=dict(part="snippet", videoId=vid)).get("items", [])
        except RuntimeError as e:
            if "scope" not in str(e):
                raise
            print("subtítulos NO cargados: el token no tiene el permiso youtube.force-ssl. Reconecta el canal con "
                  "'python fab.py yt conectar' o sube el .srt a mano en Studio > Subtítulos.")
            return
        if any(c["snippet"]["language"].startswith(m.get("idioma", "es")) and c["snippet"].get("trackKind") != "asr"
               for c in existentes):
            print("subtítulos ya cargados (se dejan como están)")
            return
        meta = json.dumps(dict(snippet=dict(videoId=vid, language=m.get("idioma", "es"), name="Español")))
        rs = os.path.join(carpeta, m["subtitulos"])          # 31-dic-2026: el nombre no coincidía y tronaba con el video ya subido
        if not os.path.exists(rs):
            otros = glob.glob(os.path.join(carpeta, "salida", "*.srt"))
            if len(otros) != 1:
                print(f"  ⚠ subtítulos NO cargados: no existe {m['subtitulos']}")
                return
            rs = otros[0]
        srt = open(rs, "rb").read()
        limite = "fab_limite_7c1"
        cuerpo = (f"--{limite}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n"
                  f"--{limite}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + srt + f"\r\n--{limite}--".encode()
        api(cid, "POST", "/captions", base=UPLOAD, params=dict(part="snippet", uploadType="multipart"),
            data=cuerpo, headers={"Content-Type": f"multipart/related; boundary={limite}"})
        print("subtítulos .srt cargados")


def aplicar(carpeta, cid, vid):
    """Actualiza título, descripción, etiquetas, categoría e idioma de un video existente (no cambia su visibilidad)."""
    m = _con_campana(_meta(carpeta), cid)
    v = api(cid, "GET", "/videos", params=dict(part="snippet,status", id=vid))["items"][0]
    st = {k: v["status"][k] for k in ("privacyStatus", "embeddable", "license", "publicStatsViewable", "publishAt", "containsSyntheticMedia")
          if k in v["status"]}
    st["selfDeclaredMadeForKids"] = bool(m.get("para_ninos", False))
    api(cid, "PUT", "/videos", params=dict(part="snippet,status"),
        json=dict(id=vid, snippet=_snippet(m, v["snippet"]), status=st))
    print(f"metadatos aplicados a {vid} (visibilidad: {st['privacyStatus']})")
    miniatura_y_subtitulos(cid, vid, carpeta, m)
    refrescar_panel(cid)


def _reporte(cid, desde, hasta, **p):
    """YouTube Analytics v2 (scope yt-analytics.readonly). Devuelve lista de dicts; [] si no hay datos."""
    p.update(ids="channel==MINE", startDate=desde, endDate=hasta)
    for intento in range(4):                                     # mismo 401 pasajero que en api()
        r = requests.get("https://youtubeanalytics.googleapis.com/v2/reports", params=p,
                         headers={"Authorization": "Bearer " + access_token(cid)}, timeout=60)
        if r.status_code != 401:
            break
        time.sleep(0.6 * (intento + 1))
    d = r.json()
    if "error" in d:
        return [{"error": d["error"].get("message", "")}]
    cols = [h["name"] for h in d.get("columnHeaders", [])]
    return [dict(zip(cols, fila)) for fila in d.get("rows", [])]


def metricas(cid, alias=None, dias=28):
    """Radiografía del canal para decidir qué cambiar: totales, por video (con retención), tráfico, dispositivos,
    países y edades. Guarda una copia en canales/metricas/ para comparar con el tiempo.
    Los datos de Analytics llegan con 2-3 días de retraso."""
    import datetime as dt
    hoy = dt.date.today()
    hasta = hoy.isoformat()
    desde = (hoy - dt.timedelta(days=dias)).isoformat()
    ch = api(cid, "GET", "/channels", params=dict(part="snippet,statistics,contentDetails", id=cid))["items"][0]
    out = dict(fecha=hasta, canal=ch["snippet"]["title"], estadisticas=ch["statistics"], ventana_dias=dias)
    met = "views,estimatedMinutesWatched,averageViewDuration,averageViewPercentage,subscribersGained,subscribersLost,likes,comments,shares"
    out["totales_ventana"] = _reporte(cid, desde, hasta, metrics=met)
    out["totales_historicos"] = _reporte(cid, "2015-01-01", hasta, metrics=met)
    out["trafico"] = _reporte(cid, desde, hasta, metrics="views,estimatedMinutesWatched",
                              dimensions="insightTrafficSourceType", sort="-views")
    out["busquedas"] = _reporte(cid, desde, hasta, metrics="views", dimensions="insightTrafficSourceDetail",
                                filters="insightTrafficSourceType==YT_SEARCH", sort="-views", maxResults=15)
    out["dispositivos"] = _reporte(cid, desde, hasta, metrics="views", dimensions="deviceType", sort="-views")
    out["paises"] = _reporte(cid, desde, hasta, metrics="views,averageViewPercentage", dimensions="country",
                             sort="-views", maxResults=10)
    out["edad_genero"] = _reporte(cid, desde, hasta, metrics="viewerPercentage", dimensions="ageGroup,gender")
    out["suscritos"] = _reporte(cid, desde, hasta, metrics="views,averageViewPercentage", dimensions="subscribedStatus")
    if tiene_permiso_ingresos(cid):
        out["ingresos"] = ingresos_canal(cid, dias)
    # por video: datos públicos (Data API) + analytics y curva de retención de cada uno
    pl = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    items = api(cid, "GET", "/playlistItems", params=dict(part="contentDetails", playlistId=pl, maxResults=15)).get("items", [])
    ids = [i["contentDetails"]["videoId"] for i in items]
    vids = api(cid, "GET", "/videos", params=dict(part="snippet,status,statistics,contentDetails", id=",".join(ids))).get("items", []) if ids else []
    out["videos"] = []
    for v in vids:
        fila = dict(id=v["id"], titulo=v["snippet"]["title"], estado=v["status"]["privacyStatus"],
                    publicado=v["snippet"].get("publishedAt"), programado=v["status"].get("publishAt"),
                    duracion=v["contentDetails"]["duration"], stats=v.get("statistics", {}))
        if v["status"]["privacyStatus"] == "public":
            a = _reporte(cid, v["snippet"]["publishedAt"][:10], hasta, metrics=met, filters=f"video=={v['id']}")
            fila["analytics"] = a[0] if a else {}
            ret = _reporte(cid, v["snippet"]["publishedAt"][:10], hasta, metrics="audienceWatchRatio",
                           dimensions="elapsedVideoTimeRatio", filters=f"video=={v['id']}")
            fila["retencion"] = {f"{r['elapsedVideoTimeRatio']:.2f}": round(r["audienceWatchRatio"], 3)
                                 for r in ret if "elapsedVideoTimeRatio" in r and int(round(r["elapsedVideoTimeRatio"] * 100)) % 10 == 0}
        out["videos"].append(fila)
    os.makedirs(os.path.join(CANALES, "metricas"), exist_ok=True)
    ruta = os.path.join(CANALES, "metricas", f"{alias or cid}_{hasta}.json")
    json.dump(out, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # resumen legible
    s = out["estadisticas"]
    print(f"== {out['canal']}  suscriptores={s.get('subscriberCount')}  vistas={s.get('viewCount')}  videos={s.get('videoCount')}")
    for nombre in ("totales_ventana", "totales_historicos"):
        print(f"-- {nombre}: {out[nombre][0] if out[nombre] else 'sin datos'}")
    for nombre in ("trafico", "busquedas", "dispositivos", "paises", "edad_genero", "suscritos"):
        filas = out[nombre]
        print(f"-- {nombre}: " + ("sin datos (canal pequeño o sin vistas en la ventana)" if not filas else
                                  "; ".join(" ".join(str(x) for x in f.values()) for f in filas[:10])))
    if out.get("ingresos"):
        _imprimir_ingresos(out["canal"], out["ingresos"])
    for v in out["videos"]:
        a = v.get("analytics", {})
        print(f"-- {v['estado']:8s} {v['titulo'][:55]:55s} vistas={v['stats'].get('viewCount', '-')} "
              f"likes={v['stats'].get('likeCount', '-')} %visto={a.get('averageViewPercentage', '-')} "
              f"dur_media={a.get('averageViewDuration', '-')}s" + (f" programado={v['programado']}" if v.get("programado") else ""))
        if v.get("retencion"):
            print("     retención (fracción del video: audiencia relativa):", v["retencion"])
    print("guardado:", os.path.relpath(ruta, RAIZ))
    return out


def tiene_permiso_ingresos(cid):
    """¿El token del canal trae el permiso monetario? (solo dice sí/no; no muestra el token)."""
    try:
        return PERMISO_INGRESOS in (json.load(open(ruta_token(cid), encoding="utf-8")).get("scope") or "")
    except (OSError, ValueError, SystemExit):
        return False


def ingresos_canal(cid, dias=28):
    """Ingresos estimados en MXN (Analytics monetario): totales de la ventana, por mes (12 meses) y top videos.
    Los datos llegan con 2-3 días de retraso, igual que en Studio."""
    import datetime as dt
    hoy = dt.date.today()
    desde = (hoy - dt.timedelta(days=dias)).isoformat()
    met = "estimatedRevenue,estimatedAdRevenue,grossRevenue,cpm,playbackBasedCpm,monetizedPlaybacks,adImpressions,views"
    out = dict(moneda="MXN", ventana_dias=dias)
    out["ventana"] = _reporte(cid, desde, hoy.isoformat(), metrics=met, currency="MXN")
    fin = (hoy.replace(day=1) - dt.timedelta(days=1)).replace(day=1)   # «month» pide día 1 en inicio Y fin (= hasta el mes pasado)
    ini = (fin - dt.timedelta(days=335)).replace(day=1)
    out["por_mes"] = _reporte(cid, ini.isoformat(), fin.isoformat(), metrics="estimatedRevenue,views",
                              dimensions="month", sort="month", currency="MXN")
    out["mes_en_curso"] = _reporte(cid, hoy.replace(day=1).isoformat(), hoy.isoformat(),
                                   metrics="estimatedRevenue,views", currency="MXN")
    out["top_videos"] = _reporte(cid, desde, hoy.isoformat(), metrics="estimatedRevenue,views",
                                 dimensions="video", sort="-estimatedRevenue", maxResults=10, currency="MXN")
    v = (out["ventana"] or [{}])[0]
    if v.get("estimatedRevenue") is not None and v.get("views"):
        out["mxn_por_mil_vistas"] = round(v["estimatedRevenue"] / v["views"] * 1000, 2)
    return out


def _imprimir_ingresos(nombre, ing):
    v = (ing.get("ventana") or [{}])[0]
    if "error" in v:
        print(f"-- ingresos {nombre}: {v['error']}")
        return
    print(f"-- ingresos {ing['ventana_dias']} d: {v.get('estimatedRevenue', 0):,.2f} MXN  "
          f"(anuncios {v.get('estimatedAdRevenue', 0):,.2f} · {ing.get('mxn_por_mil_vistas', '-')} MXN por mil vistas · "
          f"RPM reproducciones monetizadas {v.get('playbackBasedCpm', '-')})")
    meses = [m for m in ing.get("por_mes", []) if "error" not in m and m.get("estimatedRevenue")]
    if meses:
        cur = (ing.get("mes_en_curso") or [{}])[0].get("estimatedRevenue")
        print("   por mes: " + " · ".join(f"{m['month']} {m['estimatedRevenue']:,.0f}" for m in meses)
              + (f" · en curso {cur:,.0f}" if cur else ""))


def ingresos(dias=28):
    """Dinero de todos los canales con token y permiso monetario: tabla, total y ritmo mensual.
    Guarda canales/metricas/ingresos_<fecha>.json para comparar con el tiempo."""
    import datetime as dt
    filas, sin_permiso = [], []
    for ruta in sorted(glob.glob(os.path.join(CANALES, "*.json"))):
        try:
            c = json.load(open(ruta, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not isinstance(c, dict) or not str(c.get("canal_id", "")).startswith("UC"):
            continue
        cid, alias = c["canal_id"], os.path.basename(ruta)[:-5]
        if not tiene_permiso_ingresos(cid):
            if c.get("monetizado"):
                sin_permiso.append(alias)
            continue
        ing = ingresos_canal(cid, dias)
        v = (ing.get("ventana") or [{}])[0]
        if "error" in v:
            print(f"{alias}: {v['error']}")
            continue
        filas.append(dict(alias=alias, nombre=c.get("nombre", alias), **ing))
    total = sum((f["ventana"] or [{}])[0].get("estimatedRevenue", 0) or 0 for f in filas)
    print(f"== Ingresos estimados, últimos {dias} días (MXN, brutos, sin patrocinios)")
    for f in sorted(filas, key=lambda f: -((f["ventana"] or [{}])[0].get("estimatedRevenue", 0) or 0)):
        v = (f["ventana"] or [{}])[0]
        if not v.get("estimatedRevenue"):
            continue
        print(f"  {f['nombre'][:24]:24s} {v['estimatedRevenue']:>10,.2f}   vistas {v.get('views', 0):>9,}   "
              f"{f.get('mxn_por_mil_vistas', '-'):>6} MXN/mil")
        meses = [m for m in f.get("por_mes", []) if "error" not in m and m.get("estimatedRevenue")][-3:]
        cur = (f.get("mes_en_curso") or [{}])[0].get("estimatedRevenue")
        if meses or cur:
            print("      " + " · ".join([f"{m['month']} {m['estimatedRevenue']:,.0f}" for m in meses]
                                         + ([f"mes en curso {cur:,.0f}"] if cur else [])))
    print(f"  {'TOTAL':24s} {total:>10,.2f}   ≈ {total / dias * 30:,.0f} MXN al mes a este ritmo "
          "(Analytics llega con 2-3 días de retraso frente a Studio)")
    if sin_permiso:
        print("Sin permiso de ingresos (reconectar con 'python fab.py yt conectar'):", ", ".join(sin_permiso))
    os.makedirs(os.path.join(CANALES, "metricas"), exist_ok=True)
    ruta = os.path.join(CANALES, "metricas", f"ingresos_{dt.date.today().isoformat()}.json")
    json.dump(dict(fecha=dt.date.today().isoformat(), dias=dias, total_mxn=round(total, 2), canales=filas),
              open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("guardado:", os.path.relpath(ruta, RAIZ))
    return filas


def _separacion_h(cid):
    """Horas mínimas entre dos publicaciones del canal: `horario.separacion_min_horas` de canales/<alias>.json (48 si no dice)."""
    for ruta in glob.glob(os.path.join(CANALES, "*.json")):
        try:
            c = json.load(open(ruta, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(c, dict) and c.get("canal_id") == cid:
            return float((c.get("horario") or {}).get("separacion_min_horas", 48))
    return 48.0


SEP_SHORT_LARGO_H = 12   # Short frente a largo: los Shorts no cuentan para el hueco (el usuario, 12-oct-2026)


def _es_short(v):
    """Un video de la API es Short si su título lleva #Shorts o dura ≤ 3 min."""
    import re
    if "#shorts" in v["snippet"]["title"].lower():
        return True
    m = re.fullmatch(r"PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", (v.get("contentDetails") or {}).get("duration", ""))
    return bool(m) and int(m[1] or 0) * 3600 + int(m[2] or 0) * 60 + int(m[3] or 0) <= 180


def comprobar_separacion(cid, cuando=None, vid=None, forzar=False, short=False):
    """REGLA (7-oct-2026, tras publicar 3 videos de Wild Next Door el mismo día): un canal nunca recibe dos videos
    públicos o programados con menos de su separación mínima. Se detiene si `cuando` (ISO UTC; ahora si falta)
    choca con otro video; `forzar` solo cuando el usuario lo pidió expresamente para ese video.
    Short frente a largo (21-oct-2026): basta SEP_SHORT_LARGO_H, así un Short cabe entre dos largos del ciclo."""
    import datetime as dt

    def _f(s):
        return dt.datetime.fromisoformat(s[:19] + "+00:00")
    t = _f(cuando) if cuando else dt.datetime.now(dt.timezone.utc)
    sep_canal = _separacion_h(cid)
    up = api(cid, "GET", "/channels", params=dict(part="contentDetails", id=cid))["items"][0]
    pl = up["contentDetails"]["relatedPlaylists"]["uploads"]
    items = api(cid, "GET", "/playlistItems", params=dict(part="contentDetails", playlistId=pl, maxResults=50)).get("items", [])
    ids = [i["contentDetails"]["videoId"] for i in items if i["contentDetails"]["videoId"] != vid]
    choques = []
    if ids:
        for v in api(cid, "GET", "/videos", params=dict(part="snippet,status,contentDetails", id=",".join(ids))).get("items", []):
            st = v["status"]
            otro = st.get("publishAt") or (v["snippet"].get("publishedAt") if st["privacyStatus"] == "public" else None)
            sep = sep_canal if _es_short(v) == short else SEP_SHORT_LARGO_H
            if otro and abs((t - _f(otro)).total_seconds()) < sep * 3600:
                choques.append(f"  {v['id']}  {'programado' if st.get('publishAt') else 'público'} {otro}  {v['snippet']['title']}")
    if not choques:
        return
    msg = (f"El canal ya tiene video(s) demasiado cerca de {t.strftime('%Y-%m-%d %H:%M')} UTC (separación {sep_canal:g} h; "
           f"Short frente a largo {SEP_SHORT_LARGO_H} h):\n" + "\n".join(choques))
    if forzar:
        print("AVISO (--forzar): " + msg)
        return
    sys.exit("DETENIDO, no se publicó ni programó nada. " + msg + "\nPrograma en el siguiente hueco libre (--programar / "
             "--publicar <ISO UTC>) o, solo si el usuario lo pidió expresamente para este video, repite con --forzar.")


def refrescar_panel(cid):
    """Relee de YouTube el canal recién tocado para que el panel («En obra y próximas publicaciones», ruleta, tele) lo
    muestre al instante (el usuario, 22-nov-2026: «actualiza esto cada que publiquemos algo»). Nunca rompe la subida."""
    try:
        import estadisticas
        alias = next((os.path.basename(r)[:-5] for r in glob.glob(os.path.join(CANALES, "*.json"))
                      if isinstance(j := json.load(open(r, encoding="utf-8")), dict) and j.get("canal_id") == cid), None)
        if alias:
            estadisticas.actualizar_seguro(alias)
            print(f"panel actualizado: {alias}")
    except Exception as e:
        print(f"AVISO: el panel no se pudo refrescar ({str(e)[:120]}); corre: python fab.py canales --actualizar")


def cambiar_visibilidad(cid, vid, privacidad="public", publicar=None, forzar=False):
    """Hace público (o no listado / privado) un video ya subido, o lo programa con publicar=ISO (UTC)."""
    v = api(cid, "GET", "/videos", params=dict(part="snippet,status,contentDetails", id=vid))["items"][0]
    if publicar or privacidad == "public":
        comprobar_separacion(cid, publicar, vid, forzar, short=_es_short(v))
    st = {k: v["status"][k] for k in ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids", "containsSyntheticMedia")
          if k in v["status"]}
    st.setdefault("selfDeclaredMadeForKids", v["status"].get("madeForKids", False))
    st["privacyStatus"] = "private" if publicar else privacidad
    if publicar:
        st["publishAt"] = publicar
    r = api(cid, "PUT", "/videos", params=dict(part="status"), json=dict(id=vid, status=st))
    print(f"{vid}: {r['status']['privacyStatus']}" + (f", se publica {publicar}" if publicar else "")
          + f"  https://youtu.be/{vid}")
    refrescar_panel(cid)


def subir(carpeta, cid, privacidad="private", publicar=None, forzar=False):
    m = _con_campana(_meta(carpeta), cid)
    if "#shorts" not in m["titulo"].lower() and os.path.exists(os.path.join(carpeta, "guion.py")):
        import candados_entrega   # 9-dic-2026 (RGC §R61-23): wow_oro_60 se subió sin promesas.md ni citas_audio.mp3
        if candados_entrega.informe(carpeta, ("promesas", "citas", "idiomas", "atlas", "comentarios"),   # idiomas §R70 11-dic; atlas §R64 13-dic; comentarios §R74 14-dic
                                    requeridos=idiomas_canal(_alias(cid))):
            if not forzar:
                raise SystemExit("No subo: faltan las comprobaciones de arriba (regla de oro). Hazlas, o `--forzar` "
                                 "solo si el usuario lo decide.")
            print("  --forzar: se sube SIN esas comprobaciones (anótalo en el ESTADO.md)")
    if publicar or privacidad == "public":
        comprobar_separacion(cid, publicar, None, forzar, short="#shorts" in m["titulo"].lower())
    video = glob.glob(os.path.join(carpeta, "salida", "*_MASTER.mp4"))[0]
    status = dict(privacyStatus="private" if publicar else privacidad, selfDeclaredMadeForKids=bool(m.get("para_ninos")),
                  embeddable=True, publicStatsViewable=True)
    if publicar:
        status["publishAt"] = publicar
    if "contenido_sintetico" in m:      # declaración de contenido alterado o sintético (voz clonada, narrador IA)
        status["containsSyntheticMedia"] = bool(m["contenido_sintetico"])
    tam = os.path.getsize(video)
    ini = requests.post(UPLOAD + "/videos", params=dict(uploadType="resumable", part="snippet,status"),
                        headers={"Authorization": "Bearer " + access_token(cid),
                                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(tam)},
                        json=dict(snippet=_snippet(m), status=status))
    if ini.status_code != 200:
        raise RuntimeError(f"No se pudo iniciar la subida: {ini.text[:400]}")
    destino, pos, TROZO, fallos = ini.headers["Location"], 0, 32 * 1024 * 1024, 0
    from avance import Avance                                   # el % real en la vista Máquina
    av = Avance(tam / 1e6, "MB", "subiendo a YouTube")
    with open(video, "rb") as f:
        while pos < tam:
            av.va(pos / 1e6)
            f.seek(pos)
            datos = f.read(TROZO)
            try:
                r = requests.put(destino, data=datos, headers={
                    "Authorization": "Bearer " + access_token(cid),
                    "Content-Range": f"bytes {pos}-{pos + len(datos) - 1}/{tam}"}, timeout=600)
            except requests.exceptions.RequestException as e:   # 5-dic-2026: un SSLEOFError a media subida tumbaba 1,3 GB
                fallos += 1
                if fallos > 8:
                    raise
                print(f"  corte de red ({type(e).__name__}), reintento {fallos}/8 …", flush=True)
                time.sleep(min(60, 5 * fallos))
                try:   # pregunta a YouTube hasta dónde llegó y sigue desde ahí
                    q = requests.put(destino, headers={"Authorization": "Bearer " + access_token(cid),
                                                       "Content-Range": f"bytes */{tam}"}, timeout=120)
                    if q.status_code in (200, 201):
                        vid = q.json()["id"]
                        break
                    if q.status_code == 308:
                        pos = int(q.headers["Range"].split("-")[1]) + 1 if "Range" in q.headers else 0
                except requests.exceptions.RequestException:
                    pass
                continue
            fallos = 0
            if r.status_code in (200, 201):
                vid = r.json()["id"]
                break
            if r.status_code != 308:
                raise RuntimeError(f"Subida interrumpida (HTTP {r.status_code}): {r.text[:300]} — vuelve a intentar")
            pos = int(r.headers["Range"].split("-")[1]) + 1 if "Range" in r.headers else pos
            print(f"  subido {pos / tam:5.1%}", flush=True)
    print(f"video subido: https://youtu.be/{vid} ({status['privacyStatus']}"
          + (f", se publica {publicar}" if publicar else "") + ")")
    miniatura_y_subtitulos(cid, vid, carpeta, m)
    refrescar_panel(cid)
    print("Regla (13-oct / 22-nov-2026): registra el video en canales/<alias>.json → publicados y BITACORA (el panel ya se "
          "refrescó solo)")
    # lo que la API no hace se hace en Studio con el navegador integrado (el usuario, 21-oct-2026; docs/publicacion.md)
    cfg = _cfg_canal(cid)
    if m.get("idiomas") and "#shorts" not in m["titulo"].lower():
        pend_idi = [f"MINIATURA POR IDIOMA (§R70, 11-dic): {', '.join(m['idiomas'])} en https://studio.youtube.com/video/{vid}/translations "
                    f"(pulsar el nombre del idioma > Miniatura > Añadir > Actualizar; recargar y comprobar); al terminar: "
                    f"python fab.py yt miniatura_idioma {vid}"]
    else:
        pend_idi = []
    pend = pend_idi + (["«Vídeo relacionado» = su largo (cuando el largo ya sea público)"] if "#shorts" in m["titulo"].lower() else []) + (
        ["MONETIZACIÓN (REGLA DE ORO, 17-nov-2026): Anuncios ACTIVADO + casilla de anuncios MID-ROLL marcada (pre/mid/post) "
         "+ cuestionario de idoneidad → Guardar; al terminar: python fab.py yt monetizado " + vid] if cfg.get("monetizado") else [])
    if cfg.get("monetizado"):
        _monet_pendiente(vid, cfg.get("nombre", cid), carpeta)
    if pend:
        print(f"PENDIENTE EN STUDIO (navegador integrado, canal {cfg.get('nombre', cid)}): https://studio.youtube.com/video/{vid}/edit\n  - "
              + "\n  - ".join(pend))
    return vid


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "ayuda"):
        print(__doc__)
        return
    cmd = a[0]
    if cmd == "conectar":
        conectar(int(a[1]) if len(a) > 1 else 3000)
    elif cmd == "canales":
        canales()
    elif cmd == "videos":
        videos(resolver_canal(a[1]))
    elif cmd == "comentarios":
        import comentarios
        comentarios.guardar(a[1], int(a[2]) if len(a) > 2 else 21)
    elif cmd == "comentario":
        import comentarios
        comentarios.pegatina(a[1], a[2], a[3])
    elif cmd == "repetidos":           # REGLA DE ORO 26-nov-2026: ningún comentario dos veces (pantalla ni voz)
        import comentarios
        sys.exit(0 if comentarios.repetidos(a[1]) else 1)
    elif cmd == "canal":
        cfg = json.load(open(os.path.join(CANALES, a[1] + ".json"), encoding="utf-8"))
        configurar_canal(resolver_canal(a[1]), cfg)
    elif cmd == "aplicar":
        aplicar(os.path.join(RAIZ, "videos", a[1]), resolver_canal(a[2]), a[3])
    elif cmd == "metricas":
        metricas(resolver_canal(a[1]), a[1] if not a[1].startswith("UC") else None, int(a[2]) if len(a) > 2 else 28)
    elif cmd == "ingresos":            # 12-dic-2026: dinero de todos los canales monetizados (permiso monetario)
        ingresos(int(a[1]) if len(a) > 1 else 28)
    elif cmd == "publicar":
        pub = a[a.index("--programar") + 1] if "--programar" in a else None
        priv = next((x for x in a[3:] if x in ("private", "unlisted", "public")), "public")
        cambiar_visibilidad(resolver_canal(a[1]), a[2], priv, pub, "--forzar" in a)
    elif cmd == "monetizado":          # REGLA DE ORO 17-nov-2026: da por hecha la monetización (anuncios + mid-roll) de un video
        monetizacion(a[1])
    elif cmd == "monetizacion":        # lista los videos subidos con la monetización aún pendiente en Studio
        monetizacion()
    elif cmd == "miniatura_idioma":    # §R70 11-dic-2026: da por hecha la miniatura de uno o varios idiomas (comprobada en Studio)
        miniaturas_idioma(a[1], a[2:] or None)
    elif cmd == "miniaturas_idioma":   # revisa con la API programados + publicados ≤ 14 d y lista lo pendiente
        miniaturas_idioma(revisar="--sin-api" not in a)
    elif cmd == "subir":
        pub = a[a.index("--publicar") + 1] if "--publicar" in a else None
        priv = next((x for x in a[3:] if x in ("private", "unlisted", "public")), "private")
        subir(os.path.join(RAIZ, "videos", a[1]), resolver_canal(a[2]), priv, pub, "--forzar" in a)
    else:
        sys.exit(f"Comando desconocido '{cmd}'. Usa: python fab.py yt ayuda")


if __name__ == "__main__":
    main()
