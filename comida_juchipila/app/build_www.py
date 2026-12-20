"""Arma app/www (lo que va DENTRO de la app de Android/iOS) a partir de ../sitio/ (lo que genera genera.py).
Uso (desde app/):  python build_www.py                 → para la versión de Play (estadísticas encendidas)
                   python build_www.py --prueba        → para probar: no manda estadísticas
                   python build_www.py --prueba --remoto http://10.0.2.2:8818/   → formularios y datos contra un servidor local
Antes: `python ../genera.py` si cambió algo del sitio. `npm run sync` / publish_aab.py lo corren solos.

- Copia sitio/ completo menos lo que solo vive en el servidor (*.php, privado/, sitemap, robots, .htaccess).
- La web se empaca (no `server.url` a la web: Apple lo rechaza, regla 4.2). Los datos vivos los baja qc-app.js.
- En cada página mete qc-app.js (antes de app.js) y cambia la etiqueta de app.js por window.QC_APPJS: qc-app.js lo carga
  después de refrescar la ficha con la de la web. La página web NO cambia: esto solo pasa en www/.
- negocio/_ficha/ = plantilla para negocios nuevos (dados de alta después de compilar la app): su ficha se baja de la web.
"""
import json, os, re, shutil, sys
sys.stdout.reconfigure(encoding="utf-8")
APP = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(APP)
SITIO, WWW = os.path.join(ROOT, "sitio"), os.path.join(APP, "www")
arg = sys.argv[1:]
PRUEBA = "--prueba" in arg
cfg = json.load(open(os.path.join(ROOT, "config.json"), encoding="utf-8"))
REMOTO = (arg[arg.index("--remoto") + 1] if "--remoto" in arg else cfg["base_url"]).rstrip("/") + "/"
VER = json.load(open(os.path.join(APP, "version.json"), encoding="utf-8"))

if not os.path.exists(os.path.join(SITIO, "index.html")):
    sys.exit("Falta ../sitio/index.html: corre primero python genera.py")
FUERA_DIR = {"privado", "videos", "menus"}   # reels y PDF de menús se ven desde la web (el AAB queda < 10 MB y siempre al día)
# 20-dic: fotos/ SÍ va (foto principal, logos y platillos): sin ellas la ficha salía sin foto y la lista con el logo vacío
# hasta que llegaban de la web. Fuera solo lo pesado que casi nadie abre: fotos de menú (menu_fotos) y referencias ref-*.
import json as _json
_altas = _json.load(open(os.path.join(SITIO, "..", "altas.json"), encoding="utf-8"))
FUERA_FOTOS = {f.split("/")[-1].split("?")[0] for n in _altas for f in (n.get("menu_fotos") or [])}
FUERA_ARCH = {"sitemap.xml", "robots.txt", ".htaccess", "qc-juchipila.txt"}

shutil.rmtree(WWW, ignore_errors=True)
def ignorar(d, nombres):
    rel = os.path.relpath(d, SITIO)
    return [n for n in nombres if (rel == "." and (n in FUERA_DIR or n in FUERA_ARCH)) or n.endswith(".php") or n == ".htaccess"
            or (rel == "fotos" and (n in FUERA_FOTOS or n.startswith("ref-")))]
shutil.copytree(SITIO, WWW, ignore=ignorar)

# plantilla de ficha para negocios nuevos: copia de una ficha cualquiera con el <main> vacío
fichas = sorted(d for d in os.listdir(os.path.join(WWW, "negocio")) if os.path.isfile(os.path.join(WWW, "negocio", d, "index.html"))) \
    if os.path.isdir(os.path.join(WWW, "negocio")) else []
slugs = list(fichas)
if fichas:
    t = open(os.path.join(WWW, "negocio", fichas[0], "index.html"), encoding="utf-8").read()
    t = re.sub(r'<main class="ficha">.*?</main>', '<main class="ficha"><p class="det" style="margin:40px 8px;text-align:center">Cargando el negocio…</p></main>', t, flags=re.S)
    t = re.sub(r'window\.QC=\{[^<]*\};', 'window.QC={"raiz": "../../", "pagina": "negocio", "slug": ""};', t)
    t = re.sub(r'<title>.*?</title>', '<title>¿Qué comemos? Juchipila</title>', t)
    t = re.sub(r'<script type="application/ld\+json">.*?</script>', '', t, flags=re.S)
    os.makedirs(os.path.join(WWW, "negocio", "_ficha"), exist_ok=True)
    open(os.path.join(WWW, "negocio", "_ficha", "index.html"), "w", encoding="utf-8").write(t)
else:
    print("AVISO: el sitio no tiene fichas de negocio; los negocios nuevos se abrirán desde la web cuando haya una plantilla")

# 20-dic: fotos empacadas más ligeras (lado mayor 900 px, JPEG 74): el AAB debe quedar < 10 MB para subirlo desde el navegador
from PIL import Image as _Img
for _d in (os.path.join(WWW, "fotos"), os.path.join(WWW, "assets", "cats")):
    for _f in (os.listdir(_d) if os.path.isdir(_d) else []):
        _p = os.path.join(_d, _f)
        if not _f.lower().endswith((".jpg", ".jpeg")):
            continue
        try:
            _im = _Img.open(_p); _im.load()
            if max(_im.size) > 900:
                _im.thumbnail((900, 900), _Img.LANCZOS)
            _im.convert("RGB").save(_p, "JPEG", quality=74, optimize=True, progressive=True)
        except Exception as _e:
            print("AVISO foto", _f, _e)

# lista de lo empacado (para saber qué pedir a la web)
archivos = []
for d, _, fs in os.walk(WWW):
    for f in fs:
        rel = os.path.relpath(os.path.join(d, f), WWW).replace("\\", "/")
        if not rel.endswith(".html"):
            archivos.append(rel)
paq = {"slugs": slugs, "archivos": sorted(archivos)}
conf = {"remoto": REMOTO, "version": VER["name"], "prueba": PRUEBA}
puente = open(os.path.join(APP, "qc-app.js"), encoding="utf-8").read()
for marca, valor in (("/*__QC_CFG__*/", conf), ("/*__QC_PAQ__*/", paq)):
    assert puente.count(marca) == 1, marca
    i = puente.index(marca) + len(marca)
    fin = puente.index(";", i)                                   # reemplaza el objeto de ejemplo hasta el «;»
    puente = puente[:puente.index(marca)] + json.dumps(valor, ensure_ascii=False, separators=(",", ":")) + puente[fin:]
open(os.path.join(WWW, "assets", "qc-app.js"), "w", encoding="utf-8").write(puente)

# cada página: qc-app.js después de window.QC, y app.js lo carga qc-app.js
n = 0
for d, _, fs in os.walk(WWW):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(d, f)
        h = open(p, encoding="utf-8").read()
        m = re.search(r'<script type="module" src="([^"]*assets/app\.js[^"]*)"></script>', h)
        q = re.search(r'<script>window\.QC=(\{[^<]*\});</script>', h)
        if not m or not q:
            continue
        raiz = json.loads(q.group(1)).get("raiz", "./")
        # 20-dic: lo que no viene empacado (videos, PDF y fotos de menú) apunta directo a la web: antes la ficha empacada
        # mostraba la imagen rota hasta que llegaba la de la web (~1 s) y el diseño brincaba.
        def _web(mm):
            at, q2, v = mm.group(1), mm.group(2), mm.group(3)
            if re.match(r'^(https?:|data:|blob:|tel:|mailto:|#|javascript:|//)', v):
                return mm.group(0)
            ruta, _, cola = v.partition("?")
            if not re.search(r'\.[A-Za-z0-9]{2,5}$', ruta) or ruta.endswith(".html"):
                return mm.group(0)
            abs_ = os.path.normpath(os.path.join(d, ruta))
            if os.path.exists(abs_) or not abs_.startswith(os.path.normpath(WWW)):
                return mm.group(0)
            rel = os.path.relpath(abs_, WWW).replace("\\", "/")
            return f'{at}={q2}{REMOTO}{rel}{"?" + cola if cola else ""}{q2}'
        h = re.sub(r'\b(src|href|poster)=(["\'])([^"\']+)\2', _web, h)
        h = re.sub(r'url\((["\']?)([^"\')]+)\1\)', lambda mm: (lambda r: f"url({mm.group(1)}{r}{mm.group(1)})")(
            _web(re.match(r'(x)=(")(.*)"$', 'x="' + mm.group(2) + '"')).split('="', 1)[1][:-1]), h)
        h = h.replace(m.group(0), f'<script>window.QC_APPJS="{m.group(1)}";</script>')
        h = h.replace(q.group(0), q.group(0) + f'\n<script src="{raiz}assets/qc-app.js"></script>')
        open(p, "w", encoding="utf-8").write(h)
        n += 1
assert n >= 3, f"solo {n} páginas con app.js: ¿cambió genera.py?"
tam = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(WWW) for f in fs)
print(f"www listo: {n} páginas, {len(slugs)} fichas, {len(archivos)} archivos, {tam / 1e6:.1f} MB · web: {REMOTO}" + (" · PRUEBA (sin estadísticas)" if PRUEBA else ""))
