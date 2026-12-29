# Pegatinas de fo_malvados_15: imágenes reales de fallout.wiki. Patrón de videos/fo_24_horas/_pegatinas.py.
import io, json, sys, urllib.parse, urllib.request
from pathlib import Path
from PIL import Image
AQUI = Path(__file__).parent
OUT = AQUI / "pegatinas"
OUT.mkdir(exist_ok=True)
P = {
    'p15_jeannie': ('file:Jeannie May Crawford.jpg', 'Jeannie May Crawford', 'NV', '', '', ''),
    'p15_boone': ('file:FNV Character Boone.png', 'FNV Character Boone', 'NV', '', '', ''),
    'p15_recibo': ('file:Novac motel lobby Bill of sale.jpg', 'Novac motel lobby Bill of sale', 'NV', '', '', ''),
    'p15_motel': ('file:FNV Location Dino Dee-lite Motel 01.webp', 'FNV Location Dino Dee-lite Motel 01', 'NV', '', '', ''),
    'p15_mostrador': ('file:DDL front desk.jpg', 'DDL front desk', 'NV', '', '', ''),
    'p15_dinky': ('file:FNV Novac Dinky T Rex side view.jpg', 'FNV Novac Dinky T Rex side view', 'NV', '', '', ''),
    'p15_noche': ('file:FNV Novac courtyard overview.jpg', 'FNV Novac courtyard overview', 'NV', '', '', ''),
    'p15_boina': ('file:FNV Headwear 1st Recon Beret.webp', 'FNV Headwear 1st Recon Beret', 'NV', '', '', ''),
    'p14_alice': ('file:FNV Character Alice McLafferty.png', 'FNV Character Alice McLafferty', 'NV', '', '', ''),
    'p14_cass': ('file:Rose of Sharon Cassidy.jpg', 'Rose of Sharon Cassidy', 'NV', '', '', ''),
    'p14_cass2': ('file:Cass at the bar.jpg', 'Cass at the bar', 'NV', '', '', ''),
    'p14_cassidy': ('file:FNV Location Cassidy Caravans Wreckage.png', 'FNV Location Cassidy Caravans Wreckage', 'NV', '', '', ''),
    'p14_griffin': ('file:FNV Location Griffin Wares Sacked Caravan.png', 'FNV Location Griffin Wares Sacked Caravan', 'NV', '', '', ''),
    'p14_dunn': ('file:FNV Location Durable Dunn Caravan.png', 'FNV Location Durable Dunn Caravan', 'NV', '', '', ''),
    'p14_prueba': ('file:Evidence at the crime scene.png', 'Evidence at the crime scene', 'NV', '', '', ''),
    'p14_gloria': ('file:FNV Character Gloria Van Graff.png', 'FNV Character Gloria Van Graff', 'NV', '', '', ''),
    'p14_campo': ('file:FNV Location Crimson Caravan.png', 'FNV Location Crimson Caravan', 'NV', '', '', ''),
    'p14_oficina': ('file:Crimson Caravan main office.jpg', 'Crimson Caravan main office', 'NV', '', '', ''),
    'p14_ede': ('file:ED-E left.png', 'ED-E left', 'NV', '', '', ''),
    'p13_curtis': ('file:FNV Character Capt. Ronald Curtis.png', 'FNV Character Capt. Ronald Curtis', 'NV', '', '', ''),
    'p13_hsu': ('file:FNV Character Col. James Hsu.png', 'FNV Character Col. James Hsu', 'NV', '', '', ''),
    'p13_mccarran': ('file:Camp McCarran Exterior.webp', 'Camp McCarran Exterior', 'NV', '', '', ''),
    'p13_torre': ('file:NVTower1.png', 'NVTower1', 'NV', '', '', ''),
    'p13_torre2': ('file:NVTower2.png', 'NVTower2', 'NV', '', '', ''),
    'p13_torre3': ('file:NVTower3.png', 'NVTower3', 'NV', '', '', ''),
    'p13_crenshaw': ('file:Davy Crenshaw.jpg', 'Davy Crenshaw', 'NV', '', '', ''),
    'p13_terminal': ('file:Nv mccarran terminal02.webp', 'Nv mccarran terminal02', 'NV', '', '', ''),
    'p12_nero': ('file:Nero.jpg', 'Nero', 'NV', '', '', ''),
    'p12_nero2': ('file:Nero proper.png', 'Nero proper', 'NV', '', '', ''),
    'p12_sal': ('file:Big Sal.jpg', 'Big Sal', 'NV', '', '', ''),
    'p12_clanden': ('file:Clanden.jpg', 'Clanden', 'NV', '', '', ''),
    'p12_gomorra': ('file:Gomorrah.jpg', 'Gomorrah', 'NV', '', '', ''),
    'p12_ultra': ('file:FNV Location Ultra Luxe.png', 'FNV Location Ultra Luxe', 'NV', '', '', ''),
    'p12_cesar': ('file:FNV Caesar infobox.jpg', 'FNV Caesar infobox', 'NV', '', '', ''),
    'p12_moneda': ('file:FNV Legion golden coin.png', 'FNV Legion golden coin', 'NV', '', '', ''),
    'p11_lanius': ('file:FNV Lanius.jpg', 'FNV Lanius', 'NV', '', '', ''),
    'p11_lanius2': ('file:Lanius.png', 'Lanius', 'NV', '', '', ''),
    'p11_tienda': ('file:Lanius in wartent.jpg', 'Lanius in wartent', 'NV', '', '', ''),
    'p11_casco': ('file:Brian Menze Concept Art Legate Helmet.jpg', 'Brian Menze Concept Art Legate Helmet', 'NV', '', '', ''),
    'p11_campo': ("file:Legate's Camp.webp", "Legate's Camp", 'NV', '', '', ''),
    'p11_presa': ('file:Hoover Dam aerial view.jpg', 'Hoover Dam aerial view', 'NV', '', '', ''),
    'p10_eden': ('file:ZAX-JohnHenryEden.jpg', 'ZAX-JohnHenryEden', 'FO3', '', '', ''),
    'p10_sala': ('file:RavenRockJohnHenryEdenRoom.png', 'RavenRockJohnHenryEdenRoom', 'FO3', '', '', ''),
    'p10_frasco': ('file:Modified FEV.png', 'Modified FEV', 'FO3', '', '', ''),
    'p10_base': ('file:RavenRock.png', 'RavenRock', 'FO3', '', '', ''),
    'p10_boom': ('file:Raven Rock Destruction 2.jpg', 'Raven Rock Destruction 2', 'FO3', '', '', ''),
    'p9_tobar': ('file:Tobar.jpg', 'Tobar', 'FO3', '', '', ''),
    'p9_barco': ('file:FO3 WorldObject Duchess Gambit 01.webp', 'FO3 WorldObject Duchess Gambit 01', 'FO3', '', '', ''),
    'p9_pantano': ('file:Sacred Bog.jpg', 'Sacred Bog', 'FO3', '', '', ''),
    'p9_sierra': ('file:WWS sawing saw.jpg', 'WWS sawing saw', 'FO3', '', '', ''),
    'p9_aguja': ('file:WWS needle.jpg', 'WWS needle', 'FO3', '', '', ''),
    'p9_punga': ('file:FO3PL wild punga fruit.png', 'FO3PL wild punga fruit', 'FO3', '', '', ''),
    'p9_lanza': ('file:F3Firelance.png', 'F3Firelance', 'FO3', '', '', ''),
    'p9_ovni': ('file:FO3 UFO Crash with Firelance.jpg', 'FO3 UFO Crash with Firelance', 'FO3', '', '', ''),
    'p8_theo': ('file:Theodore Collins.png', 'Theodore Collins', 'FO4', '', '', ''),
    'p8_fuera': ("file:FO4 Longneck Lukowski's Cannery (1).jpg", "FO4 Longneck Lukowski's Cannery (1)", 'FO4', '', '', ''),
    'p8_c2': ("file:FO4 Longneck Lukowski's Cannery (2).jpg", "FO4 Longneck Lukowski's Cannery (2)", 'FO4', '', '', ''),
    'p8_c5': ("file:FO4 Longneck Lukowski's Cannery (5).jpg", "FO4 Longneck Lukowski's Cannery (5)", 'FO4', '', '', ''),
    'p8_c8': ("file:FO4 Longneck Lukowski's Cannery (8).jpg", "FO4 Longneck Lukowski's Cannery (8)", 'FO4', '', '', ''),
    'p8_carne': ('file:FO4 Mystery Meat2.png', 'FO4 Mystery Meat2', 'FO4', '', '', ''),
    'p8_rylee': ('file:FO4 Theodore Collins and Trader Rylee.jpg', 'FO4 Theodore Collins and Trader Rylee', 'FO4', '', '', ''),
    'p7_myron': ('file:FO02 NPC Myron N.png', 'FO02 NPC Myron N', 'FO2', '', '', ''),
    'p7_myron_g': ('file:FO02 NPC Myron G.png', 'FO02 NPC Myron G', 'FO2', '', '', ''),
    'p7_final': ('file:Fo2 Myron Ending.png', 'Fo2 Myron Ending', 'FO2', '', '', ''),
    'p7_reno': ('file:New Reno.jpg', 'New Reno', 'FO2', '', '', ''),
    'p7_establos': ('file:New Reno stables.jpg', 'New Reno stables', 'FO2', '', '', ''),
    'p7_establos2': ('file:New Reno stables interiors.jpg', 'New Reno stables interiors', 'FO2', '', '', ''),
    'p7_mina': ('file:FO2 Redding MiningTown.jpg', 'FO2 Redding MiningTown', 'FO2', '', '', ''),
    'p7_jet': ('file:Jet.png', 'Jet', 'NV', '', '', ''),
    'p7_marsden': ('file:Jasonmarsden.jpg', 'Jasonmarsden', 'real', '', '', ''),
    'p6_clint': ('file:Fo4 Clint.jpg', 'Fo4 Clint', 'FO4', '', '', ''),
    'p6_quincy': ('file:Fo4 Quincy Ruins.png', 'Fo4 Quincy Ruins', 'FO4', '', '', ''),
    'p6_lejos': ('file:Quincy Massacre view afar.png', 'Quincy Massacre view afar', 'FO4', '', '', ''),
    'p6_preston': ('file:Preston Garvey.jpg', 'Preston Garvey', 'FO4', '', '', ''),
    'p6_museo': ('file:FO4 Location Museum of Freedom 01.webp', 'FO4 Location Museum of Freedom 01', 'FO4', '', '', ''),
    'p5_crocker': ('file:Doc Crocker.webp', 'Doc Crocker', 'FO4', '', '', ''),
    'p5_earl': ('file:Earl Sterling.png', 'Earl Sterling', 'FO4', '', '', ''),
    'p5_clinica': ('file:FO4 Mega Surgery Center.jpg', 'FO4 Mega Surgery Center', 'FO4', '', '', ''),
    'p5_sotano': ('file:DC surgery cellar.jpg', 'DC surgery cellar', 'FO4', '', '', ''),
    'p5_escena': ('file:Fo4disappearingactaftermath.png', 'Fo4disappearingactaftermath', 'FO4', '', '', ''),
    'p4_eddie': ('file:Fo4eddiewinter.png', 'Fo4eddiewinter', 'FO4', '', '', ''),
    'p4_nick': ('file:Nick Valentine.jpg', 'Nick Valentine', 'FO4', '', '', ''),
    'p4_estacion': ('file:FO4 Andrew Station 1.png', 'FO4 Andrew Station 1', 'FO4', '', '', ''),
    'p4_cinta': ('file:FO4 Holotape.webp', 'FO4 Holotape', 'FO4', '', '', ''),
    'p3_rich': ('file:FO02 NPC Richardson N.png', 'FO02 NPC Richardson N', 'FO2', '', '', ''),
    'p3_rich_b': ('file:FO02 NPC Richardson B.png', 'FO02 NPC Richardson B', 'FO2', '', '', ''),
    'p3_plataforma': ('file:FO2 Background Enclave.webp', 'FO2 Background Enclave', 'FO2', '', '', ''),
    'p3_oficina': ('file:Fo2 Oil Rig Presidential Quarters.png', 'Fo2 Oil Rig Presidential Quarters', 'FO2', '', '', ''),
    'p3_presos': ('file:Fo2 Detention Oil Rig.png', 'Fo2 Detention Oil Rig', 'FO2', '', '', ''),
    'p3_curling': ('file:Fo2 Charles Curling.png', 'Fo2 Charles Curling', 'FO2', '', '', ''),
    'p3_boom': ('file:Oil rig explosion.jpg', 'Oil rig explosion', 'FO2', '', '', ''),
    'p3_arroyo': ('file:Fo2 Arroyo Village.png', 'Fo2 Arroyo Village', 'FO2', '', '', ''),
    'p3_v13': ('file:FO2 Location Vault 13 Entrance.webp', 'FO2 Location Vault 13 Entrance', 'FO2', '', '', ''),
    'p2_kellogg': ('file:FO4 Character Kellogg.png', 'FO4 Character Kellogg', 'FO4', '', '', ''),
    'p2_shaun': ('file:FO4 Kidnapping Shaun.jpg', 'FO4 Kidnapping Shaun', 'FO4', '', '', ''),
    'p2_univ': ('file:FO4 University Point.jpg', 'FO4 University Point', 'FO4', '', '', ''),
    'p2_sedg': ('file:Sedgwick Hall Interior 01.png', 'Sedgwick Hall Interior 01', 'FO4', '', '', ''),
    'p2_sedg5': ('file:Sedgwick Hall Interior 05.png', 'Sedgwick Hall Interior 05', 'FO4', '', '', ''),
    'p2_term': ('file:UP student record terminal.jpg', 'UP student record terminal', 'FO4', '', '', ''),
    'p2_familia': ('file:Kellogg and his wife.jpg', 'Kellogg and his wife', 'FO4', '', '', ''),
    'p2_joven': ('file:Young Kellogg (Fallout 4).jpg', 'Young Kellogg (Fallout 4)', 'FO4', '', '', ''),
    'p1_maestro': ('file:FO01 NPC Master N.png', 'FO01 NPC Master N', 'FO1', '', '', ''),
    'p1_maestro_b': ('file:FO01 NPC Master B.png', 'FO01 NPC Master B', 'FO1', '', '', ''),
    'p1_maestro_g': ('file:FO01 NPC Master G.png', 'FO01 NPC Master G', 'FO1', '', '', ''),
    'p1_juego': ('file:MasterInGame.png', 'MasterInGame', 'FO1', '', '', ''),
    'p1_catedral': ('file:FO1 Location The Cathedral.webp', 'FO1 Location The Cathedral', 'FO1', '', '', ''),
    'p1_catedral2': ('file:FO1 Cutscene The Cathedral.webp', 'FO1 Cutscene The Cathedral', 'FO1', '', '', ''),
    'p1_cubas': ('file:Fo1 Mariposa Vats 1.png', 'Fo1 Mariposa Vats 1', 'FO1', '', '', ''),
    'p1_ejercito': ('file:MasterArmy.png', 'MasterArmy', 'FO1', '', '', ''),
    'p1_vree': ('file:FO01 NPC Vree N.png', 'FO01 NPC Vree N', 'FO1', '', '', ''),
    'p1_mutante': ('file:FO01 NPC Harry G.png', 'FO01 NPC Harry G', 'FO1', '', '', ''),
    'p1_destruida': ('file:FO1 Location The Cathedral Post Destruction.webp', 'FO1 Location The Cathedral Post Destruction', 'FO1', '', '', ''),
}
RECORTAR = ["p14_ede","p7_myron","p10_frasco","p15_boina"]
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
