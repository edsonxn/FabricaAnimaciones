# Baja las pegatinas (imágenes reales de Fallout Wiki) a pegatinas/<slug>.png (RGBA, lado máx. 1000 px).
# URLs de investigacion.md (fo_nv_enemigos, 10-dic) + páginas, sacadas por la API de la wiki (pageimages / imageinfo).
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
    "gen_blackmountain": ("page:Black Mountain", "Black Mountain (antena)", "FNV", "intro"),
    "gen_wildwasteland": ("page:Wild Wasteland", "rasgo Yermo Salvaje", "FNV", "12/4/1"),
    # 15 rey acechador del lago
    "e15_rey": ("file:Lakelurk king.png", "rey acechador del lago", "FNV", "15"),
    "e15_cueva": ("page:Camp Guardian caves", "cuevas de Camp Guardian", "FNV", "15"),
    # 14 Supervisora
    "e14_supervisora": ("file:Vault 34 Overseer.png", "Supervisora del Refugio 34", "FNV", "14"),
    "e14_refugio": ("page:Vault 34", "Refugio 34", "FNV", "14"),
    # 13 geco de fuego legendario
    "e13_geco": ("file:LegendaryFireGecko.png", "geco de fuego legendario", "FNV", "13"),
    "e13_cueva": ("page:Fire Root Cavern", "caverna Fire Root", "FNV", "13"),
    "e13_gnomo": ("page:Evil gnome", "gnomo malvado", "FNV", "13"),
    # 12 roedores
    "e12_rata": ("page:Giant rat (Fallout: New Vegas)", "rata gigante (genérica)", "FNV", "12"),
    "e12_cueva": ("page:Broc flower cave", "cueva Broc Flower", "FNV", "12"),
    # 11 hormiga reina
    "e11_reina": ("file:Giant ant queen.png", "hormiga gigante reina", "FNV", "11"),
    "e11_hormiguero": ("page:Ant mound", "hormiguero", "FNV", "11"),
    # 10 Espécimen 73
    "e10_cazador": ("file:Cazador.png", "cazador (genérico)", "FNV OWB", "10"),
    "e10_lab": ("page:Z-14 Pepsinae DNA splicing lab", "laboratorio Z-14", "FNV OWB", "10"),
    "e10_oscilador": ("page:Atomic-valence tri-radii-oscillator", "oscilador triradial", "FNV OWB", "10"),
    # 9 reina excarvadora
    "e9_excarvador": ("file:Tunneler.png", "excarvador (genérico)", "FNV LR", "9"),
    "e9_cueva": ("page:Cave of the Abaddon", "Cueva del Abaddon", "FNV LR", "9"),
    # 8 acechador nocturno legendario
    "e8_acechador": ("file:LegendaryNightstalker.png", "acechador nocturno legendario", "FNV", "8"),
    "e8_cueva": ("page:Bloodborne Cave", "Bloodborne Cave", "FNV", "8"),
    "e8_amigo": ("page:Animal Friend (Fallout: New Vegas)", "Amigo de los animales", "FNV", "8"),
    # 7 mutascorpius reina
    "e7_reina": ("file:Giant radscorpion.png", "mutascorpius gigante (imagen de la reina en la wiki)", "FNV", "7"),
    "e7_madriguera": ("page:Scorpion burrow", "madriguera sin marcador", "FNV", "7"),
    "e7_corvega": ("page:Corvega sedan", "Corvega", "FO", "7"),
    "e7_albino": ("page:Albino radscorpion", "mutascorpio albino (FO3)", "FO3 BS", "7 com"),
    # 6 Ironbelly
    "e6_ironbelly": ("file:Ironbelly.jpg", "Ironbelly", "FNV OWB", "6"),
    "e6_hacha": ("page:Protonic inversal throwing axe", "hacha arrojadiza de inversión protónica", "FNV OWB", "6"),
    # 5 arnés Y-17
    "e5_arnes": ("file:Y-17 master trauma harness.jpg", "arnés Y-17 (Harris)", "FNV OWB", "5"),
    "e5_k9000": ("page:K9000 cyberdog gun", "pistola K9000", "FNV OWB", "5"),
    # 4 atracadoras de Maud
    "e4_abuelas": ("file:Mauds Muggers.jpg", "atracadoras de Maud", "FNV", "4"),
    "e4_cerulean": ("page:Cerulean Robotics", "Cerulean Robotics", "FNV", "4"),
    "e4_mrnewvegas": ("page:Mr. New Vegas", "Mr. New Vegas", "FNV", "4 com"),
    "e4_house": ("page:Robert House", "señor House", "FNV", "4 com"),
    # 3 fantasma de Ella
    "e3_fantasma": ("file:GhostofShe.jpg", "el fantasma de Ella", "FNV HH", "3"),
    "e3_datura": ("page:Sacred datura root", "raíz de datura sagrada", "FNV HH", "3"),
    "e3_sawyer": ("page:Joshua Sawyer", "Josh Sawyer", "real", "3"),
    "e3_zion": ("page:Zion Canyon", "cañón Zion", "FNV HH", "3"),
    # 2 Royez / Gaius Magnus
    "e2_royez": ("file:Royez.png", "coronel Royez", "FNV LR", "2"),
    "e2_magnus": ("file:Gaius Magnus.jpg", "Gaius Magnus", "FNV LR", "2"),
    "e2_sierra": ("page:Scorched Sierra power armor", "servoarmadura Sierra Abrasada", "FNV LR", "2"),
    "e2_ulises": ("page:Ulysses", "Ulises", "FNV LR", "2"),
    "e2_long15": ("page:Long 15", "Long 15", "FNV LR", "2"),
    # 1 alienígenas
    "e1_alien": ("page:Alien (Fallout: New Vegas)", "alienígena de NV", "FNV", "1"),
    "e1_blaster": ("page:Alien blaster (Fallout: New Vegas)", "bláster alienígena", "FNV", "1"),
    "e1_ycs": ("page:YCS/186", "rifle Gauss YCS/186", "FNV", "1"),
    "e1_zeta": ("page:Mothership Zeta (add-on)", "Mothership Zeta", "FO3", "1"),
}
RECORTAR = ["e15_rey", "e14_supervisora", "e13_geco", "e11_reina", "e8_acechador", "e6_hacha", "e5_k9000",
            "e2_sierra", "e1_blaster", "e1_ycs", "e10_oscilador", "e7_corvega"]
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
