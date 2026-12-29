# Pegatinas de fo_misiones_crueles: imágenes reales de fallout.wiki. Patrón de videos/fo_24_horas/_pegatinas.py.
import io, json, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
AQUI = Path(__file__).parent
OUT = AQUI / "pegatinas"
OUT.mkdir(exist_ok=True)
_T = """p15_chris|FNV Character Chris Haversam.png|NV
p15_bright|FNV Character Jason Bright.png|NV
p15_secta|Bright Brotherhood.jpg|NV
p15_listos|Ghouls ready to fly.jpg|NV
p15_cohete|Third rocket.jpg|NV
p15_repconn|FNV Location REPCONN Test Site.png|NV
p14_puerta|Vault 34 door.png|NV
p14_cueva|The Vault 34 entrance cave.jpg|NV
p14_reactor|Vault 34 reactor.jpg|NV
p14_inundado|Exterior of a flooded room.jpg|NV
p14_oficina|Overseers office vault 34.png|NV
p14_pasillo|Vault 34 corridor.png|NV
p14_bandera|FNV NCR Flag.png|NV
p13_rex|FNV Rex Render.png|NV
p13_rex2|Rex Good Boy.jpg|NV
p13_rey|Rey.jpg|NV
p13_gibson|Old Lady Gibson.jpg|NV
p13_violetta|FNV Violetta.jpg|NV
p13_lupa|Lupa.jpg|NV
p13_henry|FNV Character Doctor Henry.png|NV
p13_king|TheKing.webp|NV
p13_final|Endscrn rx01.webp|NV
p12_walter|FNV Character Walter Phebus.png|NV
p12_ethel|FNV Character Ethel Phebus.png|NV
p12_heck|FNV Character Heck Gunderson.png|NV
p12_ted|Ted Gunderson.jpg|NV
p12_ultra|FNV Location Ultra Luxe.png|NV
p12_beef|Beyond the Beef.jpg|NV
p11_nube|Waking Cloud.jpg|NV
p11_daniel|FNVHH Character Daniel.webp|NV
p11_zion|Zion Canyon Overview 1.jpg|NV
p11_fin_nube|Nvdlc02 endingslide wakingcloud.webp|NV
p11_fin_daniel|Nvdlc02 endingslide daniel.webp|NV
p10_christine|FNVDM Character Christine (Villa Clinic).png|NV
p10_christine2|FNVDM Character Christine (Executive Suites).png|NV
p10_elijah|Father Elijah.jpg|NV
p10_holo|ElijahHolographicScreen.png|NV
p10_sierra|Sierra Madre panorama.png|NV
p10_casino|Sierra Madre Casino.jpg|NV
p9_frank|Frank Weathers.jpg|NV
p9_esposa|Mrs Weathers.jpg|NV
p9_sammy|Sammy Weathers.jpg|NV
p9_kenny|Kenny Weathers.jpg|NV
p9_runner|FNV Canyon Runner.png|NV
p9_cala|FNV Location Cottonwoon Cove.png|NV
p8_lucy|FO3 Character Lucy West.png|FO3
p8_ian|FO3 Character Ian West.png|FO3
p8_davis|FO3 Character Davis West.png|FO3
p8_matilda|FO3 Character Matilda West.png|FO3
p8_vance|FO3 Character Vance.png|FO3
p8_arefu|Arefu.jpg|FO3
p8_metro|Meresti Metro Station.jpg|FO3
p8_familia|The Family.png|FO3
p8_casa|Wests home graffiti.jpg|FO3
p7_super|Fallout Overseer Intro 2.jpg|FO1
p7_super3|Fallout Overseer Intro 3.jpg|FO1
p7_super4|FO01 Overseer Cinematic.png|FO1
p7_puerta|FO1 Location Vault 13 Entrance.webp|FO1
p7_final|VaultDwellerFO1End.png|FO1
p7_final2|FO1 Vault Dweller ending slide.png|FO1
p7_muerte|DEATH.png|FO1
p6_sierra|FO4NW Sierra P.jpg|FO4
p6_sierra2|Sierra Nuka World.jpg|FO4
p6_brad|FO4NW John-Caleb Bradberton.png|FO4
p6_cappy|CappyClue-NukaTownUSA-NukaWorld.jpg|FO4
p6_cappy2|HiddenCappy-NukaWorld.png|FO4
p5_danse|Fo4 Paladin Danse.png|FO4
p5_danse2|Danse without his Power Armor.png|FO4
p5_maxson|Fo4 Elder Maxson.png|FO4
p5_maxson2|Fo4 Arthur Maxson.png|FO4
p5_bunker|Listening Post Bravo.jpg|FO4
p5_dentro|FO4 Listening Post Bravo inside 1.png|FO4
p4_wernher|Wernher.jpg|FO3
p4_ashur|Ishmael Ashur.jpg|FO3
p4_oficina|Ashur in his office.jpg|FO3
p4_marie|Marie.jpg|FO3
p4_bebe|TP item Marie Ashur.png|FO3
p4_oso|FO3 Sniper Shack drunk teddy.jpg|FO3
p3_harold|FO3 Harold.jpg|FO3
p3_harold2|Harold2.jpg|FO3
p3_harold1|Fo1 Harold.png|FO1
p3_birch|FO3 Character Tree Father Birch.png|FO3
p3_yew|FO3 Character Sapling Yew.png|FO3
p3_oasis|Fallout3 Oasis High 0 ThX.jpg|FO3
p3_entrada|OasisFullFront.png|FO3
p2_roger|Roger Warwick.webp|FO4
p2_wally|Wally Warwick.png|FO4
p2_janey|Janey Warwick.webp|FO4
p2_june|June Warwick.webp|FO4
p2_bill|Bill Sutton.png|FO4
p2_granja|Warwick Homestead.jpg|FO4
p2_calabaza|Beeg Gourd.jpg|FO4
p1_avery|Captain Avery.jpg|FO4
p1_calavera|Real Avery, locket and What's Done is Done.jpg|FO4
p1_craneo|Skull.png|FO4
p1_muelle|FarHarborTown-FarHarbor.jpg|FO4
p1_puerto|FO4FarHarbor FarHarbor Full.jpg|FO4
p1_noche|FarHarbor-Night-FarHarbor.jpg|FO4
p1_vim|VimFactory-FarHarbor.jpg|FO4
p1_sotano|VimFactory-Basement-FarHarbor.jpg|FO4"""
P = {}
for _l in _T.splitlines():
    _s, _f, _j = _l.split("|")
    P[_s] = ("file:" + _f, _f.rsplit(".", 1)[0], _j, "", "", "")
RECORTAR = ["p13_rex"]
UA = {"User-Agent": "Mozilla/5.0"}


def url_de(v):
    if v.startswith("file:"):
        t = urllib.parse.quote("File:" + v[5:])
        q = f"https://fallout.wiki/api.php?action=query&prop=imageinfo&iiprop=url&format=json&titles={t}"
        d = json.load(urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=30))
        for p in d["query"]["pages"].values():
            return p["imageinfo"][0]["url"]
    if not v.startswith("page:"):
        return v
    t = urllib.parse.quote(v[5:])
    q = f"https://fallout.wiki/api.php?action=query&prop=pageimages&piprop=original&redirects=1&format=json&titles={t}"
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
