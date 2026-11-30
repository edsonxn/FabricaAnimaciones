# -*- coding: utf-8 -*-
"""Pegatinas de «30 AJUSTES y MACROS que DEBES poner en WoW Forever» (30-nov-2026; adaptado de wow_oro_30_50/_pegatinas.py).
Una por cosa que NOMBRA la voz; identidad = id de Wowhead Forever o archivo concreto de la wiki.
- o_<slug> = ÍCONO del hechizo/objeto de cada macro: id de la «Tabla de nombres es-MX comprobados» de
  videos/_investigacion_wow_ajustes_macros.md → tooltip de Wowhead FOREVER (nether.wowhead.com/forever/tooltip/<spell|item>/<id>;
  locale=0 inglés, locale=11 es-MX: el nombre es-MX tiene que coincidir con el que dice la voz) → wow.zamimg.com/images/wow/icons/large/<icon>.jpg
  (56 px, ampliado a 320).
- ico_<clase> = ícono oficial de clase (classicon_<clase> de zamimg = el de los marcos y la hoja de personaje), para las fichas
  «para sacerdotes, magos…».
- ico_calavera = marca de banda CALAVERA (Target marker n.º 8): recorte de la hoja oficial «UI-RaidTargetingIcons.png» de warcraft.wiki.gg
  (página Target marker; la hoja es 4×2 de 64 px: estrella, círculo, diamante, triángulo / luna, cuadrado, cruz, CALAVERA).
- logo_wow_forever = «WoW Forever Logo.png» de warcraft.wiki.gg (subido el 12-sep-2026, usado en las páginas de Forever).
python _pegatinas.py [slug…] → pegatinas/<slug>.png (≤ 900 px) + previews/pegatinas_hoja.jpg
NO toca los com_*.png (tarjetas de comentarios: `fab.py yt comentario`)."""
import io
import json
import os
import sys
import urllib.parse
import urllib.request

from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
PEG = os.path.join(D, "pegatinas")
for c in (PEG, os.path.join(D, "previews")):
    os.makedirs(c, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones)"}
WIKI_API = "https://warcraft.wiki.gg/api.php"

# Íconos: slug: (tipo, id, nombre es-MX que dice la voz / la ficha, escena(s))
ICONOS = {
    "o_disparar": ("spell", 5019, "Disparar", "p29"),
    "o_disparo_automatico": ("spell", 75, "Disparo automático", "p29"),
    "o_pocion_sanacion_superior": ("item", 1710, "Poción de sanación superior", "p27"),
    "o_pocion_sanacion": ("item", 929, "Poción de sanación", "p27"),
    "o_venda_seda": ("item", 6450, "Venda de seda", "p23"),
    "o_revivir_mascota": ("spell", 982, "Revivir mascota", "p21"),
    "o_llamar_mascota": ("spell", 883, "Llamar a mascota", "p21"),
    "o_aliviar_mascota": ("spell", 136, "Aliviar mascota", "p21"),
    "o_nova_escarcha": ("spell", 122, "Nova de Escarcha", "p19 p13"),
    "o_descarga_escarcha": ("spell", 116, "Descarga de Escarcha", "p19 p17"),
    "o_abrumar": ("spell", 7384, "Abrumar", "p15"),
    "o_actitud_batalla": ("spell", 2457, "Actitud de batalla", "p15"),
    "o_actitud_defensiva": ("spell", 71, "Actitud defensiva", "p15"),
    "o_miedo": ("spell", 5782, "Miedo", "p13 p01"),
    "o_descarga_sombras": ("spell", 686, "Descarga de las Sombras (la voz: «estás a media Descarga de las Sombras»)", "p13"),
    "o_contrahechizo": ("spell", 2139, "Contrahechizo", "p13"),
    "o_tortura_mental": ("spell", 15407, "Tortura mental", "p11"),
    "o_bengala": ("spell", 1543, "Bengala", "p09"),
    "o_sanacion_relampago": ("spell", 2061, "Sanación relámpago", "p05"),
    "o_punicion": ("spell", 585, "Punición", "p05"),
    "o_rejuvenecimiento": ("spell", 774, "Rejuvenecimiento", "p05"),
    "o_fuego_lunar": ("spell", 8921, "Fuego lunar", "p05"),
    "o_polimorfia": ("spell", 118, "Polimorfia (la «oveja»)", "p01 intro"),
    "o_trampa_congelante": ("spell", 1499, "Trampa congelante", "p01"),
}
# slug: (ícono de zamimg, qué es, escena(s) donde la voz nombra la clase)
ICONO_DIRECTO = {
    "ico_guerrero": ("classicon_warrior", "ícono de clase GUERRERO", "p28 p23 p15 p14"),
    "ico_paladin": ("classicon_paladin", "ícono de clase PALADÍN", "p05"),
    "ico_cazador": ("classicon_hunter", "ícono de clase CAZADOR", "p29 p21 p14 p09 p01"),
    "ico_picaro": ("classicon_rogue", "ícono de clase PÍCARO", "p23"),
    "ico_sacerdote": ("classicon_priest", "ícono de clase SACERDOTE", "p29 p11 p05"),
    "ico_chaman": ("classicon_shaman", "ícono de clase CHAMÁN", "p05"),
    "ico_mago": ("classicon_mage", "ícono de clase MAGO", "p29 p19 p17 p13"),
    "ico_brujo": ("classicon_warlock", "ícono de clase BRUJO", "p29 p12 p02 p01"),
    "ico_druida": ("classicon_druid", "ícono de clase DRUIDA", "p05"),
}
# slug: (archivo de warcraft.wiki.gg, recorte (x0,y0,x1,y1) o None, identidad, escena(s))
WIKI = {
    "ico_calavera": ("UI-RaidTargetingIcons.png", (192, 64, 256, 128),
                     "marca de banda CALAVERA (Target marker 8): celda inferior derecha de la hoja oficial UI-RaidTargetingIcons "
                     "(fila de abajo: luna, cuadrado, cruz, calavera); la macro la pone con «/tm … !8»", "p07 p01"),
    "logo_wow_forever": ("WoW Forever Logo.png", None, "logo oficial «World of Warcraft Forever» (archivo WoW Forever Logo.png, "
                         "subido el 12-sep-2026 y usado en las páginas de Forever de la wiki)", "intro cierre"),
}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def wiki_info(nombres):
    q = urllib.parse.urlencode(dict(format="json", action="query", prop="imageinfo|fileusage", iiprop="url|size|user|timestamp",
                                    fulimit=50, titles="|".join("File:" + n for n in nombres)))
    out = {}
    for p in json.loads(get(WIKI_API + "?" + q))["query"]["pages"].values():
        ii = (p.get("imageinfo") or [{}])[0]
        out[p["title"][5:]] = dict(url=ii.get("url"), w=ii.get("width"), h=ii.get("height"), user=ii.get("user"),
                                   fecha=ii.get("timestamp"), usado_en=[x["title"] for x in p.get("fileusage", [])][:12])
    return out


def guardar(slug, im):
    caja = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox() if im.mode == "RGBA" else None
    if caja and caja != (0, 0) + im.size:
        im = im.crop(caja)
    if max(im.size) < 400:  # íconos pequeños: ampliar
        f = 320 / max(im.size)
        im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS)
    im.thumbnail((900, 900), Image.LANCZOS)
    im.save(os.path.join(PEG, slug + ".png"))
    return im.size


def icono_url(nombre):
    return f"https://wow.zamimg.com/images/wow/icons/large/{nombre}.jpg"


def main(solo=None):
    credf = os.path.join(PEG, "_creditos.json")
    cred = json.load(open(credf, encoding="utf-8")) if os.path.isfile(credf) else {}
    quiere = (lambda s: s in solo) if solo else (lambda s: True)
    malos = []
    for slug, (tipo, i, que, esc) in ICONOS.items():
        if not quiere(slug):
            continue
        j = json.loads(get(f"https://nether.wowhead.com/forever/tooltip/{tipo}/{i}?locale=0"))
        mx = json.loads(get(f"https://nether.wowhead.com/forever/tooltip/{tipo}/{i}?locale=11")).get("name")
        url = icono_url(j["icon"])
        tam = guardar(slug, Image.open(io.BytesIO(get(url))).convert("RGBA"))
        ok = (mx or "").lower() == que.split(" (")[0].lower()
        if not ok:
            malos.append((slug, mx, que))
        cred[slug] = dict(tipo="hechizo" if tipo == "spell" else "objeto", fuente="Wowhead Forever (ícono)", url=url,
                          tooltip=f"https://www.wowhead.com/forever/{tipo}={i}",
                          identidad=f"{tipo} {i}: {j.get('name')} / es-MX «{mx}» — {que}"
                                    + ("" if ok else " — ⚠ el es-MX NO coincide con el nombre del guion"),
                          icono=j["icon"], escena=esc, pegatina=f"{tam[0]}x{tam[1]}")
        print(slug, j.get("name"), "|", mx, "|", j["icon"], "" if ok else "  ⚠ NO COINCIDE")
    for slug, (n, que, esc) in ICONO_DIRECTO.items():
        if not quiere(slug):
            continue
        url = icono_url(n)
        tam = guardar(slug, Image.open(io.BytesIO(get(url))).convert("RGBA"))
        cred[slug] = dict(tipo="clase", fuente="Wowhead (ícono oficial de clase por nombre)", url=url, identidad=que, icono=n,
                          escena=esc, pegatina=f"{tam[0]}x{tam[1]}")
        print(slug, n)
    w = {k: v for k, v in WIKI.items() if quiere(k)}
    info = wiki_info(sorted({v[0] for v in w.values()})) if w else {}
    for slug, (arch, caja, que, esc) in w.items():
        ii = info.get(arch)
        if not ii or not ii["url"]:
            print("FALTA", slug, arch)
            continue
        im = Image.open(io.BytesIO(get(ii["url"]))).convert("RGBA")
        if caja:
            im = im.crop(caja)
        tam = guardar(slug, im)
        cred[slug] = dict(tipo="marca" if caja else "logo", fuente="warcraft.wiki.gg", archivo="File:" + arch,
                          url=ii["url"].split("?")[0],
                          pagina_archivo="https://warcraft.wiki.gg/wiki/File:" + urllib.parse.quote(arch.replace(" ", "_")),
                          identidad=que, usado_en=ii["usado_en"], subido=f"{ii['user']} {ii['fecha']}", escena=esc,
                          original=f"{ii['w']}x{ii['h']}", recorte=caja, pegatina=f"{tam[0]}x{tam[1]}",
                          autor="Blizzard Entertainment (arte del juego / logo oficial)")
        print(slug, tam)
    json.dump(dict(sorted(cred.items())), open(credf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    hoja()
    if malos:
        print("⚠ es-MX distinto del guion:", malos)


def hoja():
    fs = sorted(f for f in os.listdir(PEG) if f.endswith(".png") and not f.startswith("com_"))
    col, cw, ch = 7, 300, 230
    h = Image.new("RGB", (col * cw, ((len(fs) + col - 1) // col) * ch), (40, 40, 40))
    d = ImageDraw.Draw(h)
    fnt = ImageFont.truetype("arialbd.ttf", 17)
    for n, f in enumerate(fs):
        im = Image.open(os.path.join(PEG, f)).convert("RGBA")
        tam = im.size
        im.thumbnail((cw - 10, ch - 42))
        x, y = (n % col) * cw + 5, (n // col) * ch + 5
        h.paste(im, (x, y), im)
        d.text((x, y + ch - 36), f[:-4][:28], fill=(255, 220, 80), font=fnt)
        d.text((x + 240, y + ch - 36), f"{tam[0]}", fill=(180, 180, 180), font=fnt)
    h.save(os.path.join(D, "previews", "pegatinas_hoja.jpg"), quality=85)
    print("hoja:", len(fs))


if __name__ == "__main__":
    main(set(sys.argv[1:]) or None)
