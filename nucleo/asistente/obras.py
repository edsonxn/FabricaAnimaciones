"""Lo que el Profeta enseña en la tele (2-dic-2026, pedido de Edson): el avance de un video de la Fábrica (estado, fotos,
miniatura, MASTER), los proyectos de Claude Code que conoce (CNB, Veoci, Escáner…) y la búsqueda en YouTube.

  python nucleo/asistente/obras.py buscar "reina loba"
  python nucleo/asistente/obras.py avance tes_reina_loba
  python nucleo/asistente/obras.py youtube "zelda ocarina review"
"""
import difflib
import glob
import json
import os
import re
import subprocess
import sys
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
NUCLEO = os.path.dirname(AQUI)
RAIZ = os.path.dirname(NUCLEO)
VIDEOS = os.path.join(RAIZ, "videos")

# Proyectos de Claude Code que el Profeta conoce (solo lectura para el investigador; los hilos pueden trabajar ahí).
# CalendarioPareja queda fuera a propósito (personal).
PROYECTOS = {
    "fabrica": dict(nombre="Fábrica de Animaciones", ruta=RAIZ,
                    palabras=["fabrica", "video", "videos", "canal", "canales", "youtube"],
                    que="videos animados y canales de YouTube (este proyecto)"),
    "profeta": dict(nombre="El Profeta (esta app)", ruta=RAIZ,
                    palabras=["profeta", "tu app", "tu aplicacion", "tu codigo", "a ti mismo", "el asistente", "tu interfaz"],
                    que="tu propio código: nucleo/asistente/ (servidor, pantalla, oído, voz) y la app de la tele D:/PuenteTV",
                    nota=("ESTE ENCARGO ES PARA LA APP DEL PROFETA (el asistente de voz que te abrió). Su código: nucleo/asistente/ "
                          "(servidor.py, cerebro.py, acciones.py, obras.py, oido.py, voz.py, hilos.py, pantalla.html, control.html) "
                          "y su doc docs/asistente_voz.md; el mini Profeta y las órdenes de la tele están en D:/PuenteTV/tv "
                          "(docs/tele.md § «Cambiar la app de la tele»). El Profeta ESTÁ CORRIENDO: NO lo detengas, NO lo arranques "
                          "otra vez ni mates procesos python (él se reinicia solo cuando Edson se lo pida). Antes de terminar: "
                          "`python -m py_compile` de cada .py que tocaste y anota el cambio en docs/asistente_voz.md. Al final di "
                          "en una frase que para estrenarlo hay que decirle «Profeta, reiníciate».")),
    "cnb": dict(nombre="Click N Business (CNB)", ruta=r"C:\CNB",
                palabras=["cnb", "click n business", "clic", "click", "prospecto", "prospectos", "cotizacion", "paginas web"],
                que="venta de páginas web a negocios locales: prospectos, cotizaciones, demos"),
    "veoci": dict(nombre="Veoci Accesibilidad", ruta=r"C:\Users\jaire\OneDrive\Documents\VeociAccesibility",
                  palabras=["veoci", "accesibilidad", "accesibility"],
                  que="app web (Next.js + Prisma) de accesibilidad"),
    "escaner": dict(nombre="Escáner (Violentómetro)", ruta=r"D:\Escaner",
                    palabras=["escaner", "violentometro"],
                    que="app Android del escáner / Violentómetro"),
    "juchipila": dict(nombre="Noticias de Juchipila (PaginaFace)", ruta=r"E:\PaginaFace",
                      palabras=["juchipila", "noticias", "pagina de facebook", "paginaface", "vigia"],
                      que="página de Facebook de noticias de Juchipila: vigía, cola de piezas, métricas"),
    "puentetv": dict(nombre="Puente TV", ruta=r"D:\PuenteTV",
                     palabras=["puente tv", "puentetv", "la obra", "app de la tele"],
                     que="la app de la tele (avisos, preguntas, La obra)"),
    "rayo": dict(nombre="Rayo", ruta=r"D:\Rayo", palabras=["rayo"], que="pasar archivos entre la PC y el celular"),
    "whatsappbot": dict(nombre="Bot de WhatsApp", ruta=r"C:\WhatsappBot", palabras=["whatsapp", "bot"],
                        que="bot de WhatsApp"),
    "wowvoces": dict(nombre="WoW Forever Voces", ruta=r"D:\wowForeverVoces", palabras=["wow forever", "voces de wow", "addon"],
                     que="addon de voces para WoW"),
}

IMG = (".jpg", ".jpeg", ".png", ".webp", ".gif")
VID = (".mp4", ".webm", ".mov", ".m4v")
SECRETOS = re.compile(r"(\.env|secret|token|credential|password|_api\.json|auth_info|\.key$|\.pem$)", re.I)


def norma(t):
    t = unicodedata.normalize("NFD", str(t).lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return " ".join(re.sub(r"[^a-z0-9 ]+", " ", t).split())


def proyectos_existentes():
    return {k: p for k, p in PROYECTOS.items() if os.path.isdir(p["ruta"])}


def raices():
    return [p["ruta"] for p in proyectos_existentes().values()]


def proyecto(nombre):
    """'cnb', 'Veoci', 'el escáner' → clave de PROYECTOS (o None)."""
    n = norma(nombre)
    if not n:
        return None
    for k, p in PROYECTOS.items():
        if n == k or n in (norma(x) for x in p["palabras"]) or norma(p["nombre"]) in n:
            return k
    if n in ("asistente", "app del profeta", "la app del profeta", "tu", "ti"):
        return "profeta"
    for k, p in PROYECTOS.items():
        if any(norma(x) in n for x in p["palabras"] if len(x) > 3):
            return k
    return None


def permitido(ruta):
    """Solo medios dentro de los proyectos conocidos, nunca algo que parezca secreto."""
    try:
        r = os.path.realpath(ruta)
    except OSError:
        return False
    if not os.path.isfile(r) or SECRETOS.search(r) or "canales" + os.sep + "tokens" in r:
        return False
    if not r.lower().endswith(IMG + VID + (".pdf",)):
        return False
    bases = [os.path.realpath(b) for b in raices()]
    # las carpetas de videos pueden ser junctions al disco E: se valida contra la ruta pedida también
    return any(r.lower().startswith(b.lower() + os.sep) for b in bases) or \
        any(os.path.abspath(ruta).lower().startswith(os.path.abspath(b).lower() + os.sep) for b in raices())


# ====================================================================== videos de la Fábrica
def _titulo(v):
    d = os.path.join(VIDEOS, v)
    try:
        with open(os.path.join(d, "youtube.json"), encoding="utf-8") as f:
            t = json.load(f).get("titulo")
            if t:
                return t
    except (OSError, ValueError):
        pass
    try:
        with open(os.path.join(d, "ESTADO.md"), encoding="utf-8") as f:
            for ln in f:
                if ln.startswith("# "):
                    return ln[2:].replace("— ESTADO", "").strip()
    except OSError:
        pass
    return v


def buscar(nombre, n=4):
    """Nombre dicho a voz («la reina loba», «el de Messmer») → [(alias, título, puntaje)] de mejor a peor."""
    q = norma(nombre)
    if not q:
        return []
    alias = [d for d in os.listdir(VIDEOS) if not d.startswith(("_", ".")) and os.path.isdir(os.path.join(VIDEOS, d))]
    if nombre.strip() in alias:
        return [(nombre.strip(), _titulo(nombre.strip()), 1.0)]
    pal = [p for p in q.split() if p not in ("el", "la", "los", "las", "de", "del", "video", "un", "una", "que", "y", "en")]
    res = []
    for a in alias:
        na = a.replace("_", " ")
        s = difflib.SequenceMatcher(None, q, na).ratio() * 0.6
        s += sum(1 for p in pal if p in na) / max(1, len(pal))
        res.append([a, s])
    res.sort(key=lambda x: -x[1])
    # con los mejores 25 por nombre de carpeta, se mira también el título (lee archivos: solo unos cuantos)
    mejores = []
    for a, s in res[:25]:
        t = norma(_titulo(a))
        s2 = s + sum(1 for p in pal if p in t) / max(1, len(pal))
        mejores.append((a, _titulo(a), round(s2, 3)))
    mejores.sort(key=lambda x: -x[2])
    return [m for m in mejores if m[2] > 0.35][:n]


def _recientes(d, exts, n, sub=("previews", "salida", "pegatinas", "flow", "mapas", "miniatura", ".")):
    vistos = []
    for s in sub:
        base = os.path.join(d, s)
        if not os.path.isdir(base):
            continue
        for f in os.listdir(base):
            if f.lower().endswith(exts) and not f.startswith("_tmp"):
                p = os.path.join(base, f)
                try:
                    vistos.append((os.path.getmtime(p), p))
                except OSError:
                    pass
    vistos.sort(reverse=True)
    return [p for _, p in vistos[:n]]


def medios_video(v):
    d = os.path.join(VIDEOS, v)
    master = sorted(glob.glob(os.path.join(d, "salida", "*_MASTER.mp4")), key=os.path.getmtime)
    ligeros = sorted(glob.glob(os.path.join(d, "previews", "*ligero*.mp4")) + glob.glob(os.path.join(d, "salida", "*AVANCE*.mp4"))
                     + glob.glob(os.path.join(d, "previews", "*.mp4")), key=os.path.getmtime)
    minis = [p for p in glob.glob(os.path.join(d, "**", "*miniatura*"), recursive=True) if p.lower().endswith(IMG)]
    minis += [p for p in glob.glob(os.path.join(d, "salida", "*")) if p.lower().endswith(IMG)]
    minis = sorted(set(minis), key=os.path.getmtime, reverse=True)
    fotos = [p for p in _recientes(d, IMG, 10) if p not in minis[:1]]
    # las hojas de revisión primero (enseñan mucho en una imagen)
    fotos.sort(key=lambda p: 0 if re.search(r"hoja|promesas|check", os.path.basename(p), re.I) else 1)
    return dict(master=master[-1] if master else None, ligero=ligeros[-1] if ligeros else None,
                miniatura=minis[0] if minis else None, fotos=fotos[:6])


def _yt_id(v):
    """El id de YouTube del video según canales/<alias>.json (publicados: el último con "video" == v)."""
    ult = None
    for ruta in glob.glob(os.path.join(RAIZ, "canales", "*.json")):
        try:
            with open(ruta, encoding="utf-8") as f:
                c = json.load(f)
        except (OSError, ValueError):
            continue
        for p in (c.get("publicados") or []) if isinstance(c, dict) else []:
            if isinstance(p, dict) and p.get("video") == v and p.get("id"):
                ult = dict(id=p["id"], visibilidad=p.get("visibilidad"), programado=p.get("programado"),
                           canal=os.path.basename(ruta)[:-5])
    return ult


def avance(v):
    """{'video','titulo','estado' (texto para la corteza), 'medios', 'yt'}"""
    d = os.path.join(VIDEOS, v)
    est = ""
    try:
        with open(os.path.join(d, "ESTADO.md"), encoding="utf-8") as f:
            lineas = f.read().splitlines()
        cab = []
        for ln in lineas[:14]:
            if ln.startswith("## "):
                break
            if ln.strip() and not ln.startswith("<!--"):
                cab.append(ln)
        curso = []
        for i, ln in enumerate(lineas):
            if re.match(r"^#+\s*(En curso|Sesiones|Siguiente|Pendiente)", ln, re.I):
                curso = lineas[i:i + 10]
                break
        est = "\n".join(cab + [""] + curso)[:2600]
    except OSError:
        est = "(no tiene ESTADO.md)"
    try:
        linea = subprocess.run([sys.executable, os.path.join(RAIZ, "fab.py"), "estado", v], cwd=RAIZ, capture_output=True,
                               text=True, encoding="utf-8", errors="replace", timeout=30).stdout.splitlines()[0]
    except Exception:
        linea = ""
    return dict(video=v, titulo=_titulo(v), estado=(linea + "\n" + est).strip(), medios=medios_video(v), yt=_yt_id(v))


# ====================================================================== YouTube
def youtube(q):
    """Enlace, id o búsqueda → URL de YouTube (la búsqueda la resuelve yt-dlp en la PC: el primer resultado)."""
    q = q.strip()
    m = re.search(r"(?:youtu\.be/|v=|shorts/)([\w-]{11})", q)
    if m:
        return f"https://www.youtube.com/watch?v={m.group(1)}", None
    if re.fullmatch(r"[\w-]{11}", q) and re.search(r"[A-Z0-9_-]", q):
        return f"https://www.youtube.com/watch?v={q}", None
    try:
        r = subprocess.run([sys.executable, "-m", "yt_dlp", f"ytsearch1:{q}", "--get-id", "--get-title", "--no-warnings",
                            "--skip-download", "--flat-playlist"], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=40)
        ls = [x for x in r.stdout.splitlines() if x.strip()]
        if len(ls) >= 2:
            return f"https://www.youtube.com/watch?v={ls[1].strip()}", ls[0].strip()
        if ls and re.fullmatch(r"[\w-]{11}", ls[0].strip()):
            return f"https://www.youtube.com/watch?v={ls[0].strip()}", None
    except Exception:
        pass
    return None, None


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "buscar":
        print(buscar(" ".join(a[1:])))
    elif a[0] == "avance":
        print(json.dumps(avance(a[1]), ensure_ascii=False, indent=1))
    elif a[0] == "youtube":
        print(youtube(" ".join(a[1:])))
    elif a[0] == "proyectos":
        for k, p in proyectos_existentes().items():
            print(f"{k:12} {p['ruta']}")
