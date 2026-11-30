# Baja las pegatinas (imágenes reales de Fallout Wiki) a pegatinas/<slug>.png (RGBA, lado máx. 1000 px).
# URLs de _investigacion_A/B.md (fo_enemigos_ocultos, 23-nov) + las que faltaban, sacadas por la API de la wiki (pageimages / imageinfo).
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
# slug: (url | "page:<Página>", qué muestra, juego, refugio)
P = {
    # ---- intro / línea ----
    "i_yermo": ("page:Capital Wasteland", "Yermo Capital", "FO3", "intro"),
    "i_fo3": ("page:Fallout 3", "portada de Fallout 3", "FO3", "intro"),
    "i_gran_guerra": ("page:Great War", "la Gran Guerra", "lore", "linea"),
    # ---- c1 Lyons ----
    "c1_owyn": ("page:Owyn Lyons", "Elder Owyn Lyons", "FO3", "1"),
    "c1_sarah": ("page:Sarah Lyons", "centinela Sarah Lyons", "FO3", "1"),
    "c1_tropa": ("page:Lyons' Pride", "Tropa de Lyons", "FO3", "1"),
    "c1_quinlan": ("page:Quinlan", "procurador Quinlan", "FO4", "1"),
    # ---- c2 Maxson ----
    "c2_maxson": ("page:Arthur Maxson", "Arthur Maxson (FO4)", "FO4", "2"),
    "c2_proscritos": ("page:Brotherhood Outcasts", "Proscritos de la Hermandad", "FO3", "2"),
    "c2_garra": ("page:Deathclaw (Fallout 3)", "garra mortal", "FO3", "2"),
    "c2_casdin": ("page:Protector Casdin", "Protector Casdin (Proscritos)", "FO3", "2"),
    # ---- c3 Ciudadela / Prydwen ----
    "c3_ciudadela": ("page:The Citadel", "la Ciudadela", "FO3", "3"),
    "c3_prydwen": ("page:The Prydwen", "el Prydwen", "FO4", "3"),
    "c3_adams": ("page:Adams Air Force Base", "Base Aérea Adams", "FO3 BS", "3"),
    "c3_kells": ("page:Kells", "Lancero-capitán Kells", "FO4", "3"),
    "c3_ingram": ("page:Ingram", "procuradora Ingram", "FO4", "3"),
    "c3_danse": ("page:Danse", "Paladín Danse", "FO4", "3"),
    "c3_cambridge": ("page:Cambridge Police Station", "comisaría de Cambridge", "FO4", "3"),
    # ---- c4 Proyecto Pureza ----
    "c4_pureza": ("page:Project Purity", "Proyecto Pureza", "FO3", "4"),
    "c4_jefferson": ("page:Jefferson Memorial", "Jefferson Memorial", "FO3", "4"),
    "c4_deacon": ("page:Deacon", "Deacon", "FO4", "4"),
    "c4_bigsley": ("page:Bigsley", "escriba Bigsley", "FO3 BS", "4"),
    "c4_acuapura": ("page:Aqua Pura", "Acuapura", "FO3 BS", "4"),
    "c4_eden": ("page:John Henry Eden", "presidente Eden", "FO3", "4"),
    # ---- c5 Madison Li ----
    "c5_li": ("page:Madison Li", "doctora Madison Li", "FO3/FO4", "5"),
    "c5_instituto": ("page:The Institute", "el Instituto", "FO4", "5"),
    "c5_rivet": ("page:Rivet City", "Rivet City", "FO3", "5"),
    "c5_sistemas": ("page:Advanced Systems", "Sistemas Avanzados", "FO4", "5"),
    # ---- c6 Rivet City / androide ----
    "c6_harkness": ("page:Harkness", "Harkness", "FO3", "6"),
    "c6_zimmer": ("page:Zimmer", "doctor Zimmer", "FO3", "6"),
    "c6_ayo": ("page:Justin Ayo", "Justin Ayo", "FO4", "6"),
    "c6_watts": ("page:Victoria Watts", "Victoria Watts", "FO3", "6"),
    "c6_ferrocarril": ("page:Railroad", "el Ferrocarril", "FO4", "6"),
    # ---- c7 supermutantes ----
    "c7_refugio87": ("page:Vault 87", "Refugio 87", "FO3", "7"),
    "c7_geck": ("page:G.E.C.K. (Fallout 3)", "G.E.C.K.", "FO3", "7"),
    "c7_behemoth": ("file:FO3 super mutant behemoth.png", "behemoth supermutante", "FO3", "7"),   # antes page:… daba Harry (Fallout 1)
    "c7_mininuke": ("page:Mini nuke (Fallout 4)", "mininuke", "FO4", "7"),
    # ---- c8 Enclave ----
    "c8_enclave": ("page:Enclave", "el Enclave", "FO3", "8"),
    "c8_crawler": ("page:Mobile base crawler", "base móvil del Enclave", "FO3 BS", "8"),
    "c8_remanentes": ("page:Enclave remnants (Creation Club)", "remanentes del Enclave (CC)", "FO4 CC", "8"),
    "c8_x02": ("page:X-02 power armor", "servoarmadura X-02", "FO4 CC", "8"),
    "c8_ede": ("page:ED-E", "ED-E", "FNV", "8"),
    # ---- c9 Megatón / Átomo ----
    "c9_megaton": ("page:Megaton", "Megatón", "FO3", "9"),
    "c9_bomba": ("page:Megaton atomic bomb", "la bomba de Megatón", "FO3", "9"),
    "c9_cromwell": ("page:Confessor Cromwell", "Confesor Cromwell", "FO3", "9"),
    "c9_tektus": ("page:Tektus", "Sumo Confesor Tektus", "FO4 FH", "9"),
    "c9_crater": ("page:Crater of Atom", "Cráter de Átomo", "FO4", "9"),
    "c9_museo": ("page:Museum of Witchcraft", "museo de brujería", "FO4", "9"),
    # ---- c10 MacCready ----
    "c10_lamplight": ("page:Little Lamplight", "Little Lamplight", "FO3", "10"),
    "c10_maccready": ("page:Robert MacCready", "MacCready (FO4)", "FO4", "10"),
    "c10_duncan": ("page:Duncan", "Duncan MacCready", "FO4", "10"),
    "c10_trinity": ("page:Trinity Church", "iglesia Trinity", "FO4", "10"),
    "c10_goodneighbor": ("page:Goodneighbor", "Goodneighbor", "FO4", "10"),
    # ---- c11 Moira ----
    "c11_moira": ("page:Moira Brown", "Moira Brown", "FO3", "11"),
    "c11_guia": ("page:Wasteland Survival Guide (Fallout 3)", "Guía de supervivencia del Yermo", "FO3", "11"),
    "c11_revista": ("page:Wasteland Survival Guide (Fallout 4)", "revista de la guía (FO4)", "FO4", "11"),
    # ---- c12 Three Dog ----
    "c12_threedog": ("page:Three Dog", "Three Dog", "FO3", "12"),
    "c12_gnr": ("page:Galaxy News Radio (Fallout 3)", "Galaxy News Radio", "FO3", "12"),
    "c12_gnr2": ("page:GNR building", "edificio de GNR", "FO3", "12"),
    "c12_travis": ("page:Travis Miles", "Travis Miles", "FO4", "12"),
    "c12_talon": ("page:Talon Company", "Compañía Talon", "FO3", "12"),
    "c12_phil": ("page:Phil Goodman", "Phil Goodman, el Necrófago de la Onda (CC)", "FO4 CC", "12"),
    # ---- c13 Refugio 101 ----
    "c13_wanderer": ("page:Lone Wanderer", "el del Refugio 101", "FO3", "13"),
    "c13_refugio101": ("page:Vault 101", "Refugio 101", "FO3", "13"),
    "c13_ventaja": ("page:Lone Wanderer (Fallout 4)", "ventaja Lone Wanderer (FO4)", "FO4", "13"),
    # ---- c14 Liberty Prime ----
    "c14_prime": ("page:Liberty Prime", "Liberty Prime", "FO3/FO4", "14"),
    "c14_rothchild": ("page:Rothchild", "escriba Rothchild", "FO3", "14"),
    "c14_sanfernando": ("page:Knights of San Fernando", "Caballeros de San Fernando", "serie", "14"),
    # ---- epílogo 2296 ----
    "ep_xander": ("page:Xander Harkness", "Paladín Xander Harkness", "serie", "ep"),
    "ep_quintus": ("page:Quintus", "Elder Clérigo Quintus", "serie", "ep"),
    "ep_guerra": ("page:Brotherhood civil war", "guerra civil de la Hermandad", "serie", "ep"),
    "ep_mcrae": ("page:McRae", "Elder McRae (Yosemite)", "serie", "ep"),
}
RECORTAR = []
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
