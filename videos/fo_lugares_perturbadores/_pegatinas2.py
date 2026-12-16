# 2.ª tanda de pegatinas (15-dic): capturas del propio artículo de cada lugar en Fallout Wiki (prop=images), hasta 3 por lugar.
# Salen como pegatinas/x<puesto>_<k>.png y se miran en previews/pegatinas2_check_N.jpg antes de usarlas (regla de identidad).
import io
import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
OUT = AQUI / "pegatinas"
UA = {"User-Agent": "Mozilla/5.0"}
API = "https://fallout.fandom.com/api.php?format=json&"
LUGARES = {
    "25": "Bitter Springs", "24": "Ranger Station Charlie", "23": "Black Mountain", "22": "Ultra-Luxe",
    "21": "Camp Searchlight", "20": "Villa", "19": "Hopeville", "18": "Nipton", "17": "The Fort",
    "16": "Sierra Madre Casino", "15": "Zeta", "14": "The Pitt (location)", "13": "Tenpenny Tower",
    "12": "Point Lookout (location)", "11": "Andale", "10": "Dunwich Building", "9": "Croup Manor",
    "8": "Pickman Gallery", "7": "Grandchester Mystery Mansion", "6": "Med-Tek Research", "5": "Covenant",
    "4": "HalluciGen, Inc.", "3": "Institute", "2": "Mechanist's lair", "1": "Dunwich Borers",
}
FUERA = re.compile(r"(icon|map|loc\b|loc\.|marker|logo|fo76|gametitle|\.svg|\.ogg|\.gif|ui_|_ui|bobblehead|magazine|"
                   r"holotape|caps stash|lunchbox|quantum|safe |cooking|chemistry|workbench|weapon|armor|sign|perk|"
                   r"concept|amazon|season|tv )", re.I)


def q(params):
    return json.load(urllib.request.urlopen(urllib.request.Request(API + params, headers=UA), timeout=30))


def main():
    fuentes = OUT / "_fuentes2.txt"
    lineas = []
    hechos = []
    for n, pag in LUGARES.items():
        d = q("action=query&prop=images&imlimit=80&redirects=1&titles=" + urllib.parse.quote(pag))
        ims = []
        for p in d["query"]["pages"].values():
            ims = [i["title"][5:] for i in p.get("images", [])]
        ims = [i for i in ims if i.lower().endswith((".jpg", ".png", ".jpeg")) and not FUERA.search(i)]
        k = 0
        for nombre in ims:
            if k >= 3:
                break
            try:
                info = q("action=query&prop=imageinfo&iiprop=url|size&titles=" + urllib.parse.quote("File:" + nombre))
                ii = list(info["query"]["pages"].values())[0]["imageinfo"][0]
                if ii["width"] < 500:
                    continue
                raw = urllib.request.urlopen(urllib.request.Request(ii["url"], headers=UA), timeout=40).read()
                im = Image.open(io.BytesIO(raw)).convert("RGBA")
                im.thumbnail((1000, 1000), Image.LANCZOS)
                k += 1
                slug = f"x{n}_{k}"
                im.save(OUT / f"{slug}.png")
                lineas.append(f"{slug} | {ii['url']} | {nombre}")
                hechos.append((slug, nombre, pag))
                print("ok", slug, nombre)
            except Exception as e:
                print("FALLO", n, nombre, e)
    fuentes.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    # hoja de revisión
    try:
        f1, f2 = ImageFont.truetype("arialbd.ttf", 17), ImageFont.truetype("arial.ttf", 13)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    C, F, TW, TH = 5, 4, 340, 220
    for b in range(0, len(hechos), C * F):
        S = Image.new("RGB", (C * TW, F * (TH + 46)), (40, 40, 40))
        dr = ImageDraw.Draw(S)
        for i, (slug, nombre, pag) in enumerate(hechos[b:b + C * F]):
            x, y = (i % C) * TW, (i // C) * (TH + 46)
            im = Image.open(OUT / f"{slug}.png").convert("RGB")
            im.thumbnail((TW - 10, TH - 6))
            S.paste(im, (x + (TW - im.width) // 2, y + 3))
            dr.text((x + 4, y + TH + 2), f"{slug} · {pag}", fill=(255, 230, 0), font=f1)
            dr.text((x + 4, y + TH + 24), nombre[:48], fill=(220, 220, 220), font=f2)
        out = AQUI / "previews" / f"pegatinas2_check_{b // (C * F) + 1}.jpg"
        S.save(out, quality=86)
        print(out)


if __name__ == "__main__":
    main()
