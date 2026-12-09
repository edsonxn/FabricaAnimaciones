# Baja las pegatinas (imágenes reales de Fallout Wiki) a pegatinas/<slug>.png (RGBA, lado máx. 1000 px).
# fo_commonwealth_despues (Radio Yermo, 9-dic): copia de videos/fo_mojave_despues/_pegatinas.py con el diccionario P nuevo.
# "page:<Página>" = imagen principal (pageimages); "file:<Archivo>" = un archivo concreto de la misma página
# cuando la principal no servía (logo, ícono, otro juego, sin cara). TODO se mira en
# previews/pegatinas_check_N.jpg (regla de identidad) antes de usarlo. Centro de la cara: pegatinas/_caras.json.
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
# slug: (url | "page:<Página>" | "file:<Archivo>", qué muestra, juego/serie, capítulo)
P = {
    # ---- intro ----
    "i_red_rocket": ("page:Red Rocket truck stop", "parada Red Rocket", "FO4", "intro"),
    "i_boston": ("file:Fo4 Boston skyline.jpg", "la Commonwealth (Boston)", "FO4", "intro"),
    "i_maximus": ("page:Maximus", "Maximus", "serie T2", "intro"),
    "i_xander": ("page:Xander Harkness", "paladín Xander Harkness", "serie T2", "intro"),
    "i_fo4": ("page:Fallout 4", "portada de Fallout 4", "FO4", "intro"),
    # ---- línea ----
    "l_refugio111": ("page:Vault 111", "Refugio 111", "FO4", "linea"),
    "l_superviviente": ("file:Fo4 Nate.png", "el Superviviente", "FO4", "linea"),
    "l_serie_t1": ("page:Fallout (TV series)", "póster de la serie", "serie", "linea"),
    # ---- c1 Mamá Murphy ----
    "c1_murphy": ("page:Mama Murphy", "Mamá Murphy", "FO4", "c1"),
    "c1_sanctuary": ("page:Sanctuary Hills", "Sanctuary Hills", "FO4", "c1"),
    "c1_minutemen": ("page:Minutemen", "emblema de los Minutemen", "FO4", "c1"),
    "c1_hermandad": ("file:BOS Fo4 Classic Logo.png", "emblema de la Hermandad del Acero", "FO4", "c1"),
    "c1_ferrocarril": ("file:FO4 Railroad flag.png", "emblema del Ferrocarril", "FO4", "c1"),
    "c1_instituto": ("file:Fo4-institute-logo-orange.png", "emblema del Instituto", "FO4", "c1"),
    "c1_concord": ("page:Concord", "Concord", "FO4", "c1"),
    "c1_jared": ("page:Jared", "Jared, jefe de los saqueadores", "FO4", "c1"),
    "c1_mr_handy": ("file:MisterHandy-Fallout4.png", "Señor Mañoso", "FO4", "c1"),
    # ---- c2 Sanctuary y el 111 ----
    "c2_criocapsula": ("file:FO4 V111 SS cryopod.png", "criocápsula del Refugio 111", "FO4", "c2"),
    "c2_codsworth": ("page:Codsworth", "Codsworth", "FO4", "c2"),
    "c2_bartholomew": ("page:Sebastian Leslie", "Sebastian Leslie (Matt Berry), el actor de Codsworth", "serie T1", "c2"),
    "c2_concord_real": ("https://upload.wikimedia.org/wikipedia/commons/2/25/Hartwell_Tavern_2.jpeg?utm_source=en.wikipedia.org&utm_campaign=api&utm_content=original", "parque histórico de Concord (real)", "real", "c2"),
    # ---- c3 Diamond City ----
    "c3_diamond": ("page:Diamond City", "Diamond City", "FO4", "c3"),
    "c3_mcdonough": ("page:Mayor McDonough", "alcalde McDonough", "FO4", "c3"),
    "c3_guia": ("page:Wasteland Survival Guide (Fallout 4)", "Guía de supervivencia del Yermo (FO4)", "FO4", "c3"),
    "c3_travis": ("page:Travis Miles", "Travis Miles (Radio Diamond City)", "FO4", "c3"),
    # ---- c4 Goodneighbor ----
    "c4_hancock": ("page:John Hancock", "John Hancock", "FO4", "c4"),
    "c4_goodneighbor": ("page:Goodneighbor", "Goodneighbor", "FO4", "c4"),
    "c4_thaddeus": ("page:Thaddeus", "Thaddeus", "serie T1", "c4"),
    # ---- c5 Nick ----
    "c5_nick": ("page:Nick Valentine", "Nick Valentine", "FO4", "c5"),
    "c5_dima": ("page:DiMA", "DiMA", "FO4 FH", "c5"),
    "c5_agencia": ("page:Valentine Detective Agency", "Agencia de detectives Valentine", "FO4", "c5"),
    "c5_bogart": ("https://upload.wikimedia.org/wikipedia/commons/5/52/Humphrey_Bogart_by_Elmer_Fryer_%28cropped%29.jpg?utm_source=en.wikipedia.org&utm_campaign=api&utm_content=original", "Humphrey Bogart (foto real)", "real", "c5"),
    "c5_russell": ("page:Stephen Russell", "Stephen Russell (actor de voz)", "real", "c5"),
    # ---- c6 Mar Resplandeciente ----
    "c6_mar": ("file:Glowing Sea.png", "el Mar Resplandeciente", "FO4", "c6"),
    "c6_virgil": ("page:Virgil", "doctor Virgil", "FO4", "c6"),
    "c6_supermutante": ("page:Super mutant (Fallout 4)", "supermutante de la Commonwealth", "FO4", "c6"),
    "c6_fev": ("file:Institute FEV Lab.png", "Virus de Evolución Forzada", "FO4", "c6"),
    # ---- c7 Far Harbor ----
    "c7_isla": ("page:The Island", "la Isla (Far Harbor)", "FO4 FH", "c7"),
    "c7_acadia": ("page:Acadia (location)", "Acadia", "FO4 FH", "c7"),
    "c7_avery": ("page:Captain Avery", "capitana Avery", "FO4 FH", "c7"),
    "c7_far_harbor": ("page:Far Harbor (location)", "pueblo de Far Harbor", "FO4 FH", "c7"),
    "c7_vertibird": ("file:Fo4 vertibird.jpg", "vertibird", "FO4", "c7"),
    # ---- c8 Nuka-World ----
    "c8_nukaworld": ("page:Nuka-World (location)", "Nuka-World", "FO4 NW", "c8"),
    "c8_gage": ("page:Porter Gage", "Porter Gage", "FO4 NW", "c8"),
    "c8_kiddie": ("page:Kiddie Kingdom", "Kiddie Kingdom", "FO4 NW", "c8"),
    "c8_whac": ("file:FoTV Whack-a-Commie.jpg", "Whac-a-Commie · serie T2 «The Innovator»", "serie T2", "c8"),
    "c8_janey": ("page:Janey Howard", "Janey", "serie T2", "c8"),
    "c8_chapas": ("file:Bottlecap fo4.png", "chapa", "FO4", "c8"),
    "c8_preston": ("page:Preston Garvey", "Preston Garvey", "FO4", "c8"),
    # ---- c9 Minutemen ----
    "c9_castillo": ("page:The Castle", "El Castillo", "FO4", "c9"),
    "c9_quincy": ("page:Quincy ruins", "ruinas de Quincy", "FO4", "c9"),
    "c9_artilleros": ("page:Gunners", "los Artilleros", "FO4", "c9"),
    "c9_piper": ("page:Piper Wright", "Piper", "FO4", "c9"),
    "c9_radio_libertad": ("page:Radio Freedom", "Radio Libertad", "FO4", "c9"),
    "c9_carl": ("page:Carl (TV series)", "Carl tocando el violín", "serie T1", "c9"),
    # ---- c10 Ferrocarril ----
    "c10_patriot": ("page:Liam Binet", "Liam Binet, «Patriot»", "FO4", "c10"),
    "c10_desdemona": ("page:Desdemona", "Desdémona", "FO4", "c10"),
    "c10_prydwen": ("page:The Prydwen", "el Prydwen", "FO4", "c10"),
    "c10_maxson": ("page:Arthur Maxson", "Arthur Maxson", "FO4", "c10"),
    # ---- c11 Superviviente y Shaun ----
    "c11_shaun": ("file:Shaun (synth).png", "Shaun (niño synth)", "FO4", "c11"),
    "c11_padre": ("file:Fo4Shaun(Father).jpg", "Padre (Shaun adulto)", "FO4", "c11"),
    "c11_holocinta": ("file:FO4 Holotape.png", "holocinta", "FO4", "c11"),
    "c11_traje": ("page:Vault 111 jumpsuit", "traje del Refugio 111", "FO4", "c11"),
    # ---- c12 Instituto ----
    "c12_liberty": ("page:Liberty Prime", "Liberty Prime", "FO4", "c12"),
    "c12_criolator": ("page:Cryolator (Fallout 4)", "Criolator", "FO4", "c12"),
    "c12_mark28": ("page:Mark 28", "bomba Mark 28", "FO4", "c12"),
    "c12_lucy": ("page:Lucy MacLean", "Lucy MacLean", "serie", "c12"),
    "c12_hank": ("page:Hank MacLean", "Hank MacLean", "serie", "c12"),
    # ---- c13 Hermandad ----
    "c13_quintus": ("page:Quintus", "Quintus (manda en San Fernando)", "serie T1", "c13"),
    "c13_servo": ("page:T-60 power armor", "servoarmadura T-60", "FO4", "c13"),
    "c13_fusion": ("file:FOTV Cold Fusion Activated.png", "fusión fría", "serie", "c13"),
    "c13_danse": ("page:Paladin Danse", "paladín Danse", "FO4", "c13"),
    # ---- mundo ----
    "m_todd": ("page:Todd Howard", "Todd Howard (foto real)", "real", "mundo"),
    "m_aaron": ("page:Aaron Paul", "Aaron Paul (foto real)", "real", "mundo"),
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
    # 3-dic: también las líneas de slugs que no están en P (recortes a mano como c2_ranger_cara): antes se borraban
    orden = list(P) + [x for x in fuentes if x not in P]
    fp.write_text("\n".join(f"{s} | {fuentes[s]}" for s in orden if s in fuentes) + "\n", encoding="utf-8")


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


def _anclas():
    """slug → frases de la voz que lo llaman (el `en=` de efectos.py) o «toma 3D» si sale en atlas/tomas.py (R32: cada imagen se
    mira con la frase que la pide)."""
    import re
    out = {}
    ef = AQUI / "efectos.py"
    if ef.exists():
        for en, slug in re.findall(r'\(\s*"([^"]+)"\s*,\s*"([a-z0-9_]+)"', ef.read_text(encoding="utf-8")):
            if (OUT / f"{slug}.png").exists():
                out.setdefault(slug, []).append(f"«{en.split('#')[0]}»")
    tm = AQUI / "atlas" / "tomas.py"
    if tm.exists():
        txt = tm.read_text(encoding="utf-8")
        for slug in set(re.findall(r'slug\s*=\s*"([a-z0-9_]+)"', txt)) | set(re.findall(r'pegatinas/([a-z0-9_]+)\.png', txt)):
            out.setdefault(slug, []).append("toma 3D")
    return out


def hoja():
    """previews/pegatinas_check_N.jpg: miniatura + slug + qué es + juego + la FRASE de la voz que la llama (20 por hoja).
    3-dic (rev. antes del render, hallazgo 13): también los slugs que no están en P (recortes a mano de _fuentes.txt como
    c2_ranger_cara, c8_maxson_nino; tamriel_canal) → ninguna pegatina usada se queda sin mirar. Los _rec sobre damero."""
    from PIL import ImageDraw, ImageFont
    try:
        f1 = ImageFont.truetype("arialbd.ttf", 17)
        f2 = ImageFont.truetype("arial.ttf", 14)
    except OSError:
        f1 = f2 = ImageFont.load_default()
    anc = _anclas()
    fuentes = {}
    fp_f = OUT / "_fuentes.txt"
    if fp_f.exists():
        for ln in fp_f.read_text(encoding="utf-8").splitlines():
            if " | " in ln:
                s, u = ln.split(" | ", 1)
                fuentes[s] = u
    meta = {s: (que, f"{juego} · {ref}") for s, (v, que, juego, ref) in P.items()}
    for s, u in fuentes.items():
        meta.setdefault(s, (u.split(" · ", 1)[-1] if " · " in u else u.split("/")[-1], "fuera de P"))
    for s in anc:                                   # usadas pero sin línea de fuente (p. ej. tamriel_canal)
        if s not in meta and (OUT / f"{s}.png").exists():
            meta[s] = ("SIN LÍNEA EN _fuentes.txt", "¿?")
    items = []
    for slug, (que, jr) in meta.items():
        for suf in ("", "_rec"):
            fp = OUT / f"{slug}{suf}.png"
            if fp.exists():
                items.append((fp, slug + suf, que, jr, " · ".join(anc.get(slug, ["(sin usar)"]))))
    C, F, TW, TH = 5, 4, 340, 230
    prev = AQUI / "previews"
    for n in range(0, len(items), C * F):
        S = Image.new("RGB", (C * TW, F * (TH + 70)), (40, 40, 40))
        d = ImageDraw.Draw(S)
        for i, (fp, slug, que, jr, en) in enumerate(items[n:n + C * F]):
            x, y = (i % C) * TW, (i // C) * (TH + 70)
            im = Image.open(fp).convert("RGBA")
            im.thumbnail((TW - 10, TH - 6))
            if slug.endswith("_rec"):
                bg = Image.new("RGB", im.size, (255, 0, 255))
                bg.paste(im, (0, 0), im)
                im = bg.convert("RGBA")
            S.paste(im, (x + (TW - im.width) // 2, y + 3), im)
            d.text((x + 4, y + TH + 2), slug, fill=(255, 230, 0), font=f1)
            d.text((x + 4, y + TH + 24), f"{que[:40]} | {jr}", fill=(220, 220, 220), font=f2)
            d.text((x + 4, y + TH + 44), en[:46], fill=(120, 255, 140), font=f2)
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
