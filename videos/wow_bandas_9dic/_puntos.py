# -*- coding: utf-8 -*-
"""PUNTOS de los mapas 2D de «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (2-dic-2026). Regla R44: mapa ORIGINAL + ícono en cada punto.
- Baja los mapas de zona que faltaban (Ventormenta, Orgrimmar, Tanaris, Pantano de las Penas, Humedales) igual que _mapas.py
  (zamimg classicplus/maps/eses/original/<zona>.jpg = mapa de Forever con rótulos en español) → mapas/<nombre>.jpg; fuente en
  mapas/_fuentes_puntos.txt (no toca _mapas.py ni _fuentes.txt).
- Coordenadas (fuente de cada punto en «fuente»):
    TT  = coordenadas del PNJ en su tooltip de Wowhead Forever (nether.wowhead.com/forever/tooltip/npc/<id>, campo map.coords: % de la
          zona = % de la imagen del mapa de zona). Patrullas (Rexxar, Somnus): «patrulla» = los puntos del tooltip, submuestreados.
    INV = videos/_investigacion_wow_bandas_9dic_2.md (guía de Wowhead Forever 35334 / Warcraft Tavern).
    WM  = pin o rótulo del mapa mundial de Wowhead Forever (_pins.json / campo places de nether.wowhead.com/forever/data/world-map):
          lienzo → % de la zona con el rect de la zona (places kind=zone) → % de la imagen. En las CAPITALES el rect del lienzo NO es el
          marco del mapa de la ciudad (Bolvar daba 81.6, 54.1 contra 80.0, 38.6 del tooltip): ahí solo TT/INV.
          VENTORMENTA: el dibujo de zamimg 1519 es el clásico y las coordenadas de Forever usan otro marco → TT de Wowhead CLASSIC.
- Mapas de teselas del KIT ATLAS 3D (norte_kalimdor, reinos_sur, mundo_ruta, hyjal_3d, marjal_3d): lienzo → % del recorte (mapas/_rects.json).
x, y = % de la imagen (lo que piden P(x, y, rótulo, sub, foto) de mg_wow_estilos y mapa() de efectos.py); px = píxel en la imagen.
icono = slug de pegatinas/ (o caras/ si existe: Fc()).
    python _puntos.py        → mapas/_puntos.json + previews/_puntos_check_N.jpg (MIRARLAS)"""
import io
import json
import os
import urllib.request

from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.join(D, "mapas")
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones)"}
NUEVOS = {"ventormenta": 1519, "orgrimmar": 1637, "tanaris": 440, "pantano_penas": 8, "humedales": 11}
# rect de zona en el lienzo del mapa mundial de Wowhead Forever (places kind=zone, leído el 2-dic)
ZR = {"hyjal": [[17270, 10332], [20604, 12554]], "cuna_invierno": [[16688, 8192], [23504, 12736]],
      "azshara": [[19530, 11256], [24398, 14502]], "marjal": [[17320, 18336], [22360, 21696]],
      "desolace": [[12320, 15950], [16636, 18828]], "tanaris": [[16594, 22024], [23218, 26440]],
      "estepas": [[37632, 21086], [40444, 22960]], "crestagrana": [[38990, 22568], [41074, 23958]],
      "inhospitas": [[39372, 19990], [41760, 21582]], "peste_oeste": [[36976, 11104], [41104, 13856]],
      "pantano_penas": [[39510, 23572], [41712, 25040]], "humedales": [[37750, 16398], [41720, 19044]]}
PINS = json.load(open(os.path.join(D, "_pins.json"), encoding="utf-8"))
RECTS = json.load(open(os.path.join(MAP, "_rects.json"), encoding="utf-8"))
# patrullas: TODOS los puntos del tooltip del PNJ (se leen al correr; ordenados de norte a sur, submuestreados a ≤ 30)
def patrulla(npc):
    d = json.loads(get(f"https://nether.wowhead.com/forever/tooltip/npc/{npc}?locale=0"))
    pts = sorted([p for v in d["map"]["coords"].values() for p in v], key=lambda p: (p[1], p[0]))
    paso = max(1, len(pts) // 30)
    return pts[::paso]


def wm_a_zona(clave, zona):
    """pin/lugar del lienzo → % de la zona."""
    x, y = PINS[clave][:2] if isinstance(clave, str) else clave
    (x0, y0), (x1, y1) = ZR[zona]
    return [round((x - x0) / (x1 - x0) * 100, 1), round((y - y0) / (y1 - y0) * 100, 1)]


def zona_a_lienzo(zona, p):
    (x0, y0), (x1, y1) = ZR[zona]
    return [x0 + p[0] / 100 * (x1 - x0), y0 + p[1] / 100 * (y1 - y0)]


def lienzo_a_recorte(mapa, c):
    (x0, y0), (x1, y1) = RECTS[mapa]["rect"]
    return [round((c[0] - x0) / (x1 - x0) * 100, 2), round((c[1] - y0) / (y1 - y0) * 100, 2)]


def P(nombre, xy, icono, fuente, sub=None, ruta=None):
    d = dict(nombre=nombre, x=xy[0], y=xy[1], icono=icono, fuente=fuente)
    if sub:
        d["sub"] = sub
    if ruta:
        d["ruta"] = ruta
    return d


# --- mapas de ZONA: x, y = coordenada de la zona = % de la imagen
ZONAS = {
    "estepas": [
        P("Vigilia de Morgan: Helendis Rivacuerno", [85.6, 69.0], "helendis", "TT npc 9562 / INV", "La amenaza de los dragonantes"),
        P("Mariscal Maxwell", [84.6, 68.8], "maxwell", "TT npc 9560 / INV", "Vigilia de Morgan"),
        P("John Andrajoso", [65.0, 23.6], "john_andrajoso", "TT npc 9563 / INV", "cueva al norte de las Ruinas de Thaurissan"),
    ],
    "crestagrana": [
        P("Magistrado Solomon (Villa del Lago)", [30.0, 44.2], "solomon", "TT npc 344 + WM solomon (30.0, 44.2); el tooltip trae también 24.8, 44.2 (la de INV)"),
    ],
    "ventormenta": [   # el mapa 1519 de zamimg es el DIBUJO CLÁSICO; las coordenadas de Forever (Bolvar 80.0, 38.6) usan otro marco
        #   (Posadera Allison: Forever 60.4, 75.2 / Classic 52.4, 65.6) → aquí van las de Wowhead CLASSIC, que caen en el castillo dibujado
        P("Bolvar Fordragón y Lady Prestor (castillo)", [77.6, 18.6], "bolvar", "TT Classic npc 1748 (77.4-78.0, 18.0-18.8) y 1749; Forever/INV 80.0, 38.6 es otro marco de mapa"),
        P("Escudero Rowe (puertas de la ciudad)", [70.4, 85.6], "rowe", "TT Classic npc 17804 (70.2-70.6, 85.2-86.0); INV 71.2, 89.0; en Forever el tooltip lo pone en Elwynn 32.0, 49.2"),
    ],
    "cuna_invierno": [
        P("Campamento de Los Vigías", [52.8, 40.4], "nelanna", "TT npc 266861 Nelanna y 268606 Thera / INV", "Nelanna Keeneye y Thera Duskwhisper"),
        P("Mazthoril (entrada)", wm_a_zona("mazthoril", "cuna_invierno"), "aruspice", "WM mazthoril"),
        P("Runa de Mazthoril", [52.8, 55.8], "o_fragmento_ojo_dragon", "INV (guía Wowhead Forever)", "te lleva hasta Haleh"),
        P("Haleh", [54.6, 51.2], "haleh", "TT npc 10929 / INV", "El Ojo del Dragón"),
        P("Arúspice", [53.6, 55.8], "aruspice", "TT npc 10664 / INV", "Vuelo Azul"),
        P("Portal a Bastión Faucenegra", [66.6, 84.4], "o_broche_celadores", "INV (Warcraft Tavern): el portal aparece en el mapa de Cuna del Invierno"),
    ],
    "azshara": [
        P("Bastión Faucenegra (entrada)", [38.7, 33.4], "cavernas_tumulo_3", "INV (Warcraft Tavern); WM bastion_faucenegra = " + str(wm_a_zona("bastion_faucenegra", "azshara")),
          "detrás de su último jefe, una puerta a las Cavernas"),
    ],
    "hyjal": [
        P("Entrada de las Cavernas del Túmulo y la Cima Hyjal", wm_a_zona("entrada_bandas_hyjal", "hyjal"), "cavernas_tumulo_1", "WM entrada_bandas_hyjal (pin único de Wowhead para las dos)"),
        P("Cumbre de la Eternidad (Nordrassil)", wm_a_zona("cumbre_eternidad", "hyjal"), "cima_hyjal_1", "WM cumbre_eternidad"),
        P("Bluebell (maestro de vuelo)", wm_a_zona("bluebell", "hyjal"), None, "WM bluebell / INV 55.0, 82.8", "sur de la montaña"),
        P("Fayran Elthas (maestro de vuelo)", wm_a_zona("fayran", "hyjal"), None, "WM fayran / INV 68.6, 44.0", "más al este"),
    ],
    "inhospitas": [
        P("Kargath: Señor de la guerra Dientegore", [5.8, 47.6], "dientegore", "TT npc 9077 / INV", "Sangre y truenos"),
    ],
    "orgrimmar": [
        P("Eitrigg", [34.6, 38.6], "eitrigg", "TT npc 3144 / INV", "La sabiduría de Eitrigg"),
        P("Thrall", [32.0, 37.8], "thrall", "TT npc 4949 / INV", "Lo que trae el viento"),
    ],
    "desolace": [
        P("Rexxar (patrulla)", [54.0, 3.2], "rexxar", "WM rexxar (inicio de la patrulla) + TT npc 10182 (149 puntos, hasta 40, 82)",
          "entre Sierra Espolón y Feralas", ruta="rexxar"),
    ],
    "peste_oeste": [
        P("Myranda la Fada", [50.8, 77.8], "myranda", "TT npc 11872 / INV", "Ilusiones oculares"),
    ],
    "marjal": [
        P("Guarida de Onyxia (entrada)", wm_a_zona((19955.8, 20894.1), "marjal"), "onyxia", "WM places «Onyxia's Lair» (19955.8, 20894.1); ninguna guía publica la coordenada de Forever"),
        P("Brasaliza (su cubil)", [56.8, 87.4], "brasaliza", "TT npc 10321 / INV"),
        P("Isla Theramore", wm_a_zona("theramore", "marjal"), "escudo_alianza", "WM theramore", "la guarida está al sur"),
    ],
    "tanaris": [
        P("Chronalis (Cavernas del Tiempo)", [64.6, 50.6], "chronalis", "TT npc 8197 / INV", "Vuelo Bronce"),
    ],
    "pantano_penas": [
        P("Somnus (patrulla)", [69.0, 65.3], "somnus", "TT npc 12900 (48 puntos de patrulla, sureste)", "Vuelo Verde", ruta="somnus"),
    ],
    "humedales": [
        P("Axtroz (Grim Batol)", [82.4, 48.4], "axtroz", "TT npc 12899 (17 puntos, 80-85, 47-50.6)", "Vuelo Rojo"),
    ],
}
# --- mapas de TESELAS (kit 3D): (zona, punto de zona) → lienzo → % del recorte; o pin directo del lienzo
TESELAS = {
    "norte_kalimdor": [("Entrada por el Monte Hyjal", "entrada_bandas_hyjal", None, "cavernas_tumulo_1"),
                       ("Entrada por Cuna del Invierno (Los Vigías)", None, ("cuna_invierno", [52.8, 40.4]), "nelanna"),
                       ("Entrada por Bastión Faucenegra", "bastion_faucenegra", None, "cavernas_tumulo_3"),
                       ("Cumbre de la Eternidad (Cima Hyjal)", "cumbre_eternidad", None, "cima_hyjal_1"),
                       ("Mazthoril: Haleh", "haleh", None, "haleh")],
    "hyjal_3d": [("Entrada de las bandas", "entrada_bandas_hyjal", None, "cavernas_tumulo_1"),
                 ("Cumbre de la Eternidad", "cumbre_eternidad", None, "cima_hyjal_1"),
                 ("Bluebell", "bluebell", None, None), ("Fayran Elthas", "fayran", None, None)],
    "marjal_3d": [("Guarida de Onyxia", (19955.8, 20894.1), None, "onyxia"), ("Brasaliza", "brasaliza", None, "brasaliza"),
                  ("Theramore", "theramore", None, "escudo_alianza")],
    "reinos_sur": [("Ventormenta: Bolvar", "bolvar", None, "bolvar"), ("Villa del Lago: Solomon", "solomon", None, "solomon"),
                   ("Vigilia de Morgan", "vigilia_morgan", None, "helendis"), ("John Andrajoso", None, ("estepas", [65.0, 23.6]), "john_andrajoso"),
                   ("Montaña Roca Negra", "montana_roca_negra", None, "drakkisath"), ("Kargath: Dientegore", "dientegore", None, "dientegore")],
    "mundo_ruta": [("Kargath", "kargath", None, "dientegore"), ("Montaña Roca Negra", "montana_roca_negra", None, "drakkisath"),
                   ("Orgrimmar", "eitrigg_thrall", None, "thrall"), ("Desolace: Rexxar", "rexxar", None, "rexxar"),
                   ("Peste del Oeste: Myranda", "myranda", None, "myranda"), ("Marjal: Brasaliza", "brasaliza", None, "brasaliza"),
                   ("Mazthoril: Arúspice", "mazthoril", None, "aruspice"), ("Pantano de las Penas: Somnus", None, ("pantano_penas", [69.0, 65.3]), "somnus"),
                   ("Tanaris: Chronalis", None, ("tanaris", [64.6, 50.6]), "chronalis"), ("Grim Batol: Axtroz", None, ("humedales", [82.4, 48.4]), "axtroz"),
                   ("Ventormenta", "bolvar", None, "bolvar"), ("Guarida de Onyxia", "guarida_onyxia", None, "onyxia"),
                   ("Cavernas y Cima Hyjal", "entrada_bandas_hyjal", None, "cavernas_tumulo_1")],
}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def bajar_mapas():
    lineas = []
    for n, z in NUEVOS.items():
        dst = os.path.join(MAP, n + ".jpg")
        if not os.path.isfile(dst):
            im = Image.open(io.BytesIO(get(f"https://wow.zamimg.com/images/wow/classicplus/maps/eses/original/{z}.jpg"))).convert("RGB")
            im = im.resize((1024, round(1024 * im.height / im.width)), Image.LANCZOS)
            im.save(dst, quality=92)
        im = Image.open(dst)
        lineas.append(f"{n}.jpg  zamimg classicplus/maps/eses/original/{z}.jpg (Forever) {im.size[0]}x{im.size[1]}")
    open(os.path.join(MAP, "_fuentes_puntos.txt"), "w", encoding="utf-8").write("\n".join(lineas) + "\n")


def main():
    bajar_mapas()
    out = {}
    for mapa, pts in ZONAS.items():
        W, H = Image.open(os.path.join(MAP, mapa + ".jpg")).size
        for p in pts:
            p["px"] = [round(p["x"] / 100 * W), round(p["y"] / 100 * H)]
            if p.get("ruta"):
                p["patrulla"] = patrulla({"rexxar": 10182, "somnus": 12900}[p.pop("ruta")])
        out[mapa] = dict(mapa=f"mapas/{mapa}.jpg", tipo="zona", tam=[W, H], puntos=pts)
    for mapa, pts in TESELAS.items():
        W, H = RECTS[mapa]["tam"]
        lista = []
        for nombre, pin, zp, ico in pts:
            if zp:
                c, fu = zona_a_lienzo(*zp), f"zona {zp[0]} {zp[1]} → lienzo"
            elif isinstance(pin, tuple):
                c, fu = list(pin), "WM places"
            else:
                c, fu = PINS[pin][:2], f"WM {pin}"
            xy = lienzo_a_recorte(mapa, c)
            lista.append(dict(nombre=nombre, x=xy[0], y=xy[1], icono=ico, fuente=fu, lienzo=[round(c[0], 1), round(c[1], 1)],
                              px=[round(xy[0] / 100 * W), round(xy[1] / 100 * H)]))
        out[mapa] = dict(mapa=f"mapas/{mapa}.jpg", tipo="teselas (kit 3D)", tam=[W, H], rect=RECTS[mapa]["rect"], puntos=lista)
    nota = ("x, y = % de la imagen (P(x, y, rótulo, sub, foto) del kit); px = píxel; icono = slug de pegatinas/ (Fc() usa caras/ si existe); "
            "patrulla = puntos REALES de la patrulla del tooltip (% de la imagen, norte→sur; no es un trazo ordenado). Fuentes en _puntos.py.")
    json.dump(dict(_nota=nota, **out), open(os.path.join(MAP, "_puntos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    hojas(out)


def hojas(out):
    F = ImageFont.truetype("arialbd.ttf", 15)
    tiles = []
    for mapa, m in out.items():
        im = Image.open(os.path.join(D, m["mapa"])).convert("RGB")
        im.thumbnail((800, 450))
        k = im.width / m["tam"][0]
        d = ImageDraw.Draw(im)
        for p in m["puntos"]:
            x, y = p["px"][0] * k, p["px"][1] * k
            for a, b in p.get("patrulla", []):
                d.ellipse((a / 100 * im.width - 2, b / 100 * im.height - 2, a / 100 * im.width + 2, b / 100 * im.height + 2), fill=(255, 60, 60))
            ico = p.get("icono")
            r = None
            for c in ("caras", "pegatinas"):
                f = os.path.join(D, c, f"{ico}.png") if ico else ""
                if f and os.path.isfile(f):
                    r = Image.open(f).convert("RGBA")
                    break
            if r:
                r.thumbnail((44, 44))
                im.paste(r, (int(x - r.width / 2), int(y - r.height - 8)), r)
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 220, 0), outline=(0, 0, 0), width=2)
            d.text((x + 8, y - 2), p["nombre"][:34], fill=(255, 255, 255), font=F, stroke_width=2, stroke_fill=(0, 0, 0))
        d.text((6, 4), mapa, fill=(255, 220, 80), font=F, stroke_width=2, stroke_fill=(0, 0, 0))
        tiles.append(im)
    for n in range(0, len(tiles), 4):
        lote = tiles[n:n + 4]
        h = Image.new("RGB", (1610, 920), (30, 30, 30))
        for i, t in enumerate(lote):
            h.paste(t, ((i % 2) * 805, (i // 2) * 460))
        h.save(os.path.join(D, "previews", f"_puntos_check_{n // 4 + 1}.jpg"), quality=82)
    print(len(tiles), "mapas")


if __name__ == "__main__":
    main()
