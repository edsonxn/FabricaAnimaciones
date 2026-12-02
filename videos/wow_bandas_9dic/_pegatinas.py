# -*- coding: utf-8 -*-
"""Pegatinas de «Las 3 BANDAS de WoW Forever que abren el 9 de DIC» (2-dic-2026; adaptado de wow_ajustes_macros y
wow_ruta_profesiones/_pegatinas.py). Una por cosa que NOMBRA la voz (guion.py); identidad = id de Wowhead o archivo concreto de la wiki.
- PNJ = MODELO 3D del juego (webthumb de Wowhead, fondo transparente, 300 px → ×2):
    · classicplus = el PNJ tal como está en WoW Forever. displayId: pin del mapa mundial de Wowhead Forever
      (nether.wowhead.com/forever/data/world-map, campo «model») o la página www.wowhead.com/forever/npc=<id> (_modelos.py → _modelos.json).
    · live = Wowhead retail, SOLO para personajes de lore que no existen en Forever (Illidan, Maiev, Alamuerte, Archimonde,
      Nazgrim, Nozdormu): su modelo del juego actual.
  Caras (regla R44): _caras.py → caras/<slug>.png (recorte desde arriba).
- o_<slug> = ÍCONO de objeto con su TOOLTIP real de Wowhead FOREVER (nether.wowhead.com/forever/tooltip/item/<id>; locale=0 inglés,
  locale=11 es-MX = el nombre que dice la voz) → wow.zamimg.com/images/wow/icons/large/<icon>.jpg (56 px → 320). Ids de
  videos/_investigacion_wow_bandas_9dic_2.md y del buscador de Wowhead Forever. _wowhead_ids.py → _wowhead_ids.json (tooltips).
- logro_* = TOOLTIP REAL del logro (es-MX, nether.wowhead.com/forever/tooltip/achievement/<id>?locale=11) pintado con el CSS de
  nucleo/apoyos.py (apoyos no admite logros) + o_logro_* = su ícono.
- Escudos y lugares: ARCHIVO CONCRETO de warcraft.wiki.gg (logos oficiales; capturas oficiales de Forever «Raid_*» de la galería de prensa
  subida el 12-sep-2026; pantalla de carga de Classic). Nada de Hearthstone, TCG, cómic, fan art ni IA.
python _pegatinas.py [slug…] → pegatinas/<slug>.png (≤ 900 px) + pantallas/<slug>.jpg (1920, si el original es ≥ 1000)
NO toca los com_*.png (tarjetas de comentarios: `fab.py yt comentario`)."""
import io
import json
import os
import shutil
import sys
import urllib.parse
import urllib.request

from PIL import Image

D = os.path.dirname(os.path.abspath(__file__))
PEG, PAN = os.path.join(D, "pegatinas"), os.path.join(D, "pantallas")
for c in (PEG, PAN, os.path.join(D, "previews")):
    os.makedirs(c, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones)"}
WIKI_API = "https://warcraft.wiki.gg/api.php"
PRENSA = "Blizzard, capturas oficiales de Forever (galería de prensa de WoW Forever, warcraft.wiki.gg 12-sep-2026)"
MOD = json.load(open(os.path.join(D, "_modelos.json"), encoding="utf-8"))

# slug: (displayId, versión de webthumb, identidad, escena(s))
#   displayId "m:<slug>" = sale de _modelos.json (página del PNJ en Wowhead); número = pin del mapa mundial de Wowhead Forever (2-dic)
MODELOS = {
    # --- lore de las Cavernas y de la Cima (no existen en Forever salvo Malfurion)
    "illidan": ("m:illidan", "live", "Illidan Stormrage (npc 22917, jefe del Templo Oscuro): modelo del juego (retail)", "t_lore intro"),
    "malfurion": ("m:malfurion", "classicplus", "Malfurion Stormrage (npc 15362 de Forever/Classic, el del Templo Sumergido)", "t_lore"),
    "maiev": ("m:maiev", "live", "Maiev Shadowsong / Maiev Cantosombrío (npc 23197, Templo Oscuro): modelo del juego (retail)", "t_lore"),
    "archimonde": ("m:archimonde", "live", "Archimonde (npc 17968, Cima Hyjal de Burning Crusade): modelo del juego (retail)", "h_lore"),
    # --- Onyxia y la corte
    "lady_prestor": ("m:lady_prestor", "classicplus", "Lady Katrana Prestor (npc 1749), forma humana, Castillo de Ventormenta en Forever", "o_prestor o_alianza1 o_alianza2"),
    "alamuerte": ("m:alamuerte_2", "live", "Deathwing / Alamuerte (npc 56173, La locura de Alamuerte, Alma de Dragón): modelo del juego (retail); la forma humanoide (npc 46471) no se reconoce", "o_prestor"),
    "bolvar": (5566, "classicplus", "Alto señor Bolvar Fordragón (npc 1748), Castillo de Ventormenta en Forever", "o_prestor o_alianza1"),
    # --- cadena de la Alianza
    "helendis": (8694, "classicplus", "Helendis Rivacuerno / Helendis Riverhorn (npc 9562), Vigilia de Morgan", "o_alianza1"),
    "solomon": (1753, "classicplus", "Magistrado Solomon (npc 344), Villa del Lago, Crestagrana", "o_alianza1"),
    "maxwell": ("m:maxwell", "classicplus", "Mariscal Maxwell (npc 9560), Vigilia de Morgan", "o_alianza1"),
    "john_andrajoso": (8696, "classicplus", "John Andrajoso / Ragged John (npc 9563), Estepas Ardientes", "o_alianza1"),
    "windsor": ("m:windsor", "classicplus", "Mariscal Reginald Windsor (npc 9682, preso en Profundidades de Roca Negra; mismo modelo que el de la escolta, npc 12580)", "o_alianza1 o_alianza2"),
    "argelmach": ("m:argelmach", "classicplus", "Señor gólem Argelmach (npc 8983), Profundidades de Roca Negra", "o_alianza2"),
    "forjainquina": ("m:forjainquina", "classicplus", "General Forjainquina / General Angerforge (npc 9033), Profundidades de Roca Negra", "o_alianza2"),
    "rowe": ("m:rowe", "classicplus", "Escudero Rowe / Squire Rowe (npc 17804), puertas de Ventormenta", "o_alianza2"),
    "haleh": (10199, "classicplus", "Haleh (npc 10929), Mazthoril, Cuna del Invierno", "o_alianza2"),
    "drakkisath": ("m:drakkisath", "classicplus", "General Drakkisath (npc 10363), Cumbre de Roca Negra superior", "o_alianza2 o_horda"),
    "nazgrim": ("m:nazgrim", "live", "General Nazgrim (npc 71515, Asedio de Orgrimmar): modelo del juego (retail)", "gracias1"),
    # --- cadena de la Horda
    "dientegore": ("m:dientegore", "classicplus", "Señor de la guerra Dientegore / Warlord Goretooth (npc 9077), Kargath, Tierras Inhóspitas", "o_horda"),
    "omokk": ("m:omokk", "classicplus", "Alto señor Omokk (npc 9196), Cumbre de Roca Negra inferior", "o_horda"),
    "voone": ("m:voone", "classicplus", "Maestro de guerra Voone (npc 9237), Cumbre de Roca Negra inferior", "o_horda"),
    "vermiothalak": ("m:vermiothalak", "classicplus", "Señor supremo Vermiothalak / Overlord Wyrmthalak (npc 9568), Cumbre de Roca Negra inferior", "o_horda burla2"),
    "eitrigg": (1619, "classicplus", "Eitrigg (npc 3144), Orgrimmar", "o_horda"),
    "thrall": (4527, "classicplus", "Thrall (npc 4949), Orgrimmar", "o_horda"),
    "rend": ("m:rend", "classicplus", "Jefe de Guerra Rend Puño Negro (npc 10429), Cumbre de Roca Negra superior", "o_horda"),
    "rexxar": (11660, "classicplus", "Rexxar (npc 10182), camino de Desolace", "o_horda"),
    "myranda": ("m:myranda", "classicplus", "Myranda la Fada / Myranda the Hag (npc 11872), Tierras de la Peste del Oeste", "o_horda burla2"),
    # --- Los Vigías (campamento de Cuna del Invierno, PNJ nuevos de Forever)
    "thera": ("m:thera", "classicplus", "Thera Duskwhisper (npc 268606), Los Vigías, Cuna del Invierno (PNJ nuevo de Forever; recibe la Gema corrupta)", "t_puerta"),
    "nelanna": ("m:nelanna", "classicplus", "Nelanna Keeneye (npc 266861), intendente de Los Vigías, Cuna del Invierno (PNJ nuevo de Forever)", "t_puerta"),
}
# Fotos del juego de warcraft.wiki.gg (los modelos de Wowhead de estos dragones salen VISTOS DESDE ARRIBA, sin cara; 2-dic):
# slug: (archivo, caja en fracciones (x0, y0, x1, y1) o None, identidad, escena(s))
FOTOS = {
    "onyxia": ("Onyxia2.png", None, "Onyxia (forma de dragona): render del modelo del juego (Category:WoW Model Viewer PNG images; página Onyxia)", "intro o_guarida o_fases"),
    "nefarian": ("Nefarian (tactics).jpg", (0.0, 0.0, 0.97, 0.95), "Nefarian (forma de dragón) en su sala de la Guarida Alanegra: captura del juego (página Nefarian, licencia Boss)", "o_guarida"),
    "brasaliza": ("Emberstrife.jpg", None, "Brasaliza / Emberstrife, dragón negro en su cubil del Marjal: captura del juego (imagen principal de la página Emberstrife)", "o_horda burla2"),
    "aruspice": ("Scryer.jpg", None, "Arúspice / Scryer, draco azul de Mazthoril: captura del juego (imagen principal de la página Scryer)", "o_horda"),
    "somnus": ("Somnus.jpg", (0.3, 0.0, 0.95, 1.0), "Somnus, draco verde del Pantano de las Penas: captura del juego (imagen principal de la página Somnus)", "o_horda"),
    "chronalis": ("Chronalis.jpg", (0.25, 0.0, 0.8, 1.0), "Chronalis, draco bronce ante las Cavernas del Tiempo: captura del juego (imagen principal de la página Chronalis; la única que existe, también en Wowhead; VISTO DESDE ARRIBA, cara pequeña)", "o_horda"),
    "axtroz": ("Axtroz2.jpg", (0.0, 0.05, 0.75, 0.95), "Axtroz, draco rojo de Grim Batol: captura del juego (imagen principal de la página Axtroz)", "o_horda"),
    "nozdormu": ("Nozdormu Dragonblight.jpg", (0.05, 0.05, 0.75, 1.0), "Nozdormu (forma de dragón bronce) en Cementerio de Dragones: captura del juego (página Nozdormu)", "o_horda"),
    "alamuerte_arte": ("Deathwing face.jpg", None, "Alamuerte / Deathwing: ARTE OFICIAL de Blizzard (Bernie Kang, cierre del anuncio de Cataclysm en la BlizzCon 2009; página Deathwing)", "o_prestor"),
    "estandarte_vuelo_azul": ("Blue dragonflight banner.png", None, "estandarte del Vuelo Azul (objeto del juego, Dragonflight)", "o_horda"),
    "estandarte_vuelo_verde": ("Green dragonflight banner.png", None, "estandarte del Vuelo Verde (objeto del juego, Dragonflight)", "o_horda"),
    "estandarte_vuelo_bronce": ("Bronze dragonflight banner.png", None, "estandarte del Vuelo Bronce (objeto del juego, Dragonflight)", "o_horda"),
    "estandarte_vuelo_rojo": ("Red dragonflight banner.jpg", None, "estandarte del Vuelo Rojo (objeto del juego, Dragonflight)", "o_horda"),
}
# Íconos con tooltip: slug: (tipo, id, nombre es-MX que dice la voz / la ficha, escena(s), entorno de Wowhead)
ICONOS = {
    "o_amuleto_pirodraco": ("item", 16309, "Amuleto Pirodraco", "intro o_guarida o_alianza2 o_horda gracias2", "forever"),
    "o_amuleto_pirodraco_apagado": ("item", 16888, "Amuleto Pirodraco apagado", "o_horda", "forever"),
    "o_fragmento_ojo_dragon": ("item", 16662, "Fragmento del Ojo del Dragón", "o_alianza2", "forever"),
    "o_sello_ascension": ("item", 12344, "Sello de ascensión", "o_alianza2", "classic"),
    "o_amuleto_subversion": ("item", 16787, "Amuleto de Subversión Dracónica", "o_horda", "forever"),
    "o_ojo_dragauro": ("item", 16786, "Ojo de dragauro negro", "o_horda", "forever"),
    "o_sangre_campeon": ("item", 16663, "Sangre de dragón Negro Campeón", "o_horda", "forever"),
    "o_craneo_aruspice": ("item", 16869, "El cráneo de arúspice", "o_horda", "forever"),
    "o_craneo_somnus": ("item", 16870, "El cráneo de Somnus", "o_horda", "forever"),
    "o_craneo_chronalis": ("item", 16871, "El cráneo de Chronalis", "o_horda", "forever"),
    "o_craneo_axtroz": ("item", 16872, "El cráneo de Axtroz", "o_horda", "forever"),
    "o_broche_celadores": ("item", 277136, "Broche de los Celadores", "t_puerta", "forever"),
    "o_fragmento_aullahelada": ("item", 277172, "Fragmento de Aullahelada corrupto", "t_puerta", "forever"),
    "o_fragmento_hiladora": ("item", 277174, "Fragmento de hiladora de pavor corrupto", "t_puerta", "forever"),
    "o_fragmento_zarpanudo": ("item", 277175, "Fragmento de Zarpanudo corrupto", "t_puerta", "forever"),
    "o_fragmento_afligido": ("item", 277178, "Fragmento afligido corrupto", "t_puerta", "forever"),
    "o_fragmento_amethrax": ("item", 277179, "Fragmento de Amethrax corrupto", "t_puerta", "forever"),
    "o_gema_corrupta": ("item", 277154, "Gema corrupta", "t_puerta", "forever"),
    "o_filigrana": ("item", 277153, "Filigrana intrincada", "t_puerta", "forever"),
    "o_estatuilla_buho": ("item", 275985, "Estatuilla de búho inmaculada", "t_puerta", "forever"),
    "o_sello_ferocidad": ("item", 275968, "Sello de ferocidad de iniciado", "t_puerta", "forever"),
    "o_sello_luminosidad": ("item", 275969, "Sello de luminosidad de iniciado", "t_puerta", "forever"),
    "o_sello_resolucion": ("item", 275970, "Sello de resolución de iniciado", "t_puerta", "forever"),
    "o_sello_vigilancia": ("item", 275971, "Sello de vigilancia de iniciado", "t_puerta", "forever"),
    "o_sello_ferocidad_celador": ("item", 275981, "Sello de ferocidad de celador", "t_puerta", "forever"),
    "o_joya_nelanna": ("item", 277519, "Joya encantada de Nelanna", "t_puerta", "forever"),
    "o_amuleto_rey_salvaje": ("item", 268967, "Amuleto del Rey Salvaje", "h_rey", "forever"),
    "o_pocion_fuego_superior": ("item", 13457, "Poción de Protección contra el Fuego superior", "overgear o_fases gracias2", "forever"),
    "o_pocion_sanacion_sublime": ("item", 13446, "Poción de sanación sublime", "prep", "forever"),
    "o_venda_runica": ("item", 14530, "Venda de paño rúnico gruesa", "prep", "forever"),
    "o_queso_alterac": ("item", 8932, "Queso curado de Alterac (comida de vendedor de más alto nivel)", "prep", "forever"),
    "o_rocio_gloria": ("item", 8766, "Rocío de gloria matinal (bebida de vendedor de más alto nivel)", "prep", "forever"),
}
# Logros: slug: (id, qué es, escena)
LOGROS = {
    "logro_profundo": (62035, "logro «Conquistador de lo profundo» (los 8 jefes de las Cavernas del Túmulo)", "t_jefes t_puerta"),
    "logro_salvaje": (62034, "logro «Conquistador de lo salvaje» (los 13 jefes de la Cima Hyjal)", "h_jefes"),
}
# slug: (ícono de zamimg, qué es, escena)
ICONO_DIRECTO = {
    "vuelo_negro": ("inv_misc_head_dragon_black", "ícono del juego «cabeza de dragón NEGRO» (el de Cabeza de Onyxia): Vuelo Negro", "o_guarida o_horda"),
    "vuelo_azul": ("inv_misc_head_dragon_blue", "ícono del juego «cabeza de dragón AZUL»: Vuelo Azul (Arúspice)", "o_horda"),
    "vuelo_verde": ("inv_misc_head_dragon_green", "ícono del juego «cabeza de dragón VERDE»: Vuelo Verde (Somnus)", "o_horda"),
    "vuelo_bronce": ("inv_misc_head_dragon_bronze", "ícono del juego «cabeza de dragón BRONCE»: Vuelo Bronce (Chronalis)", "o_horda"),
    "vuelo_rojo": ("inv_misc_head_dragon_red", "ícono del juego «cabeza de dragón ROJO»: Vuelo Rojo (Axtroz)", "o_horda"),
}
# slug: (archivo de warcraft.wiki.gg, recorte, identidad, escena(s))
WIKI = {
    "escudo_alianza": ("AllianceLogo.png", None, "escudo oficial de la Alianza (AllianceLogo.png; páginas Alliance, Stormwind (kingdom))", "o_guarida o_alianza1"),
    "escudo_horda": ("HordeLogo.png", None, "escudo oficial de la Horda (HordeLogo.png)", "o_guarida o_horda"),
    "estandarte_vuelo_negro": ("Black dragonflight banner.png", None, "estandarte del Vuelo Negro (objeto del juego, Dragonflight; página Black dragonflight, sección Banner)", "o_guarida"),
    # lugares: capturas OFICIALES de Forever (galería de prensa) y pantalla de carga de Classic
    "cavernas_tumulo_1": ("Raid BarrowDeeps 077.jpg", None, "«Raid BarrowDeeps» (galería oficial de Forever) = Cavernas del Túmulo", "t_donde t_lore"),
    "cavernas_tumulo_2": ("Raid BarrowDeeps 079.jpg", None, "«Raid BarrowDeeps» (galería oficial de Forever) = Cavernas del Túmulo", "t_jefes"),
    "cavernas_tumulo_3": ("Raid BarrowDeeps 082.jpg", None, "«Raid BarrowDeeps» (galería oficial de Forever) = Cavernas del Túmulo", "t_puerta"),
    "cavernas_tumulo_4": ("Raid BarrowDeeps 083.jpg", None, "«Raid BarrowDeeps» (galería oficial de Forever) = Cavernas del Túmulo", "t_puerta"),
    "cavernas_tumulo_5": ("Raid BarrowDeeps 104.jpg", None, "«Raid BarrowDeeps» (galería oficial de Forever) = Cavernas del Túmulo", "t_lore"),
    "cima_hyjal_1": ("Raid Hyjal 085.jpg", None, "«Raid Hyjal» (galería oficial de Forever) = Cima Hyjal", "h_donde h_jefes"),
    "cima_hyjal_2": ("Raid Hyjal 086.jpg", None, "«Raid Hyjal» (galería oficial de Forever) = Cima Hyjal", "h_rey"),
    "guarida_onyxia_carga": ("Onyxia's Lair loading screen.jpg", "carga_classic", "pantalla de carga de la Guarida de Onyxia (Classic)", "o_guarida o_fases"),
}
COPIAR = {"logo_wow_forever": (os.path.join(D, "..", "wow_ajustes_macros", "pegatinas", "logo_wow_forever.png"),
                               "logo oficial «World of Warcraft Forever» (WoW Forever Logo.png de warcraft.wiki.gg; copiado de wow_ajustes_macros)",
                               "intro cierre")}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def tt(tipo, i, loc, env="forever"):
    return json.loads(get(f"https://nether.wowhead.com/{env}/tooltip/{tipo}/{i}?locale={loc}"))


def wiki_info(nombres):
    out = {}
    for i in range(0, len(nombres), 20):
        q = urllib.parse.urlencode(dict(format="json", action="query", prop="imageinfo|fileusage", iiprop="url|size|user|timestamp",
                                        fulimit=20, titles="|".join("File:" + n for n in nombres[i:i + 20])))
        for p in json.loads(get(WIKI_API + "?" + q))["query"]["pages"].values():
            ii = (p.get("imageinfo") or [{}])[0]
            out[p["title"][5:]] = dict(url=ii.get("url"), w=ii.get("width"), h=ii.get("height"), user=ii.get("user"),
                                       fecha=ii.get("timestamp"), usado_en=[x["title"] for x in p.get("fileusage", [])][:12])
    return out


def recortar(im, modo):
    W, H = im.size
    if modo == "carga_classic":   # marco de pergamino + logo de WoW arriba
        abajo = 0.79 if H / W > 0.78 else 0.825
        return im.crop((int(W * 0.015), int(H * 0.25), int(W * 0.985), int(H * abajo)))
    return im


def guardar(slug, im, ampliar=None):
    if max(im.size) >= 1000 and slug.startswith(("cavernas_", "cima_", "guarida_")):
        g = im.convert("RGB")
        g.thumbnail((1920, 1920), Image.LANCZOS)
        g.save(os.path.join(PAN, slug + ".jpg"), quality=90)
    if max(im.size) < 400:
        f = ampliar or (320 / max(im.size))
        im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(os.path.join(PEG, slug + ".png"))
    return im.size


def icono_url(nombre):
    return f"https://wow.zamimg.com/images/wow/icons/large/{nombre}.jpg"


def logro_png(slug, i):
    """Tooltip REAL del logro (es-MX) con el CSS de los apoyos → pegatinas/<slug>.png; devuelve (nombre, jefes, ícono)."""
    import re
    sys.path.insert(0, os.path.join(D, "..", "..", "nucleo"))
    import apoyos
    from playwright.sync_api import sync_playwright
    d = tt("achievement", i, 11)
    jefes = re.findall(r"<!--cr\d+:\d+:\d+-->- ([^<]+)", d["tooltip"])
    seguro = re.sub(r"<script[\s\S]*?</script>", "", d["tooltip"], flags=re.I)
    seguro = re.sub(r"\son\w+=\"[^\"]*\"", "", seguro)
    ic = f'<div class="ico" style="background-image:url(\'{icono_url(d["icon"])}\')"></div>'
    cuerpo = f'<div id="card">{ic}<div class="tt ancha">{seguro}</div></div>'
    with sync_playwright() as p:
        nav = p.chromium.launch(channel="chrome", headless=True)
        pg = nav.new_page(viewport={"width": 1000, "height": 1100}, device_scale_factor=2)
        pg.set_content(f'<!doctype html><meta charset="utf-8"><style>{apoyos.CARD_CSS}</style>{cuerpo}', wait_until="networkidle",
                       timeout=30000)
        pg.locator("#card").screenshot(path=os.path.join(PEG, slug + ".png"), omit_background=True)
        nav.close()
    return d["name"], jefes, d["icon"]


def main(solo=None):
    credf = os.path.join(PEG, "_creditos.json")
    cred = json.load(open(credf, encoding="utf-8")) if os.path.isfile(credf) else {}
    quiere = (lambda s: s in solo) if solo else (lambda s: True)
    malos = []
    for slug, (did, ver, que, esc) in MODELOS.items():
        if not quiere(slug):
            continue
        npc = None
        if isinstance(did, str):
            m = MOD[did[2:]]
            did, npc = m["model"], m["npc"]
        url = f"https://wow.zamimg.com/modelviewer/{ver}/webthumbs/npc/{did % 256}/{did}.webp"
        try:
            im = Image.open(io.BytesIO(get(url))).convert("RGBA")
        except Exception as e:
            print("FALTA modelo", slug, did, e)
            continue
        caja = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
        if caja:
            mg = int(0.04 * max(im.size))
            im = im.crop((max(0, caja[0] - mg), max(0, caja[1] - mg), min(im.width, caja[2] + mg), min(im.height, caja[3] + mg)))
        tam = guardar(slug, im, ampliar=2)
        cred[slug] = dict(tipo="personaje", fuente=f"Wowhead (modelo 3D, webthumb {ver})", url=url,
                          identidad=que + f"; displayId {did}" + (" (página del PNJ en Wowhead)" if npc else " (pin del mapa mundial de Wowhead Forever)"),
                          escena=esc, pegatina=f"{tam[0]}x{tam[1]}", autor="Blizzard Entertainment (modelo del juego), vía Wowhead")
        print(slug, did, ver, tam)
    for slug, (tipo, i, que, esc, env) in ICONOS.items():
        if not quiere(slug):
            continue
        j, mx = tt(tipo, i, 0, env), tt(tipo, i, 11, env).get("name")
        url = icono_url(j["icon"])
        tam = guardar(slug, Image.open(io.BytesIO(get(url))).convert("RGBA"))
        ok = (mx or "").lower() == que.split(" (")[0].lower()
        if not ok:
            malos.append((slug, mx, que))
        cred[slug] = dict(tipo="objeto", fuente=f"Wowhead {env.title()} (ícono)", url=url, tooltip=f"https://www.wowhead.com/{env}/{tipo}={i}",
                          identidad=f"{tipo} {i}: {j.get('name')} / es-MX «{mx}» — {que}" + ("" if ok else " — ⚠ es-MX distinto del guion"),
                          icono=j["icon"], escena=esc, pegatina=f"{tam[0]}x{tam[1]}")
        print(slug, j.get("name"), "|", mx, "|", j["icon"], "" if ok else "  ⚠ NO COINCIDE")
    for slug, (i, que, esc) in LOGROS.items():
        if not quiere(slug) and not quiere("o_" + slug):
            continue
        nom, jefes, ico = logro_png(slug, i)
        im = Image.open(os.path.join(PEG, slug + ".png"))
        cred[slug] = dict(tipo="logro", fuente="Wowhead Forever (tooltip es-MX del logro, pintado con el CSS de apoyos)",
                          tooltip=f"https://nether.wowhead.com/forever/tooltip/achievement/{i}?locale=11",
                          identidad=f"achievement {i}: «{nom}» — {que}; jefes: {', '.join(jefes)}", escena=esc,
                          pegatina=f"{im.width}x{im.height}", jefes=jefes)
        tam = guardar("o_" + slug, Image.open(io.BytesIO(get(icono_url(ico)))).convert("RGBA"))
        cred["o_" + slug] = dict(tipo="logro", fuente="Wowhead Forever (ícono del logro)", url=icono_url(ico), icono=ico,
                                 identidad=f"ícono del logro {i} «{nom}»", escena=esc, pegatina=f"{tam[0]}x{tam[1]}")
        print(slug, nom, len(jefes), "jefes")
    for slug, (n, que, esc) in ICONO_DIRECTO.items():
        if not quiere(slug):
            continue
        url = icono_url(n)
        tam = guardar(slug, Image.open(io.BytesIO(get(url))).convert("RGBA"))
        cred[slug] = dict(tipo="emblema", fuente="Wowhead (ícono del juego por nombre)", url=url, identidad=que, icono=n, escena=esc,
                          pegatina=f"{tam[0]}x{tam[1]}")
        print(slug, n)
    w = {k: v for k, v in list(WIKI.items()) + list(FOTOS.items()) if quiere(k)}
    info = wiki_info(sorted({v[0] for v in w.values()})) if w else {}
    for slug, (arch, modo, que, esc) in w.items():
        ii = info.get(arch) or info.get(arch.replace("_", " "))
        if not ii or not ii["url"]:
            print("FALTA", slug, arch)
            continue
        im = Image.open(io.BytesIO(get(ii["url"]))).convert("RGBA")
        if isinstance(modo, tuple):
            im = im.crop(tuple(round(f * im.size[k % 2]) for k, f in enumerate(modo)))
        else:
            im = recortar(im, modo)
        tam = guardar(slug, im)
        tipo = "lugar" if slug.startswith(("cavernas_", "cima_", "guarida_")) else "personaje" if slug in FOTOS and not slug.startswith("estandarte") else "emblema"
        cred[slug] = dict(tipo=tipo, fuente="warcraft.wiki.gg",
                          archivo="File:" + arch, url=ii["url"].split("?")[0],
                          pagina_archivo="https://warcraft.wiki.gg/wiki/File:" + urllib.parse.quote(arch.replace(" ", "_")),
                          identidad=que, usado_en=ii["usado_en"], subido=f"{ii['user']} {ii['fecha']}", escena=esc,
                          original=f"{ii['w']}x{ii['h']}", recorte=modo, pegatina=f"{tam[0]}x{tam[1]}",
                          autor=PRENSA if arch.startswith("Raid ") else "Blizzard Entertainment (logo / arte del juego)")
        print(slug, tam)
    for slug, (src, que, esc) in COPIAR.items():
        if quiere(slug):
            shutil.copyfile(src, os.path.join(PEG, slug + ".png"))
            im = Image.open(src)
            cred[slug] = dict(tipo="logo", fuente="warcraft.wiki.gg (File:WoW Forever Logo.png)", identidad=que, escena=esc,
                              pegatina=f"{im.width}x{im.height}")
    json.dump(dict(sorted(cred.items())), open(credf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if malos:
        print("⚠ es-MX distinto del guion:", malos)


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
