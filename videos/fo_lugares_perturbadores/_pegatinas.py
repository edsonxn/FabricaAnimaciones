# Baja las pegatinas (imágenes reales de Fallout Wiki) a pegatinas/<slug>.png (RGBA, lado máx. 1000 px).
# páginas de investigacion.md (fo_lugares_perturbadores, 15-dic) + páginas, sacadas por la API de la wiki (pageimages / imageinfo).
# Copia de videos/fo_nunca_f4/_pegatinas.py. Las "page:" se piden por pageimages. TODO se mira en
# previews/pegatinas_check_N.jpg (regla de identidad) antes de usarlo.
# --rec  → además recorta sin fondo (rembg) los slugs de RECORTAR como <slug>_rec.png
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
W = "https://static.wikia.nocookie.net/fallout/images/"
# slug: (url | "page:<Página>" | "file:<Archivo>", qué muestra, juego, puesto)
P = {
    # intro / gancho
    "gen_sierramadre": ("page:Sierra Madre Casino", "casino Sierra Madre", "FNV DM", "intro/16"),
    "gen_andale": ("page:Andale", "Andale", "FO3", "intro/11"),
    "gen_covenant": ("page:Covenant", "Covenant", "FO4", "intro/5"),
    # 25 Bitter Springs
    "l25_bitter": ("page:Bitter Springs", "Bitter Springs", "FNV", "25"),
    "l25_khans": ("file:Fallout New Vegas Great Khan Sign In Red Rock Canyon.jpg", "Grandes Khans", "FNV", "25"),
    "l25_casco": ("page:Great Khan armored leather", "casco/armadura Khan", "FNV", "25"),
    # 24 Charlie
    "l24_charlie": ("page:Ranger Station Charlie", "estación de rangers Charlie", "FNV", "24"),
    "l24_ranger": ("page:NCR Rangers", "rangers de la RNC", "FNV", "24"),
    "l24_mina": ("page:Frag mine (Fallout: New Vegas)", "mina de fragmentación", "FNV", "24"),
    "l24_quarry": ("page:Quarry Junction", "Quarry Junction", "FNV", "24 com"),
    # 23 Black Mountain
    "l23_black": ("page:Black Mountain", "Black Mountain", "FNV", "23"),
    "l23_tabitha": ("page:Tabitha", "Tabitha", "FNV", "23"),
    "l23_marcus": ("page:Marcus", "Marcus", "FNV", "23"),
    "l23_raul": ("page:Raul Tejada", "Raul Tejada", "FNV", "23"),
    "l23_jacobstown": ("page:Jacobstown", "Jacobstown", "FNV", "23 com"),
    # 22 Ultra-Luxe
    "l22_ultraluxe": ("page:Ultra-Luxe", "Ultra-Luxe", "FNV", "22"),
    "l22_guante": ("page:White Glove Society", "Sociedad del Guante Blanco", "FNV", "22"),
    "l22_mortimer": ("file:Mortimer.jpg", "Mortimer", "FNV", "22"),
    "l22_house": ("page:Robert House", "señor House", "FNV", "22"),
    "l22_mrnv": ("page:Mr. New Vegas", "Mr. New Vegas", "FNV", "22 com"),
    # 21 Searchlight
    "l21_searchlight": ("page:Camp Searchlight", "Campamento Searchlight", "FNV", "21"),
    "l21_ghoul": ("file:Camp Searchlight streets.jpg", "soldado RNC necrófago", "FNV", "21"),
    "l21_vulpes": ("page:Vulpes Inculta", "Vulpes Inculta", "FNV", "21/18"),
    # 20 Villa
    "l20_villa": ("file:DM Villa panorama.png", "Villa de la Sierra Madre", "FNV DM", "20"),
    "l20_nube": ("file:The Cloud.jpg", "la Nube", "FNV DM", "20"),
    "l20_fantasma": ("page:Ghost people", "gente fantasma", "FNV DM", "20"),
    # 19 Hopeville / Divide
    "l19_hopeville": ("page:Hopeville", "Hopeville", "FNV LR", "19"),
    "l19_divisoria": ("page:Divide", "la Divisoria", "FNV LR", "19"),
    "l19_marcado": ("page:Marked men", "hombres marcados", "FNV LR", "19"),
    "l19_royez": ("page:Royez", "coronel Royez", "FNV LR", "19 com"),
    "l19_magnus": ("page:Gaius Magnus", "Gaius Magnus", "FNV LR", "19 com"),
    # 18 Nipton
    "l18_nipton": ("page:Nipton", "Nipton", "FNV", "18"),
    "l18_steyn": ("page:Joseph B. Steyn", "alcalde Steyn", "FNV", "18"),
    "l18_boxcars": ("page:Boxcars", "Boxcars", "FNV", "18"),
    # 17 Fortification Hill
    "l17_fort": ("page:Fortification Hill", "Fortification Hill", "FNV", "17"),
    "l17_cesar": ("page:Caesar", "César", "FNV", "17"),
    "l17_bunker": ("page:About that bunker at Fortification Hill...", "búnker del señor House", "FNV", "17"),
    "l17_securitron": ("page:Securitron", "securitrón", "FNV", "17"),
    # 16 Casino
    "l16_sinclair": ("page:Frederick Sinclair", "Frederick Sinclair", "FNV DM", "16"),
    "l16_vera": ("page:Vera Keyes", "Vera Keyes", "FNV DM", "16"),
    "l16_dean": ("page:Dean Domino", "Dean Domino", "FNV DM", "16"),
    "l16_boveda": ("page:Sierra Madre vault", "cámara acorazada", "FNV DM", "16"),
    # 15 Zeta
    "l15_zeta": ("file:Mothership Zeta (vehicle).jpg", "nave nodriza Zeta", "FO3 MZ", "15"),
    "l15_abominacion": ("file:Abomination.png", "abominación", "FO3 MZ", "15"),
    "l15_sally": ("page:Sally (Mothership Zeta)", "Sally", "FO3 MZ", "15"),
    "l15_cinta": ("page:Alien captive recorded log", "grabaciones de cautivos", "FO3 MZ", "15"),
    # 14 The Pitt
    "l14_pitt": ("page:The Pitt (location)", "The Pitt", "FO3 Pitt", "14"),
    "l14_ashur": ("page:Ashur", "Ashur", "FO3 Pitt", "14"),
    "l14_lyons": ("page:Owyn Lyons", "Owyn Lyons", "FO3", "14"),
    "l14_trog": ("page:Trog", "trog", "FO3 Pitt", "14"),
    "l14_sandra": ("page:Sandra Kundanika", "Sandra", "FO3 Pitt", "14"),
    # 13 Tenpenny
    "l13_tenpenny": ("page:Tenpenny Tower", "Torre Tenpenny", "FO3", "13"),
    "l13_roy": ("page:Roy Phillips", "Roy Phillips", "FO3", "13"),
    # 12 Point Lookout
    "l12_sotano": ("page:Point Lookout (location)", "casa en ruinas (sótano quemado)", "FO3 PL", "12"),
    "l12_krivbeknih": ("page:Krivbeknih", "Krivbeknih", "FO3 PL", "12"),
    "l12_obadiah": ("page:Obadiah Blackhall", "Obadiah Blackhall", "FO3 PL", "12"),
    # 11 Andale
    "l11_andale": ("page:Andale", "Andale", "FO3", "11"),
    "l11_harris": ("page:Old Man Harris", "viejo Harris", "FO3", "11"),
    "l11_albondiga": ("page:Dogmeat (Fallout 3)", "Albóndiga", "FO3", "11 com"),
    # 10 Dunwich Building
    "l10_dunwich": ("page:Dunwich Building", "Edificio Dunwich", "FO3", "10"),
    "l10_obelisco": ("file:Back obelisk.jpg", "obelisco", "FO3", "10"),
    # 9 Croup
    "l9_croup": ("page:Croup Manor", "Mansión Croup", "FO4", "9"),
    "l9_theodore": ("page:Theodore Croup", "Theodore Croup", "FO4", "9"),
    # 8 Pickman
    "l8_galeria": ("page:Pickman Gallery", "Galería Pickman", "FO4", "8"),
    "l8_pickman": ("page:Pickman", "Pickman", "FO4", "8"),
    "l8_cuadro": ("file:Fo4 Pickman Painting 01.jpg", "cuadros de Pickman", "FO4", "8"),
    # 7 Grandchester
    "l7_mansion": ("page:Grandchester Mystery Mansion", "Mansión Misteriosa Grandchester", "FO4 NW", "7"),
    "l7_lucy": ("page:Lucy Grandchester", "Lucy Grandchester", "FO4 NW", "7"),
    "l7_preston": ("page:Preston Garvey", "Preston Garvey", "FO4", "7 com"),
    # 6 Med-Tek
    "l6_medtek": ("page:Med-Tek Research", "Med-Tek Research", "FO4", "6"),
    "l6_mentats": ("page:Mentats (Fallout 4)", "Mentats", "FO4", "6"),
    # 5 Covenant
    "l5_covenant": ("page:Covenant", "Covenant", "FO4", "5"),
    "l5_complejo": ("page:Compound", "el Complejo", "FO4", "5"),
    "l5_safe": ("page:SAFE test", "test SAFE", "FO4", "5"),
    # 4 HalluciGen
    "l4_hallucigen": ("page:HalluciGen, Inc.", "HalluciGen", "FO4", "4"),
    "l4_gas": ("page:HalluciGen gas", "gas de HalluciGen", "FO4", "4"),
    # 3 FEV
    "l3_fev": ("page:FEV lab", "laboratorio de FEV", "FO4", "3"),
    "l3_padre": ("page:Shaun", "Padre", "FO4", "3"),
    "l3_virgil": ("page:Brian Virgil", "Virgil", "FO4", "3"),
    "l3_supermutante": ("page:Super mutant (Fallout 4)", "supermutante", "FO4", "3"),
    # 2 Mecanista
    "l2_guarida": ("page:Mechanist's lair", "guarida del Mecanista", "FO4 Auto", "2"),
    "l2_cerebrobot": ("page:Robobrain (Fallout 4)", "cerebrobot", "FO4 Auto", "2"),
    # 1 Dunwich Borers
    "l1_borers": ("page:Dunwich Borers", "Dunwich Borers", "FO4", "1"),
    "l1_vision": ("file:Altar scene Dunwich Borers.jpg", "visión del culto", "FO4", "1"),
    # cierre
    "gen_tamriel": ("page:Vault 111", "promo (se cambia por arte de Crónicas de Tamriel)", "FO4", "cierre"),
}
RECORTAR = ["l23_tabitha", "l23_marcus", "l23_raul", "l16_sinclair", "l16_vera", "l16_dean", "l17_securitron", "l15_abominacion", "l14_trog", "l2_cerebrobot", "l3_supermutante", "l21_ghoul", "l19_marcado", "l6_mentats"]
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
            im = Image.open(io.BytesIO(raw)).convert("RGBA")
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
    """previews/pegatinas_check_N.jpg: miniatura + slug + qué es + juego (20 por hoja). Los _rec sobre damero."""
    from PIL import ImageDraw, ImageFont
    try:
        f1 = ImageFont.truetype("arialbd.ttf", 17)
        f2 = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    items = []
    for slug, (v, que, juego, ref) in P.items():
        for suf in ("", "_rec"):
            fp = OUT / f"{slug}{suf}.png"
            if fp.exists():
                items.append((fp, slug + suf, que, f"{juego} · R{ref}"))
    C, F, TW, TH = 5, 4, 340, 230
    prev = AQUI / "previews"
    for n in range(0, len(items), C * F):
        S = Image.new("RGB", (C * TW, F * (TH + 50)), (40, 40, 40))
        d = ImageDraw.Draw(S)
        for i, (fp, slug, que, jr) in enumerate(items[n:n + C * F]):
            x, y = (i % C) * TW, (i // C) * (TH + 50)
            im = Image.open(fp).convert("RGBA")
            im.thumbnail((TW - 10, TH - 6))
            if slug.endswith("_rec"):
                bg = Image.new("RGB", im.size, (255, 0, 255))
                bg.paste(im, (0, 0), im)
                im = bg.convert("RGBA")
            S.paste(im, (x + (TW - im.width) // 2, y + 3), im)
            d.text((x + 4, y + TH + 2), slug, fill=(255, 230, 0), font=f1)
            d.text((x + 4, y + TH + 24), f"{que[:38]} | {jr}", fill=(220, 220, 220), font=f2)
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
