"""Radar de noticias de los «buenos días» (19-dic-2026, el usuario).

Por cada canal (nucleo/datos/radar_canales.json): qué noticias salieron en los últimos 3 días en su categoría (Google News,
México y EE. UU.) y qué videos están despegando en YouTube en las últimas 72 h (vistas por hora). Sirve para aprovechar los
picos de audiencia: si hay algo nuevo y lo bastante grande, se prioriza un video de ese canal.

Pasos (docs/radar_noticias.md):
  python nucleo/radar_noticias.py recolectar      # sin tokens: radar.json + gráficas (canales/metricas/radar/AAAA-MM-DD/)
  (agente Opus: lee radar.json, comprueba en la web y escribe veredicto.json; prompt en docs/radar_noticias.md)
  python nucleo/radar_noticias.py arte              # baja banner y avatar de cada canal (una vez; reporte lo hace solo si faltan)
  python nucleo/radar_noticias.py reporte [--rayo] # láminas + PDF (SIEMPRE PDF) + reporte.md; --rayo manda el PDF al celular
"""
import json, os, re, sys, subprocess, textwrap, time, datetime as dt, email.utils, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
CFG = os.path.join(RAIZ, "nucleo", "datos", "radar_canales.json")
BASE = os.path.join(RAIZ, "canales", "metricas", "radar")
RAYO = r"D:\Rayo\pc\publish\Rayo.exe"
UA = {"User-Agent": "Mozilla/5.0 (radar-fabrica)"}
LOC = {"es": ("es-419", "MX", "MX:es-419"), "en": ("en-US", "US", "US:en")}


def hoy():
    return dt.date.today().isoformat()


def carpeta(fecha=None):
    d = os.path.join(BASE, fecha or hoy())
    os.makedirs(d, exist_ok=True)
    return d


def cfg():
    return json.load(open(CFG, encoding="utf-8"))["canales"]


# ---------------------------------------------------------------- recolectar (sin tokens)
def noticias(q, idioma, ahora):
    hl, gl, ceid = LOC[idioma]
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(dict(q=q + " when:3d", hl=hl, gl=gl, ceid=ceid))
    try:
        raw = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25).read()
    except Exception as e:
        return [], f"noticias «{q}»: {e}"
    out = []
    for it in ET.fromstring(raw).iter("item"):
        t = (it.findtext("title") or "").strip()
        src = (it.findtext("source") or "").strip()
        try:
            f = email.utils.parsedate_to_datetime(it.findtext("pubDate"))
        except Exception:
            continue
        h = (ahora - f).total_seconds() / 3600
        if h > 72:
            continue
        if src and t.endswith(" - " + src):
            t = t[: -len(src) - 3]
        out.append(dict(titulo=t, fuente=src, horas=round(h, 1), fecha=f.isoformat(), enlace=it.findtext("link"), q=q, idioma=idioma))
    return out[:12], None


def _cid(alias):
    try:
        return json.load(open(os.path.join(RAIZ, "canales", alias + ".json"), encoding="utf-8"))["canal_id"]
    except Exception:
        return None


def youtube(alias, q, idioma, ahora, cache):
    import youtube as yt
    desde = (ahora - dt.timedelta(hours=72)).strftime("%Y-%m-%dT%H:%M:%SZ")
    p = dict(part="snippet", q=q, type="video", order="viewCount", publishedAfter=desde, maxResults=15, relevanceLanguage=idioma)
    cids = [c for c in (_cid(alias), _cid("kuriox")) if c]
    for cid in cids:
        try:
            items = yt.api(cid, "GET", "/search", params=p).get("items", [])
            break
        except RuntimeError as e:
            err = str(e)
    else:
        return [], f"youtube «{q}»: {err[:160]}"
    ids = [i["id"]["videoId"] for i in items if i["id"].get("videoId") and i["id"]["videoId"] not in cache]
    if ids:
        vs = yt.api(cids[0], "GET", "/videos", params=dict(part="snippet,statistics,contentDetails", id=",".join(ids))).get("items", [])
        for v in vs:
            f = dt.datetime.fromisoformat(v["snippet"]["publishedAt"].replace("Z", "+00:00"))
            h = max(1.0, (ahora - f).total_seconds() / 3600)
            vis = int(v["statistics"].get("viewCount", 0))
            dur = v["contentDetails"].get("duration", "")
            corto = not re.search(r"\d+M|\d+H", dur) or bool(re.fullmatch(r"PT(0?[0-2])M(\d+S)?", dur or ""))
            cache[v["id"]] = dict(id=v["id"], titulo=v["snippet"]["title"], canal=v["snippet"]["channelTitle"], vistas=vis,
                                  horas=round(h, 1), vph=round(vis / h), short=corto, q=q)
    return [cache[i["id"]["videoId"]] for i in items if i["id"].get("videoId") in cache], None


def recolectar():
    ahora = dt.datetime.now(dt.timezone.utc)
    res, avisos = dict(fecha=hoy(), generado=ahora.isoformat(), canales=[]), []
    for c in cfg():
        n, vids, cache = {}, {}, {}
        for idioma, q in c["noticias"]:
            lst, e = noticias(q, idioma, ahora)
            if e:
                avisos.append(e)
            for x in lst:
                n.setdefault(x["titulo"].lower()[:90], x)
        for idioma, q in c["yt"]:
            lst, e = youtube(c["alias"], q, idioma, ahora, cache)
            if e:
                avisos.append(e)
            for v in lst:
                vids[v["id"]] = v
        nl = sorted(n.values(), key=lambda x: x["horas"])
        vl = sorted(vids.values(), key=lambda v: -v["vph"])
        largos = [v for v in vl if not v["short"]]
        res["canales"].append(dict(alias=c["alias"], nombre=c["nombre"], color=c["color"], actualidad=c["actualidad"],
                                   noticias=nl[:20], videos=largos[:15] + [v for v in vl if v["short"]][:5], n_noticias=len(nl),
                                   pico_vph=largos[0]["vph"] if largos else 0, pico_video=largos[0] if largos else None))
        print(f"  {c['nombre']:22s} noticias {len(nl):3d} · videos {len(vl):3d} · pico {res['canales'][-1]['pico_vph']:>8,} vistas/h", flush=True)
    res["avisos"] = avisos
    d = carpeta()
    json.dump(res, open(os.path.join(d, "radar.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("radar.json →", os.path.join(d, "radar.json"))
    for a in avisos:
        print("  ⚠", a)
    return res


# ---------------------------------------------------------------- reporte (imágenes verticales para el álbum)
FONDO, TXT, MUT, LIN = "#0f1220", "#f3f4f6", "#9ca3af", "#2a2f45"
W, H, DPI = 10.8, 13.5, 100                       # 1080 × 1350


def _plt():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TXT, "axes.labelcolor": MUT, "xtick.color": MUT,
                         "ytick.color": TXT, "axes.edgecolor": LIN, "axes.facecolor": FONDO, "figure.facecolor": FONDO})
    return plt


def _fmt(n):
    return f"{n/1e6:.1f} M" if n >= 1e6 else f"{n/1e3:.1f} mil" if n >= 1e3 else str(int(n))


def _limpio(s):
    """Sin glifos que DejaVu no tiene (japonés, emojis): salían como cuadritos."""
    return re.sub(r"\s{2,}", " ", "".join(ch for ch in str(s) if ord(ch) < 0x2190 or ch in "–—…•·")).strip()


def _texto(fig, x, y, s, ancho, **kw):
    lineas = []
    for parr in _limpio(s).split("\n") if "\n" not in str(s) else [_limpio(t) for t in str(s).split("\n")]:
        lineas += textwrap.wrap(parr, ancho) or [""]
    fig.text(x, y, "\n".join(lineas), va="top", **kw)
    return len(lineas)


def _ver(d):
    p = os.path.join(d, "veredicto.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"global": {}, "canales": {}}


# 19-dic-2026 (el usuario): cada página con el ESTILO de su canal = banner real del canal de fondo arriba, avatar, sus colores,
# siempre en tonos oscuros para leer cómodo. fondo = color de la página; acento = barras y detalles; arte en canales/arte/<alias>/_radar_*.jpg
# (se bajan solos de YouTube con `arte_canales()` si faltan).
TEMAS = {
    "cronicas_warcraft": ("#120d07", "#f2b544"), "radio_yermo": ("#04120a", "#45e07a"), "cronicas_tamriel": ("#14100a", "#dcbf85"),
    "runa_caida": ("#110f09", "#d8a94a"), "cronicas_cod": ("#0f110c", "#d9c88f"), "cronicas_gaming": ("#120a1e", "#b98cff"),
    "kuriox": ("#08111d", "#7cc6ff"), "mil_por_minuto": ("#130e08", "#fb8a2e"), "t_menos_cero": ("#05070c", "#c9d6ff"),
    "mapped_in_blocks": ("#0b1309", "#8fd45a"),
}


def _mezcla(a, b, t):
    a, b = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def arte_canales(forzar=False):
    """Banner y avatar de cada canal desde YouTube (una vez; luego quedan en canales/arte/<alias>/)."""
    import urllib.request
    import youtube as yt
    for c in cfg():
        d = os.path.join(RAIZ, "canales", "arte", c["alias"])
        if not forzar and os.path.exists(os.path.join(d, "_radar_banner.jpg")):
            continue
        os.makedirs(d, exist_ok=True)
        try:
            cid = _cid(c["alias"])
            it = yt.api(_cid("kuriox"), "GET", "/channels", params=dict(part="snippet,brandingSettings", id=cid))["items"][0]
            b = (it.get("brandingSettings", {}).get("image") or {}).get("bannerExternalUrl")
            if b:
                urllib.request.urlretrieve(b + "=w2120-fcrop64=1,00005a57ffffa5a8-k-c0xffffffff-no-nd-rj", os.path.join(d, "_radar_banner.jpg"))
            urllib.request.urlretrieve(it["snippet"]["thumbnails"]["high"]["url"], os.path.join(d, "_radar_avatar.jpg"))
        except Exception as e:
            print("  ⚠ arte de", c["alias"], e)


def _img_arte(alias, nom):
    from PIL import Image
    p = os.path.join(RAIZ, "canales", "arte", alias, f"_radar_{nom}.jpg")
    return Image.open(p).convert("RGB") if os.path.exists(p) else None


def _cabecera(fig, c, v):
    """Banner del canal (recorte 4:1 al centro) oscurecido y fundido con el fondo; avatar redondo con aro del acento;
    píldora con la acción y medidor de urgencia. Devuelve la y donde empieza el contenido."""
    import numpy as np
    from PIL import Image, ImageDraw
    fondo, acento = TEMAS.get(c["alias"], (FONDO, c["color"]))
    hb = .2
    ban = _img_arte(c["alias"], "banner")
    if ban is not None:
        w, h = ban.size
        cw = min(w, int(h * 4))
        x0 = {"kuriox": 0}.get(c["alias"], (w - cw) // 2)       # Kuriox lleva el nombre a la izquierda del banner
        ban = ban.crop((x0, 0, x0 + cw, h)).resize((1080, 270), Image.LANCZOS)
        a = np.asarray(ban).astype(float) / 255 * .82
        fr = np.array([int(fondo[i:i + 2], 16) for i in (1, 3, 5)]) / 255
        t = np.clip((np.arange(270) - 150) / 120, 0, 1)[:, None, None] ** 1.4     # fundido abajo
        a = a * (1 - t) + fr * t
        ax = fig.add_axes([0, 1 - hb, 1, hb])
        ax.imshow(a, aspect="auto", interpolation="lanczos")
        ax.axis("off")
    else:
        fig.patches.append(plt_rect(fig, 0, 1 - hb, 1, hb, _mezcla(fondo, acento, .25)))
        fig.text(.06, 1 - hb / 2, c["nombre"].upper(), fontsize=30, fontweight="bold", va="center")
    # avatar redondo montado sobre el borde del banner
    av = _img_arte(c["alias"], "avatar")
    if av is not None:
        n = 300
        av = av.resize((n, n), Image.LANCZOS).convert("RGBA")
        m = Image.new("L", (n, n), 0)
        ImageDraw.Draw(m).ellipse((10, 10, n - 10, n - 10), fill=255)
        aro = Image.new("RGBA", (n, n), (0, 0, 0, 0))
        ImageDraw.Draw(aro).ellipse((0, 0, n - 1, n - 1), fill=acento)
        aro.paste(av, (0, 0), m)
        ax = fig.add_axes([.045, 1 - hb - .06, .12, .12 * W / H])
        ax.imshow(np.asarray(aro))
        ax.axis("off")
    ac, col = ACC.get(v.get("accion", "nada"), ACC["nada"])
    u = int(v.get("urgencia", 0) or 0)
    x0, y0 = .19, 1 - hb - .028
    fig.text(.19, y0, f"  {c['nombre'].upper()}  ", fontsize=21, fontweight="bold", va="center", color="#ffffff")
    fig.text(.19, y0 - .042, f" {ac} ", fontsize=13, fontweight="bold", va="center", color="#ffffff",
             bbox=dict(boxstyle="round,pad=.45", fc=col, ec="none"))
    # medidor de urgencia: 10 segmentos con el acento del canal
    for i in range(10):
        fig.patches.append(plt_rect(fig, .62 + i * .03, y0 - .052, .024, .02, acento if i < u else _mezcla(fondo, "#ffffff", .12)))
    fig.text(.94, y0 - .02, f"urgencia {u}/10", fontsize=12, color=_mezcla(acento, "#ffffff", .3), ha="right", va="center", fontweight="bold")
    return 1 - hb - .1


def _fila_avatares(fig, C, V, yc):
    import numpy as np
    from PIL import Image, ImageDraw
    n, lado = len(C), .075
    paso = .88 / n
    for i, c in enumerate(C):
        av = _img_arte(c["alias"], "avatar")
        if av is None:
            continue
        col = ACC.get((V["canales"].get(c["alias"]) or {}).get("accion", "nada"), ACC["nada"])[1]
        q = 240
        av = av.resize((q, q), Image.LANCZOS)
        m = Image.new("L", (q, q), 0)
        ImageDraw.Draw(m).ellipse((12, 12, q - 12, q - 12), fill=255)
        aro = Image.new("RGBA", (q, q), (0, 0, 0, 0))
        ImageDraw.Draw(aro).ellipse((0, 0, q - 1, q - 1), fill=col)
        aro.paste(av, (0, 0), m)
        ax = fig.add_axes([.06 + i * paso, yc - lado * W / H / 2, lado, lado * W / H])
        ax.imshow(np.asarray(aro))
        ax.axis("off")


def plt_rect(fig, x, y, w, h, color):
    from matplotlib.patches import FancyBboxPatch
    return FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=.004", transform=fig.transFigure, fc=color, ec="none", zorder=1)


ACC = {"priorizar": ("PRIORIZAR VIDEO", "#ef4444"), "dato": ("DATO EN OTRO VIDEO", "#f59e0b"), "nada": ("SIN PICO", "#4b5563")}


def reporte(fecha=None):
    plt = _plt()
    d = carpeta(fecha)
    R = json.load(open(os.path.join(d, "radar.json"), encoding="utf-8"))
    V = _ver(d)
    sal = os.path.join(d, "reporte")
    os.makedirs(sal, exist_ok=True)
    for f in os.listdir(sal):
        os.remove(os.path.join(sal, f))
    C = R["canales"]
    urg = {c["alias"]: (V["canales"].get(c["alias"]) or {}).get("urgencia", 0) for c in C}
    fd = dt.date.fromisoformat(R["fecha"])
    dias = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
    meses = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
    ftxt = f"{dias[fd.weekday()]} {fd.day}-{meses[fd.month-1]}-{fd.year}"
    pags = []

    # 1) portada: decisiones + urgencia por canal
    fig = plt.figure(figsize=(W, H), dpi=DPI)
    fig.text(.06, .955, "RADAR DE LA FÁBRICA", fontsize=30, fontweight="bold")
    fig.text(.06, .92, f"{ftxt} · noticias ≤ 3 días y videos ≤ 72 h por canal", fontsize=15, color=MUT)
    _fila_avatares(fig, sorted(C, key=lambda c: -urg[c["alias"]]), V, .845)
    g = V.get("global") or {}
    y = .775
    fig.text(.06, y, "Qué haría hoy", fontsize=19, fontweight="bold", color="#fbbf24")
    y -= .035
    for i, dec in enumerate((g.get("decisiones") or ["(sin veredicto del agente: corre el paso 2 de docs/radar_noticias.md)"])[:4]):
        n = _texto(fig, .08, y, f"{i+1}. {dec}", 62, fontsize=15)
        y -= .028 * n + .012
    ax = fig.add_axes([.30, .06, .62, min(.5, y - .12)])
    orden = sorted(C, key=lambda c: urg[c["alias"]])
    ax.barh([c["nombre"] for c in orden], [urg[c["alias"]] for c in orden], color=[c["color"] for c in orden], height=.62)
    for i, c in enumerate(orden):
        ac = (V["canales"].get(c["alias"]) or {}).get("accion", "nada")
        ax.text(urg[c["alias"]] + .15, i, ACC.get(ac, ACC["nada"])[0], va="center", fontsize=10.5, color=ACC.get(ac, ACC["nada"])[1], fontweight="bold")
    ax.set_xlim(0, 13)
    ax.set_xlabel("urgencia de un video (0-10, la decide el agente)")
    ax.set_title("¿Qué canal tiene una ola que aprovechar?", loc="left", fontsize=15, color=TXT, pad=10)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    pags.append(fig)

    # 2) picos de audiencia y volumen de noticias
    fig = plt.figure(figsize=(W, H), dpi=DPI)
    fig.text(.06, .955, "Picos de audiencia (YouTube, 72 h)", fontsize=24, fontweight="bold")
    fig.text(.06, .925, "Vistas por hora del video largo más rápido de cada tema · y cuántas noticias salieron en 3 días", fontsize=12.5, color=MUT)
    ax = fig.add_axes([.30, .50, .62, .38])
    o = sorted(C, key=lambda c: c["pico_vph"])
    ax.barh([c["nombre"] for c in o], [max(1, c["pico_vph"]) for c in o], color=[c["color"] for c in o], height=.62)
    ax.set_xscale("log")
    for i, c in enumerate(o):
        pv = c["pico_video"]
        if pv:
            ax.text(max(1, c["pico_vph"]) * 1.08, i, f"{_fmt(c['pico_vph'])}/h · {_limpio(pv['canal'])[:22]}", va="center", fontsize=9.5, color=MUT)
    ax.set_xlabel("vistas por hora (escala log)")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax2 = fig.add_axes([.30, .07, .62, .35])
    o2 = sorted(C, key=lambda c: c["n_noticias"])
    ax2.barh([c["nombre"] for c in o2], [c["n_noticias"] for c in o2], color=[c["color"] for c in o2], height=.62)
    ax2.set_xlabel("noticias distintas en 3 días (Google News MX + EE. UU.)")
    for s in ("top", "right"):
        ax2.spines[s].set_visible(False)
    pags.append(fig)

    # 3) una lámina por canal: veredicto + videos + noticias
    for c in sorted(C, key=lambda c: -urg[c["alias"]]):
        v = V["canales"].get(c["alias"]) or {}
        fondo, acento = TEMAS.get(c["alias"], (FONDO, c["color"]))
        mut = _mezcla(acento, "#9ca3af", .55)
        fig = plt.figure(figsize=(W, H), dpi=DPI, facecolor=fondo)
        y = _cabecera(fig, c, v)
        if v:
            if v.get("tema"):
                y -= .026 * _texto(fig, .06, y, v["tema"], 52, fontsize=18, fontweight="bold") + .008
            if v.get("fecha_hecho"):
                e = v.get("edad_dias")
                cu = f"faltan {-e} días" if isinstance(e, (int, float)) and e < 0 else f"hace {e} días" if isinstance(e, (int, float)) else ""
                fig.text(.06, y, f"Hecho: {v['fecha_hecho']}  ·  {cu}", fontsize=12.5, color=mut, va="top")
                y -= .03
            y -= .022 * _texto(fig, .06, y, v.get("por_que", ""), 78, fontsize=13) + .01
            if v.get("titulo_propuesto"):
                y -= .024 * _texto(fig, .06, y, "Título: " + v["titulo_propuesto"], 70, fontsize=14, color=acento, fontweight="bold") + .01
        else:
            fig.text(.06, y, "Sin veredicto del agente todavía.", fontsize=14, color=MUT, va="top")
            y -= .04
        vids = [x for x in c["videos"] if not x["short"]][:6]
        if vids:
            alto = .045 * len(vids)
            ax = fig.add_axes([.42, y - alto - .05, .5, alto], facecolor=fondo)
            ax.barh(range(len(vids))[::-1], [x["vph"] for x in vids], color=acento, height=.6)
            ax.tick_params(colors=mut)
            for sp in ax.spines.values():
                sp.set_color(_mezcla(fondo, acento, .3))
            ax.set_yticks(range(len(vids))[::-1])
            ax.set_yticklabels([textwrap.shorten(_limpio(x["titulo"]) or "(título en otro alfabeto)", 44, placeholder="…") + f"\n{_limpio(x['canal'])[:30]} · {_fmt(x['vistas'])} en {int(x['horas'])} h" for x in vids], fontsize=9)
            ax.set_xlabel("vistas por hora")
            ax.set_title("Lo que despega en YouTube (largos, 72 h)", loc="left", fontsize=13, color=acento, x=-.7, fontweight="bold")
            for s in ("top", "right"):
                ax.spines[s].set_visible(False)
            y = y - alto - .12
        fig.text(.06, y, f"Noticias ({c['n_noticias']} en 3 días)", fontsize=14, fontweight="bold", va="top", color=acento)
        y -= .032
        for nn in c["noticias"][:8]:
            if y < .05:
                break
            y -= .021 * _texto(fig, .07, y, f"• {nn['titulo']}  ({nn['fuente']}, hace {int(nn['horas'])} h)", 92, fontsize=11, color=_mezcla(TXT, acento, .12)) + .006
        pags.append(fig)

    rutas = []
    for i, f in enumerate(pags, 1):
        p = os.path.join(sal, f"radar_{R['fecha']}_{i:02d}.png")
        f.savefig(p, dpi=DPI)
        plt.close(f)
        rutas.append(p)
    _md(R, V, os.path.join(sal, f"radar_{R['fecha']}.md"))
    # 19-dic-2026 (el usuario): el reporte SIEMPRE en PDF, para leerlo cómodo en el celular (una lámina por página)
    from PIL import Image
    ims = [Image.open(p).convert("RGB") for p in rutas]
    pdf = os.path.join(sal, f"Radar_fabrica_{R['fecha']}.pdf")
    ims[0].save(pdf, save_all=True, append_images=ims[1:], resolution=100.0)
    print(f"{len(rutas)} láminas → {sal}\nPDF → {pdf}")
    return pdf, rutas


def _md(R, V, p):
    L = [f"# Radar de la fábrica · {R['fecha']}", ""]
    for dec in (V.get("global") or {}).get("decisiones", []):
        L.append(f"- {dec}")
    for c in R["canales"]:
        v = V["canales"].get(c["alias"]) or {}
        L += ["", f"## {c['nombre']} · {v.get('accion', '—')} · {v.get('urgencia', '—')}/10", v.get("tema", ""), v.get("por_que", "")]
        for nn in c["noticias"][:5]:
            L.append(f"- {nn['titulo']} ({nn['fuente']}, {int(nn['horas'])} h) {nn['enlace']}")
    open(p, "w", encoding="utf-8").write("\n".join(L) + "\n")


def rayo(pdf):
    """Manda SOLO el PDF (19-dic-2026, el usuario: siempre en PDF)."""
    subprocess.Popen([RAYO, pdf], creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    print("Mandado por Rayo:", pdf)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "recolectar":
        recolectar()
    elif a[0] == "arte":
        arte_canales("--forzar" in a)
    elif a[0] == "reporte":
        arte_canales()
        f = next((x for x in a[1:] if re.fullmatch(r"\d{4}-\d\d-\d\d", x)), None)
        sal, _ = reporte(f)
        if "--rayo" in a:
            rayo(sal)
    else:
        print(__doc__)
