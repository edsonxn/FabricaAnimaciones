# Pegatinas de fo_secretos_15: imágenes reales de fallout.wiki. Patrón de videos/fo_24_horas/_pegatinas.py.
import io, json, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
AQUI = Path(__file__).parent
OUT = AQUI / "pegatinas"
OUT.mkdir(exist_ok=True)
P = {
    "p3_guarida": ("file:Goodneighbor-MemoryDen-Fallout4.jpg", "Guarida de los Recuerdos", "FO4", "", "", ""),
    "p2_goodneighbor": ("file:Goodneighbor-Fallout4.jpg", "Goodneighbor", "FO4", "", "", ""),
    "p2_covenant": ("file:Covenant.jpg", "Covenant", "FO4", "", "", ""),
    'p15_fabrica': ('file:HH Tools factory.jpg', 'HH Tools factory', 'NV', "", "", ""),
    'p15_entrada': ('file:HH Tools entrance.jpg', 'HH Tools entrance', 'NV', "", "", ""),
    'p15_oficina': ('file:AnthonyHousesOffice.jpg', 'AnthonyHousesOffice', 'NV', "", "", ""),
    'p15_letrero': ('file:FNV HHT sign.png', 'FNV HHT sign', 'NV', "", "", ""),
    'p15_torreta': ('file:FNV Location H&H Tools.png', 'FNV Location H&H Tools', 'NV', "", "", ""),
    'p14_chance': ('file:Chance all roads.jpg', 'Chance all roads', 'NV', "", "", ""),
    'p14_tumba': ('file:Chances grave.jpg', 'Chances grave', 'NV', "", "", ""),
    'p14_tumba2': ('file:CloseupChance.jpg', 'CloseupChance', 'NV', "", "", ""),
    'p14_loc': ('file:Chances grave loc.jpg', 'Chances grave loc', 'NV', "", "", ""),
    'p14_cuchillo': ('file:CombatKnifeUniqueFNV.png', 'CombatKnifeUniqueFNV', 'NV', "", "", ""),
    'p13_remolque': ('file:FNV Lone Wolf camper rv 1.jpg', 'FNV Lone Wolf camper rv 1', 'NV', "", "", ""),
    'p13_remolque2': ('file:FNV Lone Wolf camper rv 3.jpg', 'FNV Lone Wolf camper rv 3', 'NV', "", "", ""),
    'p13_pintada': ('file:LWR graffiti.jpg', 'LWR graffiti', 'NV', "", "", ""),
    'p13_fuera': ('file:Keep out radio.jpg', 'Keep out radio', 'NV', "", "", ""),
    'p13_dentro': ('file:LW Radio interior.jpg', 'LW Radio interior', 'NV', "", "", ""),
    'p13_wild': ('file:Lone Wolf Radio.jpg', 'Lone Wolf Radio', 'NV', "", "", ""),
    'p12_drifter': ('file:Lonesome Drifter.jpg', 'Lonesome Drifter', 'NV', "", "", ""),
    'p12_guitarra': ('file:Lonesome Drifter with guitar.jpg', 'Lonesome Drifter with guitar', 'NV', "", "", ""),
    'p12_aces': ('file:Lonesome Drifter Aces.jpg', 'Lonesome Drifter Aces', 'NV', "", "", ""),
    'p12_anuncio': ('file:Sunset Sars Billboard El Dorado Lake.jpg', 'Sunset Sars Billboard El Dorado Lake', 'NV', "", "", ""),
    'p12_magnum': ('file:MysteriousMagnum.png', 'MysteriousMagnum', 'NV', "", "", ""),
    'p12_forastero': ('file:Mysterious Stranger.png', 'Mysterious Stranger', 'NV', "", "", ""),
    'p12_sawyer': ('file:Josh Sawyer GDC 2025.jpg', 'Josh Sawyer GDC 2025', 'NV', "", "", ""),
    'p11_rancho': ('file:Wolfhorn farmhouse exterior.jpg', 'Wolfhorn farmhouse exterior', 'NV', "", "", ""),
    'p11_loc': ('file:FNV Location Wolfhorn Ranch.png', 'FNV Location Wolfhorn Ranch', 'NV', "", "", ""),
    'p11_tumba': ('file:Ulysses grave.jpg', 'Ulysses grave', 'NV', "", "", ""),
    'p11_dentro': ('file:Wolfhorn Ranch interior.jpg', 'Wolfhorn Ranch interior', 'NV', "", "", ""),
    'p11_cuchilla': ('file:Chopper WR.jpg', 'Chopper WR', 'NV', "", "", ""),
    'p11_ulises': ('file:Ulysses profile.jpg', 'Ulysses profile', 'NV', "", "", ""),
    'p10_elijah': ('file:Father Elijah.jpg', 'Father Elijah', 'NV', "", "", ""),
    'p10_holo': ('file:ElijahHolographicScreen.png', 'ElijahHolographicScreen', 'NV', "", "", ""),
    'p10_boveda': ('file:Sierra Madre vault.jpg', 'Sierra Madre vault', 'NV', "", "", ""),
    'p10_final': ('file:Nvdlc01 eg playerelijahteam.webp', 'Nvdlc01 eg playerelijahteam', 'NV', "", "", ""),
    'p10_intro': ('file:Nvdlc01 eg introelijah.webp', 'Nvdlc01 eg introelijah', 'NV', "", "", ""),
    'p9_three': ('file:FO3 Character Three Dog.png', 'FO3 Character Three Dog', 'FO3', "", "", ""),
    'p9_plaza': ('file:GNR Building Plaza.png', 'GNR Building Plaza', 'FO3', "", "", ""),
    'p9_estudio': ('file:GNR studios interior.png', 'GNR studios interior', 'FO3', "", "", ""),
    'p9_entrada': ('file:GNR building entrance.png', 'GNR building entrance', 'FO3', "", "", ""),
    'p8_dashwood': ('file:FO3 Character Herbert Dashwood.png', 'FO3 Character Herbert Dashwood', 'FO3', "", "", ""),
    'p8_argyle': ('file:FO3 Character Argyle.png', 'FO3 Character Argyle', 'FO3', "", "", ""),
    'p8_roca': ('file:Rockopolis.png', 'Rockopolis', 'FO3', "", "", ""),
    'p8_dia': ('file:Rockopolis Mid-distance-Day.jpg', 'Rockopolis Mid-distance-Day', 'FO3', "", "", ""),
    'p8_cabezon': ('file:Rockopolis Unarmed bobblehead.jpg', 'Rockopolis Unarmed bobblehead', 'FO3', "", "", ""),
    'p8_torre': ('file:Fo3 Tenpenny Tower.jpg', 'Fo3 Tenpenny Tower', 'FO3', "", "", ""),
    'p8_suite': ("file:Herbert Daring Dashwood's suite.jpg", "Herbert Daring Dashwood's suite", 'FO3', "", "", ""),
    'p7_burke': ('file:FO3 Character Mister Burke.png', 'FO3 Character Mister Burke', 'FO3', "", "", ""),
    'p7_simms': ('file:Mr. Burke draws down on Lucas Simms.jpg', 'Mr. Burke draws down on Lucas Simms', 'FO3', "", "", ""),
    'p7_moriarty': ('file:FO3 Character Colin Moriarty.png', 'FO3 Character Colin Moriarty', 'FO3', "", "", ""),
    'p7_cantina': ('file:Moriarty outside saloon.png', 'Moriarty outside saloon', 'FO3', "", "", ""),
    'p7_nota': ('file:Note.png', 'Note', 'FO3', "", "", ""),
    'p6_iglesia': ('file:Fo4forgotchurchextern.png', 'Fo4forgotchurchextern', 'FO4', "", "", ""),
    'p6_duelo': ('file:Fo4 forgotten church duel.webp', 'Fo4 forgotten church duel', 'FO4', "", "", ""),
    'p5_red': ('file:RedTourette.png', 'RedTourette', 'FO4', "", "", ""),
    'p5_tom': ('file:Tower Tom.png', 'Tower Tom', 'FO4', "", "", ""),
    'p5_cerveceria': ('file:Beantown Brewery.jpg', 'Beantown Brewery', 'FO4', "", "", ""),
    'p5_almacen': ('file:FO4 Federal ration stockpile exterior 1.png', 'FO4 Federal ration stockpile exterior 1', 'FO4', "", "", ""),
    'p5_almacen2': ('file:FO4 Federal ration stockpile interior 1.png', 'FO4 Federal ration stockpile interior 1', 'FO4', "", "", ""),
    'p4_fantasma': ('file:FensStreetPhantom-Fallout4.jpg', 'FensStreetPhantom-Fallout4', 'FO4', "", "", ""),
    'p4_c1': ('file:FensStreetSewer-Body1-Fallout4.png', 'FensStreetSewer-Body1-Fallout4', 'FO4', "", "", ""),
    'p4_c2': ('file:FensStreetSewer-Body2-Fallout4.jpg', 'FensStreetSewer-Body2-Fallout4', 'FO4', "", "", ""),
    'p4_a': ('file:FensStreetSewer1-Fallout4.jpg', 'FensStreetSewer1-Fallout4', 'FO4', "", "", ""),
    'p4_b': ('file:FensStreetSewer2-Fallout4.jpg', 'FensStreetSewer2-Fallout4', 'FO4', "", "", ""),
    'p4_carriolas': ('file:FensStreetSewer-Strollers-Fallout4.png', 'FensStreetSewer-Strollers-Fallout4', 'FO4', "", "", ""),
    'p4_cinta': ('file:FO4 Dear Detective 1 holotape.png', 'FO4 Dear Detective 1 holotape', 'FO4', "", "", ""),
    'p3_deacon': ('file:Fallout-4-deacon.jpg', 'Fallout-4-deacon', 'FO4', "", "", ""),
    'p3_guardia': ('file:Deacon-DC Security-Diamond-City.jpg', 'Deacon-DC Security-Diamond-City', 'FO4', "", "", ""),
    'p3_vago': ('file:Deacon-Drifter-Goodneighbor.jpg', 'Deacon-Drifter-Goodneighbor', 'FO4', "", "", ""),
    'p3_caravana': ('file:Deacon-Caravan Worker-Bunker Hill.jpg', 'Deacon-Caravan Worker-Bunker Hill', 'FO4', "", "", ""),
    'p3_sin': ('file:Deacon No Glasses.png', 'Deacon No Glasses', 'FO4', "", "", ""),
    'p2_cuervo': ('file:FO4 Crow.png', 'FO4 Crow', 'FO4', "", "", ""),
    'p2_vigilante': ('file:FO4 Watcher Crow.png', 'FO4 Watcher Crow', 'FO4', "", "", ""),
    'p2_cuervos': ('file:Fallout 4 Crows.jpg', 'Fallout 4 Crows', 'FO4', "", "", ""),
    'p2_oficina': ('file:Institute-SRBReclamationChambers-Fallout4.jpg', 'Institute-SRBReclamationChambers-Fallout4', 'FO4', "", "", ""),
    'p1_vagon': ('file:View tram car.jpg', 'View tram car', 'FO3', "", "", ""),
    'p1_linea': ('file:Broken Steel Presdential Metro Line.jpg', 'Broken Steel Presdential Metro Line', 'FO3', "", "", ""),
    'p1_metro1': ('file:Presidential metro1.jpg', 'Presidential metro1', 'FO3', "", "", ""),
    'p1_metro2': ('file:Presidential metro2.jpg', 'Presidential metro2', 'FO3', "", "", ""),
    'p1_metro3': ('file:Presidential metro3.jpg', 'Presidential metro3', 'FO3', "", "", ""),
    'p1_metro5': ('file:Presidential metro5.jpg', 'Presidential metro5', 'FO3', "", "", ""),
    'p1_margot': ('file:Margot.jpg', 'Margot', 'FO3', "", "", ""),
    'p1_estacion': ('file:Terminal station MARGOT.jpg', 'Terminal station MARGOT', 'FO3', "", "", ""),
    'p1_interior': ('file:FO3 BS PresMetro03 Interior.png', 'FO3 BS PresMetro03 Interior', 'FO3', "", "", ""),
    'p1_adams': ('file:Broken Steel base.jpg', 'Broken Steel base', 'FO3', "", "", ""),
}
RECORTAR = ["p14_cuchillo","p12_magnum","p9_three","p8_dashwood","p8_argyle","p7_burke","p7_moriarty","p2_cuervo","p2_vigilante","p5_red","p5_tom","p10_elijah","p12_guitarra","p1_vagon"]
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
