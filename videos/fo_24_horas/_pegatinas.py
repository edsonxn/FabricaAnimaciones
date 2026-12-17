# Baja las pegatinas (imágenes reales de Fallout Wiki) a pegatinas/<slug>.png (RGBA, lado máx. 1000 px).
# fo_24_horas (Radio Yermo, «los primeros 100 DÍAS después de la GUERRA», 17-dic). Copia del patrón de
# videos/fo_lugares_perturbadores/_pegatinas.py: "page:" por pageimages, "file:" por imageinfo.
# TODO se mira en previews/pegatinas_check_N.jpg (regla de identidad §R32) antes de usarlo.
# --rec  → además recorta sin fondo (rembg) los slugs de RECORTAR como <slug>_rec.png
# --hoja → hojas de revisión 640 px de ancho, 12 por hoja (3x4) con el slug escrito
# NO toca los com_*.png (tarjetas de comentarios) que ya están en pegatinas/.
import io
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).parent
OUT = AQUI / "pegatinas"
OUT.mkdir(exist_ok=True)
# slug: (fuente, qué muestra, juego, frase key, palabra exacta en la frase, título de la pegatina)
P = {
    # intro
    "i_randall": ("page:Randall Clark", "Randall Clark", "FNV HH", "intro_1", "randall clark", "RANDALL CLARK"),
    "i_fallenrock": ("page:Fallen Rock Cave", "Fallen Rock Cave", "FNV HH", "intro_3", "cueva", "LA CUEVA DE RANDALL"),
    "i_granguerra": ("page:Great War", "Gran Guerra (bombas sobre Boston)", "FO4", "intro_4", "gran guerra", "LA GRAN GUERRA"),
    # c1 minuto cero
    "c1_switchboard": ("page:The Switchboard", "The Switchboard", "FO4", "c1_1", "instalacion secreta", "THE SWITCHBOARD"),
    "c1_black": ("page:Black Mountain", "Black Mountain", "FNV", "c1_5", "black mountain", "BLACK MOUNTAIN"),
    "c1_mojave": ("page:Mojave Wasteland", "Yermo de Mojave", "FNV", "c1_5", "mojave", "EL MOJAVE"),
    "c1_nellis": ("page:Nellis Air Force Base", "base Nellis", "FNV", "c1_7", "nellis", "BASE NELLIS"),
    "c1_clark": ("page:Clark Field", "Clark Field", "FNV", "c1_7", "clark field", "CLARK FIELD"),
    "c1_strip": ("page:New Vegas Strip", "Strip de Las Vegas", "FNV", "c1_8", "las vegas", "LAS VEGAS"),
    # c2 la capital
    "c2_washington": ("page:Washington, D.C.", "Washington D.C.", "FO3", "c2_1", "washington", "WASHINGTON"),
    "c2_carol": ("page:Carol (Fallout 3)", "Carol", "FO3", "c2_1", "carol", "CAROL"),
    "c2_bannister": ("page:Fort Bannister", "Fort Bannister", "FO3", "c2_3", "fort bannister", "FORT BANNISTER"),
    "c2_germantown": ("page:Germantown Police HQ", "Germantown", "FO3", "c2_4", "germantown", "GERMANTOWN"),
    "c2_lamplight": ("file:FO3 Lamplight Caverns poster.png", "cavernas Lamplight (cartel)", "FO3", "c2_5", "lamplight", "CAVERNAS LAMPLIGHT"),
    "c2_pointlookout": ("file:Point Lookout lighthouse01.jpg", "Point Lookout", "FO3 PL", "c2_7", "point lookout", "POINT LOOKOUT"),
    "c2_cajanegra": ("page:Blackbox recording", "caja negra del piloto", "FO3 PL", "c2_7", "caja negra", "CAJA NEGRA"),
    # c3 Boston
    "c3_mahkra": ("page:Mahkra Fishpacking", "Mahkra Fishpacking", "FO4", "c3_1", "mahkra", "MAHKRA FISHPACKING"),
    "c3_nukacola": ("page:Nuka-Cola (Fallout 4)", "Nuka-Cola", "FO4", "c3_1", "nuka-cola", "NUKA-COLA"),
    "c3_fenway": ("page:Diamond City", "Fenway = Diamond City", "FO4", "c3_2", "diamond city", "DIAMOND CITY"),
    "c3_vuelo": ("page:Skylanes Flight 1665", "vuelo 1665", "FO4", "c3_3", "vuelo", "VUELO 1665"),
    "c3_concord": ("page:Concord", "Concord", "FO4", "c3_4", "concord", "CONCORD"),
    "c3_vertibird": ("file:FO4 Museum of Freedom vertibird.png", "vertibird del Museo", "FO4", "c3_4", "vertibird", "EL VERTIBIRD"),
    "c3_museo": ("page:Museum of Freedom", "Museo de la Libertad", "FO4", "c3_4", "museo de la libertad", "MUSEO DE LA LIBERTAD"),
    "c3_servo": ("page:T-45 power armor (Fallout 4)", "servoarmadura T-45", "FO4", "c3_4", "servoarmadura", "SERVOARMADURA"),
    "c3_cabot": ("page:Cabot House", "casa Cabot", "FO4", "c3_6", "casa cabot", "CASA CABOT"),
    "c3_emogene": ("page:Emogene Cabot", "Emogene Cabot", "FO4", "c3_6", "emogene", "EMOGENE CABOT"),
    "c3_boylston": ("page:Boylston Club", "Club Boylston", "FO4", "c3_7", "club boylston", "CLUB BOYLSTON"),
    "c3_nukaworld": ("file:Nuka-World entry.png", "Nuka-World", "FO4 NW", "c3_8", "nuka-world", "NUKA-WORLD"),
    "c3_kiddie": ("page:Kiddie Kingdom", "Kiddie Kingdom", "FO4 NW", "c3_8", "kiddie kingdom", "KIDDIE KINGDOM"),
    # c4 búnker del Whitespring
    "c4_whitespring": ("file:The Whitespring Resort.png", "hotel Whitespring", "FO76", "c4_1", "hotel whitespring", "HOTEL WHITESPRING"),
    "c4_bunker": ("page:The Whitespring bunker", "búnker del Whitespring", "FO76", "c4_1", "bunker", "BÚNKER DEL WHITESPRING"),
    "c4_apalaches": ("page:Appalachia", "Apalaches", "FO76", "c4_1", "apalaches", "LOS APALACHES"),
    "c4_enclave": ("page:Enclave", "bandera del Enclave", "FO3", "c4_2", "enclave", "EL ENCLAVE"),
    "c4_ravenrock": ("page:Raven Rock", "Raven Rock", "FO3", "c4_3", "raven rock", "RAVEN ROCK"),
    "c4_poseidon": ("page:Enclave Oil Rig", "plataforma Poseidon", "FO2", "c4_3", "poseidon", "PLATAFORMA POSEIDON"),
    "c4_eckhart": ("page:Thomas Eckhart", "Thomas Eckhart", "FO76", "c4_4", "thomas eckhart", "THOMAS ECKHART"),
    # c5 Maxson
    "c5_mariposa": ("file:FO1 Mariposa ruins.png", "base Mariposa", "FO1", "c5_1", "mariposa", "BASE MARIPOSA"),
    "c5_maxson": ("page:Roger Maxson", "Roger Maxson", "FOSO", "c5_1", "roger maxson", "ROGER MAXSON"),
    "c5_losthills": ("file:Fallout Lost Hills Level 1.png", "Lost Hills", "FO1", "c5_5", "lost hills", "LOST HILLS"),
    "c5_hermandad": ("page:Brotherhood of Steel", "Hermandad del Acero", "FO3", "c5_5", "hermandad del acero", "HERMANDAD DEL ACERO"),
    "c5_westtek": ("page:West Tek", "West Tek (logo)", "FO76", "c5_6", "west tek", "WEST TEK"),
    "c5_glow": ("page:The Glow", "el Resplandor", "FO1", "c5_6", "resplandor", "EL RESPLANDOR"),
    "c5_radaway": ("file:Fallout4 RadAway.png", "RadAway", "FO4", "c5_6", "medicina antirradiacion", "RAD-AWAY"),
    "c5_prydwen": ("page:Prydwen", "la Prydwen", "FO4", "c5_7", "prydwen", "LA PRYDWEN"),
    # c6 Zion
    "c6_zion": ("page:Zion Canyon", "Zion", "FNV HH", "c6_1", "zion", "ZION"),
    "c6_cueva": ("file:Fallen Rock Cave.jpg", "Fallen Rock Cave", "FNV HH", "c6_3", "cueva", "FALLEN ROCK CAVE"),
    "c6_deadhorses": ("file:FNVHH Dead Horse warrior.jpg", "guerrero Caballos Muertos", "FNV HH", "c6_6", "caballos muertos", "CABALLOS MUERTOS"),
    # c7 Vault-Tec University
    "c7_vtu": ("page:Vault-Tec University", "Vault-Tec University", "FO76", "c7_1", "universidad", "VAULT-TEC UNIVERSITY"),
    "c7_simulacion": ("file:FO76 Vault-Tec University Vault Skeletons.png", "refugio de simulación (moradores muertos)", "FO76", "c7_4", "cerraduras", "EL REFUGIO DE SIMULACIÓN"),
    # c8 Raul
    "c8_raul": ("page:Raul Tejada", "Raul Tejada", "FNV", "c8_1", "raul", "RAUL TEJADA"),
    "c8_traje": ("page:Raul armor", "traje de vaquero de Raul", "FNV", "c8_4", "traje de vaquero", "EL TRAJE DE VAQUERO"),
    # c9 Lamplight
    "c9_lamplight": ("page:Little Lamplight", "entrada de las cavernas Lamplight", "FO3", "c9_1", "cavernas de lamplight", "CAVERNAS LAMPLIGHT"),
    "c9_diario": ("file:My diary Jason Grant tapes.jpg", "holocintas del diario de Jason", "FO3", "c9_2", "diario", "DIARIO DE JASON"),
    "c9_vault87": ("file:Vault 87 gear door.jpg", "Refugio 87", "FO3", "c9_3", "refugio ochenta y siete", "REFUGIO 87"),
    # c10 Reeb
    "c10_reeb": ("page:Reeb Marina", "Reeb Marina", "FO4", "c10_1", "reeb", "PUERTO REEB"),
    "c10_malcolm": ("file:Malcolm Reeb Marina.jpg", "Malcolm (Reeb Marina)", "FO4", "c10_1", "malcolm", "MALCOLM"),
    # c11 Navidad
    "c11_vault111": ("page:Vault 111", "Refugio 111", "FO4", "c11_1", "refugio ciento once", "REFUGIO 111"),
    "c11_fancylads": ("file:Fallout4 Fancy lads snack cakes.png", "pastelitos Fancy Lads", "FO4", "c11_1", "fancy lads", "FANCY LADS"),
    "c11_sanctuary": ("page:Sanctuary Hills", "Sanctuary", "FO4", "c11_2", "sanctuary", "SANCTUARY"),
    "c11_redrocket": ("page:Red Rocket truck stop", "gasolinera Red Rocket", "FO4", "c11_2", "gasolinera", "RED ROCKET"),
    "c11_vault69": ("page:Vault 69", "Refugio 69", "?", "c11_3", "sesenta y nueve", "REFUGIOS 68 Y 69"),
    "c11_corcholatas": ("file:Bottlecap fo4.png", "corcholata de Nuka-Cola", "?", "c11_4", "corcholatas", "CORCHOLATAS"),
    "c11_agua": ("file:Fo4 purified water.png", "agua purificada", "FO4", "c11_5", "agua purificada", "AGUA PURIFICADA"),
    "c11_eckhart": ("page:Thomas Eckhart", "Thomas Eckhart", "FO76", "c11_6", "eckhart", "EL ENCLAVE DE ECKHART"),
    # c12 año nuevo
    "c12_westtek": ("page:West Tek research center", "West Tek (Apalaches)", "FO76", "c12_2", "west tek", "WEST TEK"),
    "c12_snallygaster": ("file:Normal Snallygaster.png", "snallygaster", "FO76", "c12_2", "snallygaster", "SNALLYGASTER"),
    "c12_littlelamplight": ("page:January 26, 2077 -- Little Lamplight!", "Little Lamplight por dentro", "FO3", "c12_3", "little lamplight", "LITTLE LAMPLIGHT"),
    # cierre
    "f_zion": ("file:Fallen Rock Cave loc.jpg", "Fallen Rock Cave (Zion)", "FNV HH", "cierre_0", "zion", "ZION"),
    "f_radaway": ("page:RadAway (Fallout: New Vegas)", "RadAway", "FNV", "cierre_3", "medicina antirradiacion", "RAD-AWAY"),
    "f_vault87": ("file:Vault 87 gear door.jpg", "Refugio 87", "FO3", "cierre_6", "refugio ochenta y siete", "REFUGIO 87"),
}
RECORTAR = ["c2_carol", "c3_emogene", "c4_eckhart", "c5_maxson", "c8_raul", "c3_servo", "c5_radaway", "f_radaway",
            "c8_traje", "c11_fancylads", "c11_corcholatas", "c11_agua", "c12_snallygaster"]
UA = {"User-Agent": "Mozilla/5.0"}


def url_de(v):
    if v.startswith("file:"):
        t = urllib.parse.quote("File:" + v[5:])
        q = f"https://fallout.fandom.com/api.php?action=query&prop=imageinfo&iiprop=url&format=json&titles={t}"
        d = json.load(urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=30))
        for p in d["query"]["pages"].values():
            return p["imageinfo"][0]["url"]
    if not v.startswith("page:"):
        return v
    t = urllib.parse.quote(v[5:])
    q = f"https://fallout.fandom.com/api.php?action=query&prop=pageimages&piprop=original&redirects=1&format=json&titles={t}"
    d = json.load(urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=30))
    for p in d["query"]["pages"].values():
        return p.get("original", {}).get("source")


def bajar():
    fuentes = {}
    fp = OUT / "_fuentes.txt"
    if fp.exists():
        for ln in fp.read_text(encoding="utf-8").splitlines():
            if " | " in ln:
                s, u = ln.split(" | ", 1)
                fuentes[s] = u
    for slug, (v, *_r) in P.items():
        dst = OUT / f"{slug}.png"
        if dst.exists() and "--todo" not in sys.argv:
            continue
        try:
            u = url_de(v)
            raw = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
            im = Image.open(io.BytesIO(raw))
            im.seek(0)
            im = im.convert("RGBA")
            im.thumbnail((1000, 1000), Image.LANCZOS)
            im.save(dst)
            fuentes[slug] = u
            print("ok", slug, im.size)
        except Exception as e:
            print("FALLO", slug, e)
    fp.write_text("\n".join(f"{s} | {fuentes[s]}" for s in P if s in fuentes) + "\n", encoding="utf-8")


def recortar():
    from rembg import remove
    for slug in RECORTAR:
        src = OUT / f"{slug}.png"
        dst = OUT / f"{slug}_rec.png"
        if not src.exists() or (dst.exists() and "--todo" not in sys.argv):
            continue
        im = remove(Image.open(src).convert("RGBA"))
        bb = im.getchannel("A").point(lambda a: 255 if a > 20 else 0).getbbox()
        if bb:
            im = im.crop(bb)
        im.save(dst)
        print("rec", slug, im.size)


def hoja():
    """previews/pegatinas_check_N.jpg: 640 px de ancho, 12 por hoja (3x4), slug + tamaño. Los _rec sobre magenta."""
    from PIL import ImageDraw, ImageFont
    try:
        f1 = ImageFont.truetype("arialbd.ttf", 12)
        f2 = ImageFont.truetype("arial.ttf", 10)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    items = []
    for slug, (v, que, juego, key, pal, tit) in P.items():
        for suf in ("", "_rec"):
            fp = OUT / f"{slug}{suf}.png"
            if fp.exists():
                items.append((fp, slug + suf, f"{que[:30]} | {juego}"))
    C, F, TW, TH = 3, 4, 213, 140
    prev = AQUI / "previews"
    prev.mkdir(exist_ok=True)
    for n in range(0, len(items), C * F):
        S = Image.new("RGB", (640, F * (TH + 30)), (40, 40, 40))
        d = ImageDraw.Draw(S)
        for i, (fp, slug, que) in enumerate(items[n:n + C * F]):
            x, y = (i % C) * TW, (i // C) * (TH + 30)
            im0 = Image.open(fp).convert("RGBA")
            w0, h0 = im0.size
            im = im0.copy()
            im.thumbnail((TW - 6, TH - 4))
            if slug.endswith("_rec"):
                bg = Image.new("RGB", im.size, (255, 0, 255))
                bg.paste(im, (0, 0), im)
                im = bg.convert("RGBA")
            S.paste(im, (x + (TW - im.width) // 2, y + 2), im)
            d.text((x + 3, y + TH + 1), slug, fill=(255, 230, 0), font=f1)
            d.text((x + 3, y + TH + 15), f"{que} {w0}x{h0}", fill=(220, 220, 220), font=f2)
        out = prev / f"pegatinas_check_{n // (C * F) + 1}.jpg"
        S.save(out, quality=88)
        print(out)


if __name__ == "__main__":
    if "--hoja" not in sys.argv or "--bajar" in sys.argv:
        bajar()
    if "--rec" in sys.argv:
        recortar()
    if "--hoja" in sys.argv:
        hoja()
