"""Genera el sitio estático «¿Qué comemos? Juchipila» en sitio/ (una página por categoría y por negocio, para Google).

Uso:  python comida_juchipila/armar_datos.py && python comida_juchipila/genera.py
Ajustes en config.json: base_url (dirección pública sin / final), correo_avisos (altas), etc.
Destacados de la ruleta: destacados.json = [{"slug": "...", "video": "media/x.mp4", "poster": "media/x.jpg", "frase": "..."}]
Menús: en altas.json, "menu": [{"seccion": "Gorditas", "items": [{"n": "De chicharrón", "p": 25, "d": "opcional"}]}]
"""
import html, json, os, re, shutil, sys, urllib.parse
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
SAL = os.path.join(AQUI, os.environ.get("QC_SAL", "sitio"))   # QC_SAL=sitio_reel: copia para los reels (17-dic)
sys.path.insert(0, AQUI)
from armar_datos import slug  # noqa: E402

CFG = dict(base_url="https://clicknbusiness.com.mx/comida", nombre="¿Qué comemos? Juchipila")
if os.path.exists(os.path.join(AQUI, "config.json")):
    CFG.update(json.load(open(os.path.join(AQUI, "config.json"), encoding="utf-8")))
BASE = CFG["base_url"].rstrip("/")
D = json.load(open(os.path.join(AQUI, os.environ.get("QC_DATOS", "datos/negocios.json")), encoding="utf-8"))
for c in D["categorias"]:
    c["slug"] = slug(c["n"])
CAT = {c["k"]: c for c in D["categorias"]}
NEG = D["negocios"]
DEST = json.load(open(os.path.join(AQUI, "destacados.json"), encoding="utf-8")) if os.path.exists(os.path.join(AQUI, "destacados.json")) else []
E = lambda s: html.escape(str(s or ""), quote=True)
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
a_, m_, d_ = D["actualizado"].split("-")
ACT = f"{int(d_)} de {MESES[int(m_) - 1]} de {a_}"
CON_TEL = sum(1 for b in NEG if b["tel"])
TIPO_LD = {"comer": "FoodEstablishment", "pan": "Bakery", "abarrotes": "GroceryStore", "frutas": "GroceryStore",
           "lacteos": "GroceryStore", "bebidas": "LiquorStore", "carnes": "Store", "tortillas": "Store", "agua": "Store", "dulces": "Store"}



# 17-dic-2026: versión de los archivos (el cel guardaba el CSS viejo 7 días y la tarjeta salía sin diseño)
import hashlib as _h
import urllib.parse
VER = _h.sha1(b"".join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "web", f), "rb").read()
                       for f in ("app.css", "app.js", "mapa3d.js", "calles_nombres.json", "detalles.json"))).hexdigest()[:8]

def _ver_img():
    h = _h.sha1()
    for d in ("fotos", "menus", os.path.join("web", "cats")):
        base = os.path.join(AQUI, d)
        for raiz, _, fs in os.walk(base):
            for f in sorted(fs):
                h.update(f.encode()); h.update(open(os.path.join(raiz, f), "rb").read())
    return h.hexdigest()[:8]


def huellas(sal):
    """18-dic: cada foto/menú/pdf lleva ?v=<huella de su contenido>. Las fotos se guardan 30 días en el cel;
    si una cambia de contenido con el mismo nombre (foto real en lugar de la genérica), la huella cambia y el cel la baja otra vez."""
    cache = {}
    def h(rel):
        if rel not in cache:
            f = os.path.join(sal, rel.replace("/", os.sep))
            cache[rel] = _h.md5(open(f, "rb").read()).hexdigest()[:8] if os.path.isfile(f) else None
        return cache[rel]
    pat = re.compile(r'((?:fotos|menus|media|videos|assets/cats)/[^"\'()\s?<>]+?\.(?:jpe?g|png|webp|pdf|mp4))(?![?\w])')
    def poner(m):
        v = h(m.group(1)); return m.group(1) + (f"?v={v}" if v else "")
    n = 0
    for raiz, _, fs in os.walk(sal):
        for f in fs:
            if not (f.endswith(".html") or f in ("negocios.json", "destacados.json")):
                continue
            ruta = os.path.join(raiz, f); t = open(ruta, encoding="utf-8").read(); t2 = pat.sub(poner, t)
            if t2 != t:
                open(ruta, "w", encoding="utf-8").write(t2); n += 1
    return n


def fmt(t):
    return f"{t[:3]} {t[3:6]} {t[6:]}" if t else ""


def tarjeta(b, r, i=0):
    c = CAT.get(b["cat"], dict(e="🍴", n="Comida", color="#7d6b5d"))
    mapa = (f'<a class="bt mapa" href="https://www.google.com/maps/search/?api=1&amp;query={b["lat"]},{b["lng"]}" target="_blank" rel="noopener" '
            f'aria-label="Cómo llegar a {E(b["nombre"])}">📍 <span class="tx">Cómo llegar</span></a>') if b.get("lat") else ""
    ver = f'<a class="bt ver" href="{r}negocio/{b["slug"]}/{"#menu" if b.get("menu") else ""}">{"Ver menú y pedir" if b.get("menu") else "Ver negocio"} <span class="fl">→</span></a>'
    sellos = "".join([
        '<span class="sello top">★ Destacado</span>' if b.get("destacado") else "",
        '<span class="sello ok">✔ Confirmado</span>' if b.get("confirmado") else "",
        ('<span class="sello dom">🛵 Envío gratis</span>' if b.get("envio") == "gratis" else
         f'<span class="sello dom">🛵 Envío ${b["envio"]}</span>' if isinstance(b.get("envio"), (int, float)) else
         f'<span class="sello dom">🛵 Envío {E(b["envio"]).replace("desde ", "desde $")}</span>' if str(b.get("envio", "")).startswith("desde") else
         '<span class="sello dom">🛵 A domicilio</span>') if b.get("domicilio") is True else "",
        '<span class="sello menu-s">📋 Menú con precios</span>' if b.get("menu") or b.get("menu_fotos") else "",
        f'<span class="sello">🕑 {E(b["horario"])}</span>' if b.get("horario") else "",
        f'<span class="sello estr">★ {b["calif"]} ({b["n_res"]})</span>' if b.get("n_res") else "",
        '<span class="sello rep">Reportado como cerrado</span>' if b.get("estado") == "reportado" else ""])
    if b["tel"]:
        acc = (f'<a class="bt llama" href="tel:+52{b["tel"]}" aria-label="Llamar al {fmt(b["tel"])}"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg><span class="tx">{fmt(b["tel"])}</span></a>'
               f'<a class="bt wa" href="https://wa.me/52{b["tel"]}" target="_blank" rel="noopener" aria-label="WhatsApp"><svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" d="M3.6 20.4l1.2-4.1A8.4 8.4 0 1 1 8 19.2z"/><path fill="currentColor" d="M9.1 7.6c.3-.4.8-.4 1 .1l.7 1.6c.1.3 0 .6-.2.8l-.5.5c.5 1.1 1.4 2 2.5 2.5l.5-.5c.2-.2.5-.3.8-.2l1.6.7c.5.2.5.7.1 1-.8.8-2 1-3 .6-2-.9-3.6-2.5-4.5-4.5-.5-1-.2-2.2.6-3z"/></svg><span class="tx">WhatsApp</span></a><span class="salto"></span>{mapa}{ver}')
    else:
        acc = f'<a class="bt falta" href="{r}agrega-tu-negocio/?de={b["slug"]}">¿Tienes su teléfono? Pásalo</a><span class="salto"></span>{mapa}{ver}'
    det = E(b.get("vende") or c["n"]) + (f' · {E(b["dir"])}' if b.get("dir") else "")
    ft = f'{r}{b["foto"]}' if b.get("foto") else f'{r}assets/cats/{b["cat"]}.jpg'
    return (f'<article class="tarj con-ft{" dest" if b.get("destacado") else ""}" data-slug="{b["slug"]}" style="--i:{min(i, 12)};--c:{c["color"]}"><i class="tarj-ft" aria-hidden="true" style="background-image:url({ft})"></i>'
            + ico_cat(r, c) + f'<a class="nom" href="{r}negocio/{b["slug"]}/">{E(b["nombre"])} <span class="fl" aria-hidden="true">›</span></a>'
            f'<div><div class="det">{det}</div><div class="sellos">{sellos}</div></div><div class="acc">{acc}</div></article>')


def orden(lista):
    return sorted(lista, key=lambda b: (not b.get("destacado"), b.get("estado") == "reportado", not b.get("domicilio"), not b["tel"], not b.get("confirmado"),
                                        -b.get("puntaje", 3.5), CAT[b["cat"]]["grupo"] != "comer", b["nombre"]))


def cabeza(titulo, desc, ruta, r, qc, ld=None, indexar=True, extra=""):
    url = f"{BASE}/{ruta}"
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    return f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<script>try{{if(sessionStorage.getItem("qc-ya"))document.documentElement.classList.add("sin-telon");sessionStorage.setItem("qc-ya","1")}}catch(e){{}}
function qcAtras(a){{try{{var f=a&&a.from;return a&&a.navigationType==="traverse"&&f&&a.entry&&a.entry.index<f.index}}catch(e){{return false}}}}
addEventListener("pagereveal",function(e){{if(e.viewTransition&&window.navigation&&qcAtras(navigation.activation))e.viewTransition.types.add("atras")}});
addEventListener("pageswap",function(e){{try{{if(e.viewTransition&&e.activation&&e.activation.navigationType==="traverse"&&e.activation.entry.index<navigation.currentEntry.index)e.viewTransition.types.add("atras")}}catch(x){{}}}});</script>
<title>{E(titulo)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
{'' if indexar else '<meta name="robots" content="noindex, follow">'}
<meta property="og:type" content="website"><meta property="og:locale" content="es_MX">
<meta property="og:title" content="{E(titulo)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/og.jpg?v=2"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#b8401f">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='24' fill='%23b8401f'/%3E%3Ctext x='50' y='70' font-size='62' text-anchor='middle'%3E🌮%3C/text%3E%3C/svg%3E">
<link rel="preload" href="{r}assets/fuentes/Poppins-ExtraBold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/app.css?v={VER}">
<script>window.QC={json.dumps(qc, ensure_ascii=False)};</script>
<script type="module" src="{r}assets/app.js?v={VER}"></script>
{lds}{extra}
</head>
<body>
<header class="tope"><div class="tope-in">
  <a class="logo" href="{r}" aria-label="Inicio"><b>🌮</b>¿Qué <span>comemos?</span></a>
  <form class="busca" role="search" action="{r}"><span aria-hidden="true">🔎</span><input type="search" name="q" placeholder="Gorditas, pizza, carne…" aria-label="Buscar"></form>
  <button class="btn-reels" type="button" data-reels="tope" aria-label="Ver Antojos: videos de los negocios"><span class="play">▶</span><span class="tx">Antojos</span></button>
  <a class="btn-alta-mini" href="{r}agrega-tu-negocio/">+ Tu negocio</a>
</div></header>
"""


def pie(r):
    cats = "".join(f'<a href="{r}{c["slug"]}/">{c["e"]} {E(c["n"])}</a>' for c in D["categorias"])
    return f"""<footer class="pie">
  <nav aria-label="Categorías">{cats}</nav>
  <p>Actualizado el {ACT}. Datos iniciales: Directorio Estadístico Nacional de Unidades Económicas (DENUE) del INEGI; los marcados «Confirmado» ya los verificamos y los demás pueden haber cambiado.
  Mapa: relieve Copernicus y calles © colaboradores de OpenStreetMap.</p>
  <p>¿Es tu negocio y quieres corregir algo o quitar tus datos? <a href="{r}agrega-tu-negocio/">Escríbenos aquí</a>. · <a href="{r}anunciate/">Anuncia tu negocio</a> · <a href="{r}privacidad/">Aviso de privacidad</a> · <a href="{r}privacidad/#creditos">Créditos de fotos</a></p>
</footer>
<div class="hoja" id="hoja" role="dialog" aria-label="Negocio"><button class="cierra" aria-label="Cerrar">✕</button><div class="cont"></div></div>
</body></html>"""


def interruptor_dom(cls=""):
    return (f'<label class="dom-sw {cls}"><input type="checkbox" class="solo-dom" role="switch">'
            '<span class="moto" aria-hidden="true"><span class="calle"></span><span class="m">🛵</span><i class="humo"></i><i class="humo"></i><i class="humo"></i></span>'
            '<span class="chispas" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></span>'
            '<span class="txt"><b>A domicilio</b><small>Solo los que te lo llevan</small></span>'
            '<span class="riel" aria-hidden="true"><i></i></span></label>')


def cuantos_txt(c):
    return (f'{c["total"]} lugar' + ('es' if c["total"] != 1 else '')) if c["total"] else "Pronto"


def ico_cat(r, c, cls="ico"):
    """Icono de categoría = foto redonda del platillo (web/cats/ico); sin foto, el emoji."""
    if os.path.exists(os.path.join(AQUI, "web", "cats", "ico", c["k"] + ".jpg")):
        return f'<div class="{cls} foto" aria-hidden="true" style="background-image:url({r}assets/cats/ico/{c["k"]}.jpg)"></div>'
    return f'<div class="{cls}" aria-hidden="true">{c["e"]}</div>'


def bloque_cats(r):
    out, vacias = [], []
    for g, tit in (("comer", "Para comer ya"), ("despensa", "Para la despensa")):
        tile = lambda c: (f'<a class="cat" href="{r}{c["slug"]}/" data-cat="{c["k"]}" aria-pressed="false">{ico_cat(r, c, "e")}'
                          f'<span class="n">{E(c["n"])}</span><span class="k">{cuantos_txt(c)}</span></a>')
        cs = [c for c in D["categorias"] if c["grupo"] == g and c["k"] != "otros"]
        con = "".join(tile(c) for c in cs if c["total"])
        if con: out.append(f'<h3 class="grupo-tit">{tit}</h3><div class="cats">{con}</div>')
        vacias.extend(c for c in cs if not c["total"])
    if vacias:   # 18-dic: las categorías sin lugares, juntas y plegadas (antes 16 tarjetas «Pronto» en medio)
        out.append(f'<details class="cats-pronto"><summary>Próximamente: {len(vacias)} categorías más</summary><div class="cats">{"".join(tile(c) for c in vacias)}</div></details>')
    return "".join(out)


def bloque_mapa(r, ley):
    chips = '<button class="chip" data-cat="todos" aria-pressed="true">✨ Todos</button>' + "".join(
        f'<button class="chip" data-cat="{c["k"]}" aria-pressed="false">{c["e"]} {E(c["n"].split(",")[0])}</button>' for c in D["categorias"] if c["k"] != "otros")
    return f"""<section class="sec" id="mapa-sec" aria-label="Mapa de Juchipila">
  <div class="sec-tit"><h2>Juchipila en el mapa</h2><span>Toca un pin</span></div>
  <div class="mapa-caja" id="mapa">
    <div class="mapa-barra"><button class="cat-sel" id="cat-sel" type="button" aria-haspopup="true" aria-expanded="false" aria-controls="cat-panel"><span id="cat-sel-t">✨ Todas las categorías</span><span class="flecha">▾</span></button>{interruptor_dom("mini")}</div>
    <div class="mapa-chips" id="cat-panel" role="menu" aria-label="Filtrar el mapa" hidden>{chips}</div>
    <div class="mapa-cubre" id="mapa-cubre">Cargando la maqueta de Juchipila…</div>
    <div class="mapa-ley" id="mapa-ley">{ley}</div>
    <div class="mapa-zoom"><button id="zoom-mas" aria-label="Acercar">+</button><button id="zoom-menos" aria-label="Alejar">−</button></div>
    <button class="tour-bt" id="tour-bt" type="button" {'' if NEG else 'hidden'}>✈️ Tour gastronómico</button>
    <div class="tour-tarj" id="tour-tarj" aria-live="polite"></div>
  </div>
</section>"""


def bloque_lista(r, lista, titulo, n_txt):
    tarj = "".join(tarjeta(b, r, i) for i, b in enumerate(orden(lista)[:24])) or f'''<div class="vacio estreno">🆕 <b>El directorio acaba de abrir.</b><br>Lo vamos llenando con los negocios que la gente nos comparte.<br><a href="{r}agrega-tu-negocio/">¿Vendes comida o conoces un lugar? Agrégalo gratis</a></div>'''
    return f"""<section class="sec" id="lista-sec">
  <div class="lista-tit"><h2 id="lista-h">{E(titulo)}</h2><span id="lista-n">{E(n_txt)}</span>{interruptor_dom()}</div>
  <div class="lista" id="lista">{tarj}</div>
  <button class="mas" id="mas" {'hidden' if len(lista) <= 24 else ''}>Ver más lugares</button>
</section>"""


def redireccion():
    """Con dominio propio (config.json: "redirigir": true), toda visita por otra dirección (clicknbusiness.com.mx/comida,
    www., http) va con 301 al dominio: Google junta todo en una sola dirección."""
    if not CFG.get("redirigir"):
        return ""
    host = BASE.split("//", 1)[1].split("/", 1)[0]
    return ("<IfModule mod_rewrite.c>\nRewriteEngine On\n"
            # la dirección vieja clicknbusiness.com.mx/comida/… → misma página en el dominio
            "RewriteCond %{HTTP_HOST} !^" + re.escape(host) + "$ [NC]\nRewriteCond %{REQUEST_URI} ^/comida/?(.*)$\n"
            f"RewriteRule ^ https://{host}/%1 [R=301,L]\n"
            # www. o http → https sin www
            "RewriteCond %{HTTP_HOST} !^" + re.escape(host) + "$ [NC,OR]\nRewriteCond %{HTTPS} off\n"
            f"RewriteRule ^ https://{host}%{{REQUEST_URI}} [R=301,L]\n"
            # categorías renombradas el 18-dic
            f"RewriteRule ^gorditas-y-antojitos/?$ https://{host}/gorditas/ [R=301,L]\n"
            f"RewriteRule ^tacos-y-tortas/?$ https://{host}/tacos/ [R=301,L]\n"
            f"RewriteRule ^negocio/ensaladas-y-comida-china-federico/?$ https://{host}/negocio/fe-ensaladas-y-emparedados/ [R=301,L]\n</IfModule>\n")


def formulario(r, tipo="alta"):
    opts = "".join(f'<option value="{c["k"]}">{c["e"]} {E(c["n"])}</option>' for c in D["categorias"] if c["k"] != "otros")
    destacar = tipo == "destacar"
    return f"""<form class="f" id="form-alta" autocomplete="on">
  <input type="hidden" name="tipo" value="{tipo}">
  <label class="trampa" aria-hidden="true">No llenar <input name="web" tabindex="-1" autocomplete="off"></label>
  <label>Nombre del negocio<input name="nombre" required maxlength="80" placeholder="Gorditas Doña Chela"></label>
  <label>¿Qué es?<select name="cat" required><option value="">Elige…</option>{opts}</select></label>
  <label class="ancho">¿Qué vendes?<textarea name="vende" maxlength="300" placeholder="Gorditas de guisado, tacos dorados, aguas frescas…"></textarea></label>
  <label>Teléfono o WhatsApp<input name="tel" type="tel" inputmode="tel" required maxlength="20" placeholder="467 123 4567"></label>
  <label>Dirección del local <small style="font-weight:500;opacity:.7">(para ponerte en el mapa)</small><input name="dir" required minlength="6" maxlength="140" placeholder="Calle, número y colonia"></label>
  <div class="ancho"><b style="font-size:13.5px">¿Tienes servicio a domicilio?</b>
    <div class="opciones" role="radiogroup" style="margin-top:6px">
      <label><input type="radio" name="domicilio" value="si" required><span>🛵 Sí</span></label>
      <label><input type="radio" name="domicilio" value="no"><span>🏠 Solo para recoger</span></label>
    </div></div>
  <div class="ancho envio" id="envio" hidden><b style="font-size:13.5px">¿Cuánto cobras de envío?</b>
    <div class="opciones" role="radiogroup" style="margin-top:6px">
      <label><input type="radio" name="envio" value="gratis"><span>🎁 Envío gratis</span></label>
      <label><input type="radio" name="envio" value="costo"><span>💲 Cobro el envío</span></label>
    </div>
    <label class="envio-monto" hidden style="margin-top:8px">Costo del envío (pesos)<input name="envio_costo" type="number" inputmode="numeric" min="1" max="500" placeholder="20"></label></div>
  <label>Horario<input name="horario" required maxlength="80" placeholder="Lun a sáb, 6 a 11 pm"></label>
  {bloque_menu() if not destacar else ""}
  <label>Tu nombre (opcional)<input name="contacto" maxlength="60"></label>
  {'<label class="ancho">¿Qué te interesa?<select name="paquete"><option>Aparecer en los primeros lugares</option><option>Video publicitario</option><option>Menú digital</option><option>Flyers</option><option>Todo el paquete</option></select></label>' if destacar else ''}
  <button class="enviar ancho" type="submit">{'Quiero destacar mi negocio' if destacar else 'Dar de alta mi negocio gratis'}</button>
  <p class="f-msj ancho" role="status" aria-live="polite"></p>
</form>"""


def bloque_menu():
    fila = ('<div class="fila"><input name="prod[]" maxlength="60" placeholder="{p}" aria-label="Producto">'
            '<span class="pesos">$</span><input name="precio[]" type="number" inputmode="decimal" min="1" max="99999" step="0.5" placeholder="{c}" aria-label="Precio"></div>')
    ej = [("Gordita de chicharrón", "25"), ("Orden de tacos dorados", "60"), ("Agua fresca grande", "30")]
    return f"""<fieldset class="ancho menu-f" id="menu-f"><legend>📋 Tu menú con precios <em>obligatorio</em></legend>
    <p class="ayuda">Mínimo <b>3 productos con su precio</b>. Escríbelos aquí, sube una foto de tu menú, o las dos. Sin precios no podemos darte de alta.</p>
    <div class="filas-menu">{"".join(fila.format(p=p, c=c) for p, c in ej)}</div>
    <button type="button" class="mas-prod">+ Agregar otro producto</button>
    <label class="foto-menu"><span>📷 Subir foto del menú <small>(hasta 3)</small></span><input type="file" name="fotos" accept="image/*" multiple></label>
    <div class="miniaturas" aria-live="polite"></div>
    <label class="chk" hidden><input type="checkbox" name="foto_precios" value="1"> En mi foto se leen los precios</label>
    <p class="cuenta-menu" aria-live="polite"></p>
  </fieldset>"""


def bloque_alta(r):
    return f"""<section class="sec" id="alta">
  <div class="alta">
    <h2>¿Tienes negocio? <span>Date de alta gratis.</span></h2>
    <p class="sub">Sin cuentas ni contraseñas. Llenas esto, lo revisamos y tu negocio aparece en el directorio para que más gente del pueblo te encuentre.</p>
    <div class="pasos"><div class="paso"><b>1</b>Llenas el mini formulario</div><div class="paso"><b>2</b>Lo revisamos</div><div class="paso"><b>3</b>Te llegan más pedidos</div></div>
    {formulario(r)}
  </div>
</section>"""


def bloque_pronto(r):
    return f"""<section class="sec"><a class="banda" href="{r}anunciate/"><span class="e">📣</span><span><b>¿Quieres que tu negocio salga primero?</b><small>Video publicitario, menú digital y flyers. Conoce cómo.</small></span></a>
  <div class="banda" style="margin-top:10px;background:#fff"><span class="e">🛒</span><span><b>Arma tu pedido y mándalo por WhatsApp</b><small>En los lugares con menú tocas + en lo que quieres y le llega listo al negocio. Pronto: pagar en línea.</small></span></div></section>"""


def escribir(ruta, contenido):
    f = os.path.join(SAL, ruta, "index.html") if not ruta.endswith((".xml", ".txt", ".php", ".json")) else os.path.join(SAL, ruta)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, "w", encoding="utf-8").write(contenido)


def estrellas(n):
    n = round(n or 0)
    return "★" * n + "☆" * (5 - n)


def fotos_res(r, raiz):
    return ('<div class="res-fotos">' + "".join(f'<a href="{raiz}{E(f)}" target="_blank" rel="noopener"><img src="{raiz}{E(f)}" alt="Foto de un cliente" loading="lazy"></a>'
                                                for f in r.get("fotos", [])) + "</div>") if r.get("fotos") else ""


def estilo_marca(b, c):
    """Colores de la marca del negocio (altas.json → marca); sin marca, los de su categoría."""
    m = b.get("marca") or {}
    c1 = m.get("c1") or c["color"]
    return (f'--m1:{c1};--m2:{m.get("c2") or "#2a170c"};--mt:{m.get("tinta") or "#fff"};'
            f'--ma:{m.get("acento") or c1}')


def portada(b, c, r):
    """Portada de la ficha con la identidad del negocio: su foto de fondo, degradado de su color, logo grande y nombre."""
    logo = (f'<div class="ico foto logo" role="img" aria-label="Logo de {E(b["nombre"])}" style="background-image:url({r}{E(b["logo"])})"></div>'
            if b.get("logo") else ico_cat(r, c))
    fondo = f' style="background-image:url({r}{E(b["foto"])})"' if b.get("foto") else ""
    cred = f'<small class="cred">{E(b.get("foto_credito") or "Foto del negocio")}</small>' if b.get("foto") else ""
    dom = '<span class="sello-dom">🛵 A domicilio</span>' if b.get("domicilio") else ""
    return (f'<div class="portada entra{" con-foto" if b.get("foto") else ""}"{fondo}><i class="cinta"></i>{cred}'
            f'<div class="port-cab">{logo}<div><h1>{E(b["nombre"])}</h1><p class="det">{E(c["n"])} en Juchipila, Zacatecas</p>{dom}</div></div></div>')


def opiniones(b, raiz="../../"):
    lista = "".join(f'<li data-id="{E(r.get("id", ""))}" data-e="{r["estrellas"]}"><b class="est" aria-label="{r["estrellas"]} de 5">{estrellas(r["estrellas"])}</b> <span class="quien">{E(r.get("nombre") or "Vecino de Juchipila")}'
                    f' · {E(r.get("fecha", "")[:10])}</span>{f"<p>{E(r.get(chr(116) + chr(101) + chr(120) + chr(116) + chr(111)))}</p>" if r.get("texto") else ""}'
                    f'{fotos_res(r, raiz)}</li>' for r in b.get("resenas", []))
    todas = [f for r in b.get("resenas", []) for f in r.get("fotos", [])]
    galeria = (f'<h3 class="gal-tit">📷 Fotos de clientes ({len(todas)})</h3><div class="menu-fotos">' + "".join(
        f'<a href="{raiz}{E(f)}" target="_blank" rel="noopener"><img src="{raiz}{E(f)}" alt="Foto de un cliente de {E(b["nombre"])}" loading="lazy"></a>'
        for f in todas[:12]) + "</div>") if todas else ""
    resumen = (f'<p class="prom"><b>{b["calif"]}</b> <span class="est">{estrellas(b["calif"])}</span> <span>{b["n_res"]} opiniones</span></p>'
               if b.get("n_res") else '<p class="prom vacia">Todavía nadie opina. ¿Ya pediste aquí? Sé el primero.</p>')
    radios = "".join(f'<label><input type="radio" name="estrellas" value="{i}" required><span aria-label="{i} estrellas">★</span></label>' for i in range(5, 0, -1))
    return f"""<section class="opin" id="opiniones" data-slug="{b["slug"]}">
  <h2>Opiniones</h2>{resumen}{galeria}<ul class="resenas">{lista}</ul>
  <details class="op-caja" open><summary>⭐ Dejar mi opinión</summary>
  <form class="f f-op" data-tipo="resena">
    <label class="trampa" aria-hidden="true">No llenar <input name="web" tabindex="-1" autocomplete="off"></label>
    <div class="calificar" role="radiogroup" aria-label="Calificación">{radios}</div>
    <label>Tu comentario (opcional)<textarea name="texto" maxlength="400" placeholder="¿Cómo te fue? ¿Llegó a tiempo? ¿Qué pediste?"></textarea></label>
    <label class="foto-menu foto-res"><span>📷 Agregar fotos <small>(tu platillo, el lugar; hasta 3)</small></span><input type="file" name="fotos" accept="image/*" multiple></label>
    <div class="miniaturas" aria-live="polite"></div>
    <label>Tu nombre (opcional)<input name="nombre" maxlength="40"></label>
    <button class="enviar" type="submit">Publicar opinión</button><p class="f-msj" role="status" aria-live="polite"></p>
  </form></details>
  <details class="op-caja rep"><summary>🚩 Reportar un problema</summary>
  <form class="f f-op" data-tipo="reporte">
    <label class="trampa" aria-hidden="true">No llenar <input name="web" tabindex="-1" autocomplete="off"></label>
    <div class="opciones" role="radiogroup">
      <label><input type="radio" name="motivo" value="cerrado" required><span>Ya cerró</span></label>
      <label><input type="radio" name="motivo" value="telefono"><span>El teléfono no sirve</span></label>
      <label><input type="radio" name="motivo" value="datos"><span>Datos equivocados</span></label>
      <label><input type="radio" name="motivo" value="otro"><span>Otro</span></label></div>
    <label>Cuéntanos (opcional)<textarea name="texto" maxlength="300"></textarea></label>
    <button class="enviar" type="submit">Enviar reporte</button><p class="f-msj" role="status" aria-live="polite"></p>
  </form></details>
</section>"""


def llegar(b):
    """Botón «Cómo llegar» (uno por sucursal si el negocio tiene varias)."""
    est = 'class="bt mapa" style="display:inline-flex;width:auto;padding:0 14px;margin:0 6px 6px 0"'
    url = lambda la, ln: f"https://www.google.com/maps/search/?api=1&amp;query={la},{ln}"
    if b.get("sucursales"):
        return '<p style="margin:10px 2px">' + "".join(f'<a {est} href="{url(su["lat"], su["lng"])}" target="_blank" rel="noopener">📍 {E(su["n"])}</a>'
                                                       for su in b["sucursales"]) + "</p>"
    return f'<p style="margin:10px 2px"><a {est} href="{url(b["lat"], b["lng"])}" target="_blank" rel="noopener">📍 Cómo llegar</a></p>' if b.get("lat") else ""


def precio(p):
    return f"${p:,.0f}" if float(p) == int(p) else f"${p:,.2f}"


def pedible(s, i):
    """Atributos de un producto que se puede pedir (con precio): nombre completo y precio para el carrito."""
    if not i.get("p"):
        return ""
    n = i["n"] if not s.get("seccion") or s["seccion"].lower() in i["n"].lower() else f'{i["n"]} ({s["seccion"].split("(")[0].strip()})'
    return f' data-n="{E(n)}" data-p="{float(i["p"]):g}"'


def seccion_menu(b, r):
    if not (b.get("menu") or b.get("menu_fotos") or b.get("menu_pdf")):
        return ""
    def lista(s):
        return "<ul>" + "".join(
            f'<li{pedible(s, i)}><span>{E(i["n"])}{f"<small>{E(i.get(chr(100)))}</small>" if i.get("d") else ""}</span><b>{precio(i["p"]) if i.get("p") else ""}</b></li>'
            for i in s["items"]) + "</ul>"
    menu = b.get("menu", [])
    if len(menu) > 1:   # 18-dic: cada sección se abre y se cierra (los menús largos cansaban de tanto bajar)
        def cab(s):
            ps = [i["p"] for i in s["items"] if i.get("p")]
            return (f'<summary><span class="ms-n">{E(s.get("seccion") or "Menú")}</span><span class="ms-info">{len(s["items"])} '
                    f'{"producto" if len(s["items"]) == 1 else "productos"}{f" · desde {precio(min(ps))}" if ps else ""}</span>'
                    f'<span class="ms-lleva" hidden></span><span class="ms-fl" aria-hidden="true"></span></summary>')
        secc = "".join(f'<details class="menu-sec"{" open" if k == 0 else ""}>{cab(s)}{lista(s)}</details>' for k, s in enumerate(menu))
    else:
        secc = "".join(lista(s) for s in menu)
    fotos = "".join(f'<a href="{r}{E(f)}" target="_blank" rel="noopener"><img src="{r}{E(f)}" alt="Foto del menú de {E(b["nombre"])}" loading="lazy"></a>'
                    for f in b.get("menu_fotos", []))
    pedido = ""
    if b.get("tel") and b.get("menu"):   # pedido armado → WhatsApp (app.js arma el carrito con estos datos)
        envio = "gratis" if b.get("envio") == "gratis" else (str(b["envio"]) if b.get("envio") else "")
        pedido = (f' data-pedido="1" data-slug="{E(b["slug"])}" data-nombre="{E(b["nombre"])}" data-tel="{E(b["tel"])}"'
                  f' data-dom="{"si" if b.get("domicilio") is True else "no" if b.get("domicilio") is False else "?"}" data-envio="{E(envio)}"')
    return (f'<section class="menu" id="menu"{pedido}><h2>Menú</h2>'
            + ('<p class="pide-tip">🛒 Toca <b>+</b> en lo que quieras y te armamos el pedido para mandarlo por WhatsApp.</p>' if pedido else "") + f'{secc}'
            + (f'<p class="menu-nota">{E(b.get("menu_nota") or "Precios que nos pasó el negocio; pueden cambiar.")}</p>' if secc else "")
            + (f'<a class="menu-pdf" href="{r}{E(b["menu_pdf"])}" target="_blank" rel="noopener">📄 Ver el menú completo en PDF</a>' if b.get("menu_pdf") else "")
            + (f'<h3>Foto del menú</h3><div class="menu-fotos">{fotos}</div>' if fotos else "") + "</section>")


def ld_negocio(b):
    c = CAT[b["cat"]]
    tipo = TIPO_LD.get(b["cat"], "FoodEstablishment" if c["grupo"] == "comer" else "Store")
    x = {"@context": "https://schema.org", "@type": tipo, "name": b["nombre"], "url": f'{BASE}/negocio/{b["slug"]}/',
         "address": {"@type": "PostalAddress", "streetAddress": b.get("dir") or None, "addressLocality": "Juchipila",
                     "addressRegion": "Zacatecas", "addressCountry": "MX"}}
    if b["tel"]:
        x["telephone"] = f'+52 {fmt(b["tel"])}'
    if b.get("lat"):
        x["geo"] = {"@type": "GeoCoordinates", "latitude": b["lat"], "longitude": b["lng"]}
    if c["grupo"] == "comer":
        x["servesCuisine"] = "Mexicana"
    if b.get("horario"):
        x["description"] = f'Horario: {b["horario"]}'
    if b.get("menu"):
        x["hasMenu"] = {"@type": "Menu", "url": f'{BASE}/negocio/{b["slug"]}/#menu', "hasMenuSection": [
            {"@type": "MenuSection", "name": s.get("seccion") or "Menú", "hasMenuItem": [
                {"@type": "MenuItem", "name": i["n"], **({"description": i["d"]} if i.get("d") else {}),
                 "offers": {"@type": "Offer", "price": i["p"], "priceCurrency": "MXN"}} for i in s["items"] if i.get("p")]}
            for s in b["menu"]]}
    x["address"] = {k: v for k, v in x["address"].items() if v}
    if b.get("n_res"):
        x["aggregateRating"] = {"@type": "AggregateRating", "ratingValue": b["calif"], "reviewCount": b["n_res"], "bestRating": 5, "worstRating": 1}
        img = ([f'{BASE}/{b["foto"]}'] if b.get("foto") else []) + [f'{BASE}/{f}' for r in b["resenas"] for f in r.get("fotos", [])][:6] + [f'{BASE}/{f}' for f in b.get("menu_fotos", [])][:2]
        if img:
            x["image"] = img
        x["review"] = [{"@type": "Review", "reviewRating": {"@type": "Rating", "ratingValue": r["estrellas"]},
                        "author": {"@type": "Person", "name": r.get("nombre") or "Vecino de Juchipila"},
                        "datePublished": r.get("fecha", "")[:10], "reviewBody": r.get("texto", "")} for r in b["resenas"][:5]]
    return x


def main():
    global IVER
    IVER = _ver_img()
    if os.path.isdir(SAL):
        for n in os.listdir(SAL):
            if n not in ("assets", "media"):
                p = os.path.join(SAL, n)
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    A = os.path.join(SAL, "assets")
    os.makedirs(A, exist_ok=True)
    for f in ("app.css", "app.js", "mapa3d.js", "og.jpg", "calles_nombres.json", "detalles.json"):
        shutil.copy(os.path.join(AQUI, "web", f), A)
    for f, cambios in (("app.js", [('import("./mapa3d.js")', f'import("./mapa3d.js?v={VER}")'),
                                   ("assets/negocios.json`", f"assets/negocios.json?v={VER}`"),
                                   ("assets/cats/ico/${c.k}.jpg", f"assets/cats/ico/${{c.k}}.jpg?v={IVER}"),
                                   ("assets/cats/${b.cat}.jpg", f"assets/cats/${{b.cat}}.jpg?v={IVER}"),
                                   ("assets/cats/${c.k}.jpg", f"assets/cats/${{c.k}}.jpg?v={IVER}"),
                                   ("assets/cats/${k}.jpg", f"assets/cats/${{k}}.jpg?v={IVER}")]),
                       ("mapa3d.js", [('"calles_nombres.json"', f'"calles_nombres.json?v={VER}"'),
                                      ('"detalles.json"', f'"detalles.json?v={VER}"')])):
        ruta = os.path.join(A, f); t = open(ruta, encoding="utf-8").read()
        for x, y in cambios:
            assert t.count(x) == 1, (f, x); t = t.replace(x, y)
        open(ruta, "w", encoding="utf-8").write(t)
    shutil.copytree(os.path.join(AQUI, "web", "fuentes"), os.path.join(A, "fuentes"), dirs_exist_ok=True)
    shutil.copytree(os.path.join(AQUI, "web", "cats"), os.path.join(A, "cats"), dirs_exist_ok=True)
    tres = os.path.join(AQUI, "..", "nucleo", "atlas3d", "vendor", "three.module.min.js")
    if not os.path.exists(os.path.join(A, "three.module.min.js")):
        shutil.copy(tres, A)
    if not os.path.exists(os.path.join(A, "valle.json")):
        sys.exit("Falta assets/valle.json: corre exportar_valle.py")
    publicos = [{k: b.get(k) for k in ("slug", "nombre", "cat", "tel", "dir", "col", "lat", "lng", "x", "y", "vende", "domicilio",
                                       "horario", "horas", "confirmado", "destacado", "envio", "calif", "n_res", "puntaje", "estado", "foto", "foto_credito", "video", "video_poster", "sucursales", "logo", "marca")}
                | {"menu": bool(b.get("menu") or b.get("menu_fotos")),
                   "platos": " ".join(i["n"] for s in (b.get("menu") or []) for i in s.get("items", []))[:1500]} for b in NEG]
    json.dump(dict(actualizado=D["actualizado"], generado=__import__("datetime").datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"), categorias=D["categorias"], negocios=publicos),
              open(os.path.join(A, "negocios.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    json.dump(DEST, open(os.path.join(A, "destacados.json"), "w", encoding="utf-8"), ensure_ascii=False)
    # menú de cada negocio para «reclama tu negocio» (el formulario se llena solo y el dueño corrige)
    os.makedirs(os.path.join(A, "menus"), exist_ok=True)
    for b in NEG:
        json.dump({"menu": [{"seccion": s_.get("seccion"), "items": [{"n": i["n"], "p": i.get("p")} for i in s_["items"]]} for s_ in b.get("menu", [])],
                   "fotos": b.get("menu_fotos", [])[:2]},                      # 19-dic: miniatura del menú en Antojos
                  open(os.path.join(A, "menus", b["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    urls = []

    # ---------- inicio ----------
    r = "./"
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": CFG["nombre"], "url": f"{BASE}/",
           "potentialAction": {"@type": "SearchAction", "target": f"{BASE}/?q={{q}}", "query-input": "required name=q"}}]
    desc = f"Teléfonos de dónde pedir comida en Juchipila, Zacatecas: gorditas, tacos, birria, pizzas, carnicerías, abarrotes y más. {len(NEG)} lugares; llama o manda WhatsApp con un toque."
    escribir("", cabeza("¿Qué comemos? Juchipila · teléfonos para pedir comida", desc, "", r, dict(raiz=r, pagina="inicio"), ld) + f"""
<div class="telon" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
<main>
<section class="portada">
  <h1 class="entra">¿Qué se te <em>antoja</em>, Juchipila?</h1>
  <p class="sub entra" style="animation-delay:.1s">Los teléfonos de dónde pedir comida y despensa en el pueblo, en un solo lugar. Un toque y llamas o mandas WhatsApp.</p>
  <form class="busca entra" role="search" style="animation-delay:.2s"><span aria-hidden="true">🔎</span><input id="q" type="search" placeholder="¿Gorditas? ¿Pizza? ¿Carne?" aria-label="¿Qué se te antoja?"></form>
  <div class="cifras entra" style="animation-delay:.3s">{f'<span class="cifra"><b>{len(NEG)}</b>lugares con teléfono</span><span class="cifra"><b>{sum(1 for b in NEG if b.get("domicilio") is True)}</b>🛵 a domicilio</span><span class="cifra"><b>{sum(1 for b in NEG if b.get("menu"))}</b>con menú y precios</span>' if NEG else f'<a class="cifra estreno" href="{r}agrega-tu-negocio/"><b>🆕 Recién abierto</b>sé de los primeros: agrega tu negocio gratis</a>'}</div>
  {f'<a class="ir-lista entra" href="#lista-sec" style="animation-delay:.35s">Ver los {len(NEG)} lugares <span aria-hidden="true">↓</span></a><button class="ir-reels entra" type="button" data-reels="portada" style="animation-delay:.4s"><span class="play">▶</span>Antojos: desliza y antójate</button>' if NEG else ''}
</section>
{bloque_lista(r, NEG, "Todos los lugares", f"{len(NEG)} lugares · {CON_TEL} con teléfono")}
<section class="sec" aria-label="Destacados"><div class="sec-tit"><h2>Destacados</h2><a href="{r}anunciate/">¿Quieres salir aquí?</a></div>
  <div class="ruleta" id="ruleta"></div><div class="puntos" id="ruleta-puntos"></div></section>
<section class="sec suerte" id="suerte" aria-label="Ruleta: ¿qué comemos hoy?" {'' if CON_TEL >= 3 else 'hidden'}>
  <div class="suerte-caja">
    <div class="suerte-txt"><h2>¿No sabes qué comer?</h2><p>Gira la ruleta y que el pueblo decida por ti.</p>
      <button id="girar" class="bt-girar" type="button">🎲 Girar la ruleta</button></div>
    <div class="rueda-caja"><canvas id="rueda" width="600" height="600" aria-hidden="true"></canvas><div class="rueda-flecha"></div><div class="rueda-centro">🍽️</div></div>
  </div>
  <div class="suerte-res" id="suerte-res" aria-live="polite"></div>
</section>
<section class="sec" aria-label="Categorías"><div class="sec-tit"><h2>¿Qué buscas?</h2>{interruptor_dom()}</div>{bloque_cats(r)}</section>
{bloque_mapa(r, f'<b>{len(NEG)}</b> lugares para comprar comida' if NEG else 'Los pines aparecen conforme se dan de alta los negocios')}
{bloque_alta(r)}
{bloque_pronto(r)}
</main>""" + pie(r))
    urls.append(("", "1.0"))

    # ---------- categorías ----------
    r = "../"
    for c in D["categorias"]:
        lista = [b for b in NEG if b["cat"] == c["k"]]
        tit = f'{c["n"]} en Juchipila: teléfonos y a domicilio'
        desc = f'{c["seo"]}: {c["total"]} lugares, {c["con_tel"]} con teléfono para pedir. Llama o manda WhatsApp con un toque.'
        ld = [{"@context": "https://schema.org", "@type": "ItemList", "name": f'{c["n"]} en Juchipila',
               "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f'{BASE}/negocio/{b["slug"]}/', "name": b["nombre"]}
                                   for i, b in enumerate(orden(lista)[:50])]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE}/"},
                  {"@type": "ListItem", "position": 2, "name": c["n"], "item": f'{BASE}/{c["slug"]}/'}]}]
        escribir(c["slug"], cabeza(tit, desc, f'{c["slug"]}/', r, dict(raiz=r, pagina="categoria", cat=c["k"]), ld, indexar=bool(c["total"])) + f"""
<main>
<section class="portada">
  <p class="migas"><a href="{r}">Inicio</a> › {E(c["n"])}</p>
  <h1 class="entra">{c["e"]} {E(c["n"])} <em>en Juchipila</em></h1>
  <p class="sub entra">{f'{E(c["seo"])}. {c["total"]} lugares, {c["con_tel"]} con teléfono para pedir. ¿Falta alguno? <a href="{r}agrega-tu-negocio/">Agrégalo gratis</a>.' if c["total"] else f'Todavía no hay {E(c["n"].split(",")[0].lower())} en el directorio: acaba de abrir. ¿Vendes o conoces uno? <a href="{r}agrega-tu-negocio/">Agrégalo gratis</a> y sale aquí.'}</p>
  <form class="busca entra" role="search"><span aria-hidden="true">🔎</span><input id="q" type="search" placeholder="Busca por nombre o calle" aria-label="Buscar"></form>
</section>
{bloque_lista(r, lista, f'{c["e"]} {c["n"]}', f'{len(lista)} lugares · {c["con_tel"]} con teléfono')}
{bloque_mapa(r, f'<b>{c["total"]}</b> {E(c["n"].lower())} en el mapa')}
<section class="sec" aria-label="Otras categorías"><div class="sec-tit"><h2>Otras categorías</h2></div>{bloque_cats(r)}</section>
{bloque_alta(r)}
</main>""" + pie(r))
        if c["total"]:
            urls.append((f'{c["slug"]}/', "0.9"))

    # ---------- negocios ----------
    r = "../../"
    for b in NEG:
        c = CAT[b["cat"]]
        tel_txt = f'Tel. {fmt(b["tel"])}' if b["tel"] else "Teléfono pendiente"
        tit = f'{b["nombre"]} · {c["n"].split(",")[0]} en Juchipila'
        desc = f'{b["nombre"]}, {c["n"].lower()} en Juchipila, Zacatecas. {tel_txt}' + (f', {b["dir"]}' if b.get("dir") else "") + \
               (". Servicio a domicilio." if b.get("domicilio") is True else ".")
        filas = [("Qué es", f'{c["e"]} {c["n"]}'), ("Vende", b.get("vende")), ("Teléfono", fmt(b["tel"]) if b["tel"] else "Aún no lo tenemos"),
                 ("Dirección", ", ".join(x for x in (b.get("dir"), b.get("col"), "Juchipila, Zac.") if x)) if not b.get("sucursales") else
                 ("Sucursales", " · ".join(f'{su["n"]}: {su["dir"]}' for su in b["sucursales"])),
                 ("A domicilio", {True: "🛵 Sí", False: "No, solo para recoger"}.get(b.get("domicilio"), "Sin confirmar")),
                 ("Envío", ("Gratis" if b.get("envio") == "gratis" else str(b["envio"]).replace("desde ", "Desde $") + " según tu colonia" if str(b.get("envio", "")).startswith("desde") else f'${b["envio"]}' if b.get("envio") else "Pregunta al pedir")
                  if b.get("domicilio") is True else None),
                 ("Horario", b.get("horario") or "Sin confirmar")] + ([("Página", b["web"].split("//")[-1].strip("/"))] if b.get("web") else [])
        dl = "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in filas if v)
        menu = seccion_menu(b, r) + (f'<section class="duenio"><div class="e">🏪</div><div><b>¿Es tu negocio?</b>'
                                     f'<small>Reclámalo y edita tus datos: precios, menú, horario y envío. Lo revisamos en persona antes de publicarlo.</small></div>'
                                     f'<a class="bt reclama" href="{r}agrega-tu-negocio/?editar={b["slug"]}">Reclamar y editar</a></section>')
        otros = [x for x in orden([x for x in NEG if x["cat"] == b["cat"] and x is not b])][:6]
        sin_conf = "" if b.get("confirmado") else '<p class="aviso">' + ({"edson": "Datos tomados de su ficha pública de Google Maps", "comentario": "Datos que nos dejó el negocio y de sus páginas públicas"}.get(b.get("fuente"), "Dato tomado del directorio del INEGI")) + ': puede haber cambiado. ¿Es tu negocio? <a href="' + \
                   f'{r}agrega-tu-negocio/?de={b["slug"]}">Confírmalo gratis</a>' + ('.</p>' if b.get("menu") and b.get("horario") else ' y le ponemos horario, menú y servicio a domicilio.</p>')
        ir_menu = '<a class="bt ver ir-menu" href="#menu">🛒 Ver menú y pedir</a>' if b.get("menu") else ""
        acc = (f'<div class="acc"><a class="bt llama" href="tel:+52{b["tel"]}">📞 Llamar</a><a class="bt wa" href="https://wa.me/52{b["tel"]}?text='
               + urllib.parse.quote("Hola, los encontré en ¿Qué comemos? Juchipila. ¿Me toman un pedido?")
               + f'" target="_blank" rel="noopener">WhatsApp</a>{"<span class=salto></span>" + ir_menu if ir_menu else ""}</div>') if b["tel"] else \
              f'<div class="acc"><a class="bt falta" href="{r}agrega-tu-negocio/?de={b["slug"]}">¿Tienes su teléfono? Pásalo</a></div>'
        ld = [ld_negocio(b), {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Inicio", "item": f"{BASE}/"},
            {"@type": "ListItem", "position": 2, "name": c["n"], "item": f'{BASE}/{c["slug"]}/'},
            {"@type": "ListItem", "position": 3, "name": b["nombre"], "item": f'{BASE}/negocio/{b["slug"]}/'}]}]
        indexar = bool(b["tel"] or b.get("confirmado"))
        escribir(f'negocio/{b["slug"]}', cabeza(tit, desc, f'negocio/{b["slug"]}/', r, dict(raiz=r, pagina="negocio", slug=b["slug"]), ld, indexar) + f"""
<main class="ficha marca" style="{estilo_marca(b, c)}">
  <p class="migas"><a href="{r}">Inicio</a> › <a href="{r}{c["slug"]}/">{E(c["n"])}</a></p>
  {portada(b, c, r)}
  {acc}
  {sin_conf}
  <dl class="datos">{dl}</dl>
  {menu}
  {opiniones(b)}
  <div class="mapa-caja mini-mapa" id="mapa"><div class="mapa-cubre" id="mapa-cubre">Cargando el mapa…</div>
    <div class="mapa-zoom"><button id="zoom-mas" aria-label="Acercar">+</button><button id="zoom-menos" aria-label="Alejar">−</button></div></div>
  {llegar(b)}
  <p class="aviso">¿Es tu negocio? <a href="{r}anunciate/">Haz que salga primero</a> con video, menú digital y flyers.</p>
  <h2 class="seccion" style="font-family:var(--titulo);font-size:22px;margin:22px 2px 10px">Más {E(c["n"].lower())}</h2>
  <div class="lista">{"".join(tarjeta(x, r, i) for i, x in enumerate(otros))}</div>
</main>""" + pie(r))
        if indexar:
            urls.append((f'negocio/{b["slug"]}/', "0.7"))

    # ---------- agrega tu negocio ----------
    r = "../"
    escribir("agrega-tu-negocio", cabeza("Agrega tu negocio gratis · ¿Qué comemos? Juchipila",
             "Da de alta gratis tu negocio de comida, despensa o servicio a domicilio en Juchipila. Sin cuentas: llenas un mini formulario y lo revisamos.",
             "agrega-tu-negocio/", r, dict(raiz=r, pagina="alta")) + f"<main>{bloque_alta(r)}</main>" + pie(r))
    urls.append(("agrega-tu-negocio/", "0.8"))

    # ---------- anúnciate ----------
    escribir("anunciate", cabeza("Anuncia tu negocio en Juchipila · ¿Qué comemos?",
             "Haz que tu negocio salga en los primeros lugares de ¿Qué comemos? Juchipila: video publicitario, menú digital, flyers y la ruleta de destacados.",
             "anunciate/", r, dict(raiz=r, pagina="anunciate")) + f"""
<main class="ficha" style="max-width:900px">
  <p class="migas"><a href="{r}">Inicio</a> › Anúnciate</p>
  <h1 class="entra">Que tu negocio <em style="font-style:normal;color:var(--chile)">salga primero</em></h1>
  <p class="det" style="font-size:17px;margin-top:8px">Cuando alguien del pueblo busca qué comer, tu negocio aparece arriba, con video y menú.</p>
  <div class="paquetes">
    <div class="paq"><h3>Directorio</h3><p class="precio">Gratis</p><ul>
      <li>Tu ficha con teléfono, WhatsApp y mapa</li><li>Tu pin en el mapa 3D de Juchipila</li><li>Horario y servicio a domicilio</li><li>Te encuentran en Google por lo que vendes</li></ul>
      <p style="margin-top:12px"><a href="{r}agrega-tu-negocio/">Darme de alta gratis →</a></p></div>
    <div class="paq top"><h3>Destacado</h3><p class="precio">Precio de lanzamiento: pregúntanos</p><ul>
      <li>Primeros lugares en tu categoría y en las búsquedas</li><li>Sello ★ Destacado</li><li>Tu video en la ruleta de la portada</li>
      <li>Te hacemos el video publicitario con tus fotos y tu estilo (también para tu Facebook)</li><li>Menú digital en tu ficha</li><li>Flyers para imprimir y para WhatsApp</li></ul></div>
  </div>
  <div class="alta"><h2>Quiero <span>destacar</span></h2><p class="sub">Déjanos tus datos y te contamos el paquete. Sin compromiso.</p>{formulario(r, "destacar")}</div>
</main>""" + pie(r))
    urls.append(("anunciate/", "0.5"))

    # ---------- aviso de privacidad (con créditos de las fotos de categoría) ----------
    def creditos_fotos():
        ruta = os.path.join(AQUI, "fuente", "fotos_cat", "commons", "creditos.json")
        if not os.path.exists(ruta): return ""
        cr = json.load(open(ruta, encoding="utf-8")); nom = {k: c["n"] for k, c in CAT.items()}
        return "".join(f'<li><b>{html.escape(nom.get(k, k))}:</b> «{html.escape(c["titulo"])}», de {html.escape(c["autor"])}, '
                       f'<a href="{html.escape(c["pagina"])}" rel="nofollow noopener" target="_blank">{html.escape(c["licencia"])}</a> (recortada).</li>'
                       for k, c in sorted(cr.items(), key=lambda x: nom.get(x[0], x[0])))
    r = "../"
    escribir("privacidad", cabeza("Aviso de privacidad · ¿Qué comemos? Juchipila", "Qué datos guarda ¿Qué comemos? Juchipila y para qué.",
                                  "privacidad/", r, dict(raiz=r, pagina="privacidad"), [], False) + f"""
<main class="ficha texto-legal">
  <h1>Aviso de privacidad</h1>
  <p><b>¿Qué comemos? Juchipila</b> es un directorio local. Esto es lo que guardamos y para qué:</p>
  <h2>Si das de alta un negocio</h2>
  <p>Nombre del negocio, qué vende, dirección, teléfono, horario, servicio a domicilio, costo de envío, menú y sus fotos, y el nombre de
  contacto si lo pones. Se usan para publicarlo en el directorio después de revisarlo y para contactarte si falta algo. Para corregir o
  quitar tus datos, <a href="{r}agrega-tu-negocio/">escríbenos aquí</a>.</p>
  <h2>Si dejas una opinión, fotos o un reporte</h2>
  <p>Las estrellas, tu comentario, tus fotos y el nombre que quieras poner (puede ser ninguno). Se publican al momento y las
  revisamos después: las que no tengan que ver con el negocio, ofendan o muestren a personas se quitan.</p>
  <h2>Estadísticas de uso</h2>
  <p>Contamos visitas y qué se usa (búsquedas, categorías, negocios abiertos, clics en llamar, WhatsApp o «cómo llegar») para mejorar el
  directorio y decirle a cada negocio cuánta gente lo busca. <b>No usamos cookies ni servicios de terceros</b>: tu teléfono guarda un
  número al azar para no contarte dos veces, y del servidor solo guardamos una huella que cambia cada día, nunca tu IP. No vendemos
  ni compartimos estos datos con nadie.</p>
  <h2 id="borrar-datos">Cómo pedir que borremos tus datos</h2>
  <p>En <b>¿Qué comemos? Juchipila</b> (la página y la app de Android) no hay cuentas ni contraseñas. Para pedir que se borre lo que
  dejaste:</p>
  <ol>
    <li><b>Una opinión o sus fotos:</b> abre la ficha del negocio donde la dejaste, toca <b>«🚩 Reportar un problema»</b>, elige
    <b>«Otro»</b> y escribe «Borrar mi opinión» con el nombre que pusiste y la fecha aproximada.</li>
    <li><b>Los datos de tu negocio:</b> entra a <a href="{r}agrega-tu-negocio/">Agrega tu negocio</a>, escribe el nombre del negocio y
    en «¿Qué vendes?» pon «Quitar mi negocio» (o lo que quieras corregir), o usa «Reportar un problema» en su ficha.</li>
    <li><b>Estadísticas de uso:</b> no están ligadas a tu nombre ni a tu teléfono. Para borrar el número al azar que guarda tu
    teléfono, borra los datos de la app (Ajustes → Apps → ¿Qué comemos? → Almacenamiento → Borrar datos) o desinstálala.</li>
  </ol>
  <p>Lo borramos en un plazo máximo de <b>30 días</b>: la opinión, sus fotos y el nombre, o la ficha completa del negocio con su menú y
  fotos. No guardamos copias. Las estadísticas de uso no identifican a nadie (no hay forma de saber cuáles son tuyas) y solo se guardan como conteos.</p>
  <h2 id="creditos">Créditos de las fotos</h2>
  <p>Las fotos de cada negocio son suyas (de su ficha de Google Maps, su página o su Facebook). Las fotos de las categorías que dicen
  «Foto ilustrativa» son fotos reales de Wikimedia Commons, usadas con su licencia libre:</p>
  <ul class="creditos">{creditos_fotos()}</ul>
</main>""" + pie(r))

    # ---------- alta.php, .htaccess, robots, sitemap ----------
    php = open(os.path.join(AQUI, "web", "alta.php"), encoding="utf-8").read().replace("__CORREO__", CFG.get("correo_avisos", ""))
    escribir("alta.php", php)
    shutil.copy(os.path.join(AQUI, "web", "opinar.php"), os.path.join(SAL, "opinar.php"))
    shutil.copy(os.path.join(AQUI, "web", "opiniones.php"), os.path.join(SAL, "opiniones.php"))
    shutil.copy(os.path.join(AQUI, "web", "evento.php"), os.path.join(SAL, "evento.php"))
    if os.path.isdir(os.path.join(AQUI, "fotos")):
        shutil.copytree(os.path.join(AQUI, "fotos"), os.path.join(SAL, "fotos"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(AQUI, "videos")):         # videos de los reels (18-dic)
        shutil.copytree(os.path.join(AQUI, "videos"), os.path.join(SAL, "videos"), dirs_exist_ok=True)
    if os.path.isdir(os.path.join(AQUI, "menus")):
        shutil.copytree(os.path.join(AQUI, "menus"), os.path.join(SAL, "menus"), dirs_exist_ok=True)
    os.makedirs(os.path.join(SAL, "privado"), exist_ok=True)
    open(os.path.join(SAL, "privado", ".htaccess"), "w").write("Require all denied\nDeny from all\n")
    open(os.path.join(SAL, ".htaccess"), "w").write(
        "Options -Indexes\nDirectoryIndex index.html\nAddDefaultCharset utf-8\n"
        "<IfModule mod_deflate.c>\nAddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml\n</IfModule>\n"
        "<IfModule mod_expires.c>\nExpiresActive On\nExpiresByType text/css \"access plus 7 days\"\nExpiresByType application/javascript \"access plus 7 days\"\n"
        "ExpiresByType image/jpeg \"access plus 30 days\"\nExpiresByType video/mp4 \"access plus 30 days\"\n</IfModule>\n"
        "<IfModule mod_headers.c>\n<FilesMatch \"\\.(html|json)$\">\nHeader set Cache-Control \"no-cache\"\n</FilesMatch>\n</IfModule>\n<IfModule mod_headers.c>\n<FilesMatch \"\\.(jpg|jpeg|png|webp)$\">\nHeader set Access-Control-Allow-Origin \"*\"\n</FilesMatch>\n</IfModule>\n" + redireccion())  # 19-dic: fotos con CORS (referencias para Flow)
    print("huellas de fotos en", huellas(SAL), "archivos")
    escribir("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /privado/\nSitemap: {BASE}/sitemap.xml\n")
    escribir("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{BASE}/{u}</loc><lastmod>{D['actualizado']}</lastmod><priority>{p}</priority></url>\n" for u, p in urls) + "</urlset>\n")
    print(f"sitio/ listo: {len(urls)} páginas en el sitemap, {len(NEG)} fichas de negocio, base {BASE}")


if __name__ == "__main__":
    main()
