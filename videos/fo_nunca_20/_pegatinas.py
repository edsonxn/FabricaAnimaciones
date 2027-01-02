# Pegatinas de fo_nunca_20: imágenes reales de fallout.wiki. Patrón de videos/fo_24_horas/_pegatinas.py.
import io, json, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
AQUI = Path(__file__).parent
OUT = AQUI / "pegatinas"
OUT.mkdir(exist_ok=True)
_T = """i_dean|FNVDM Dean Domino CA.jpg|NV
p1_dean|DeanDomino.png|NV
p1_cartel|FNV Dean Domino Poster.png|NV
p1_vaso|FNV Dean Domino w glass.png|NV
p1_fin|Nvdlc01 eg dean.webp|NV
p1_sinclair|FONVDM Frederick Sinclair.png|NV
p1_teatro|The Tampico.jpg|NV
p1_famosos|Sierra Madre celebrities.jpg|NV
p19_robot|Button Gwinnett.jpg|FO3
p19_peluca|Buttons wig.png|FO3
p19_abraham|FO3 Character Abraham Washington.png|FO3
p19_tesoros|FO3 Ab Wash looking at his treasures.jpg|FO3
p19_archivos|National Archives.jpg|FO3
p19_dentro|MoH Rotunda.jpg|FO3
p17_travis|Fo4Travis Miles.jpg|FO4
p17_scarlett|Fo4Scarlett.webp|FO4
p17_vadim|FO4 Bobrov Vadim.jpg|FO4
p17_sheng|Sheng Kawolski.png|FO4
p17_radio|DiamondSignDCR01.png|FO4
p15_crowley|FO3 Character Mister Crowley.png|FO3
p15_armado|FO3 Crowley in the power armor.jpg|FO3
p15_dukov|FO3 Character Dukov.png|FO3
p15_ted|FO3 Character Ted Strayer.png|FO3
p15_tenpenny|FO3 Character Allistair Tenpenny.png|FO3
p15_dave|FO3 Character Dave.png|FO3
p15_fuerte|Fort Constantine.jpg|FO3
p15_t51|T-51b stasis.png|FO3
p15_underworld|FO3 121021 Locations 12.jpg|FO3
p15_roy|FO3 Character Roy Phillips.png|FO3
p13_museo|MuseumofWitchcraft-Fallout4.jpg|FO4
p13_huevo|Pristine Deathclaw Egg.png|FO4
p13_wellingham|Wellingham.png|FO4
p13_madre|Non-hostile Deathclaw.jpg|FO4
p13_cinta|Sergeant Lee Holotape.png|FO4
p11_simms|FO3 Character Lucas Simms.png|FO3
p11_harden|FO3 Character Harden Simms.png|FO3
p11_burke|FO3 Character Mister Burke.png|FO3
p11_duelo|Mr. Burke draws down on Lucas Simms.jpg|FO3
p11_casa|Lucas Simms' House.jpg|FO3
p9_veronica|FNV Character Veronica.png|NV
p9_cuidar|I Could Make You Care.jpg|NV
p9_fin|Endscrn vr01.webp|NV
p9_bunker|FNV Location Hidden Valley.png|NV
p9_todd|FNV Paladin Todd.jpg|NV
p8_cisne|FO4 Location Swan Boat.jpg|FO4
p8_cisne2|FO4 Location Swan Up Close.jpg|FO4
p8_sale|Swan-emerging.jpg|FO4
p8_grita|Swan shouting.jpg|FO4
p8_log1|Experiment log J-32 day 1 and 6.jpg|FO4
p8_log2|Experiment log J-32 day 21.jpg|FO4
p8_estanque|Swan's Pond.webp|FO4
p7_dave|FO3 Location Republic of Dave.webp|FO3
p7_capitolio|FO3 Location Republic of Dave Capitol Building Exterior.webp|FO3
p7_rosie|FO3 Character Rosie.png|FO3
p7_bob|FO3 Character Bob.png|FO3
p7_eleccion|Election Day.jpg|FO3
p7_olney|Old Olney.jpg|FO3
p6_agatha|Agatha.jpg|FO3
p6_cerca|Agatha Closeup.jpg|FO3
p6_violin|Soil Straviadius out of case.png|FO3
p6_estuche|Stradivarius and case.png|FO3
p6_refugio|Vault 92 exterior.jpg|FO3
p6_fin|FO3 Ending B03BIK 01.webp|FO3
s_lorenzo|Lorenzo Cabot.jpg|FO4
s_casa|FO4 Cabot House front.jpg|FO4
s_suero|FO4 Consumable Mysterious Serum.webp|FO4
p5_oswald|FO4NW Oswald the Outrageous.png|FO4
p5_castillo|FO4 NW OswaldTheOutrageous in castle.png|FO4
p5_ghoul|FO4 NW OswaldTheOutrageous with ghoul.png|FO4
p5_parque|NukaWorld Kiddie Kingdom entrance.png|FO4
p5_sombrero|FO4 NW OswaldsTophat.png|FO4
p5_espada|Fo4Sword of Wonders.png|FO4
p5_brad|FO4NW Bradberton Overview.jpg|FO4
p5_cinta|FO4NW Bradberton Rachels Holotape.png|FO4
p4_sydney|FO3 Character Sydney.png|FO3
p4_hotel|Statesman Hotel roof.jpg|FO3
p4_hotel2|Statesman Hotel corner.jpg|FO3
p4_nota|MoonbeamNoteShot.jpg|FO3
p4_arma|FO3 Weapon 10mm Submachine Gun.webp|FO3
p3_dara|FO4NW Dara Hubbell.png|FO4
p3_dara2|Dara Hubbell stargazing.png|FO4
p3_nave|FO4NW Nuka-World Junkyard UFO 04.jpg|FO4
p3_hub|FO4NW Nuka-World Junkyard Trip To The Stars Hubologists.png|FO4
p3_nucleo|Fo4 fusion core.png|FO4
p2_arlen|Arlen Glass.jpg|FO4
p2_poni|Fo4 Giddyup Buttercup.png|FO4
p2_cabeza|Giddyup buttercup head.png|FO4
p2_piezas|Giddyup buttercup toy parts.png|FO4
p2_sede|WilsonAtomatoysFrontSign.jpg|FO4
p2_cinta|FO4 Marlene's holotape.png|FO4
p2_slog|The Slog.jpg|FO4
p2_anuncio|GiddyupButtercupAd.png|FO4
c_chapa|Bottlecap.png|FO4
p20_max|Max FNV.jpg|NV
p20_stacey|FNV Stacey.jpg|NV
p20_pistola|Euclid's C-Findercropped1.png|NV
p18_dhatri|Major Dhatri.jpg|NV
p18_violet|Violet.jpg|NV
p18_nephi|Driver Nephi.jpg|NV
p18_cook|FNV Cook-Cook.jpg|NV
p16_ricky|NPC HH Ricky.png|NV
p16_jed|Jed Masterson.jpg|NV
p14_sede|FNV Location Sunset Sarsaparilla Headquarters.png|NV
p14_festus|FNV Sunsass hq festus.jpg|NV
p14_marks|Allen Marks ingame.jpg|NV
p14_estrella|Starbottlecap.png|NV
p14_pew|Pew Pew.png|NV
p12_tab|FNV Character Tabitha.png|NV
p12_rhonda|Rhonda.jpg|NV
p10_mobius|Doctor Mobius.jpg|NV
p10_escorpion|Robo-Scorpion.png|NV
p10_fin|Nvdlc03 endingslide mobius.webp|NV"""
P = {}
for _l in _T.splitlines():
    _s, _f, _j = _l.split("|")
    P[_s] = ("file:" + _f, _f.rsplit(".", 1)[0], _j, "", "", "")
RECORTAR = []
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
    C, F, TW, TH = 8, 6, 213, 150
    prev = AQUI / "previews"
    prev.mkdir(exist_ok=True)
    for n in range(0, len(items), C * F):
        S = Image.new("RGB", (C * TW, F * (TH + 30)), (40, 40, 40))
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
