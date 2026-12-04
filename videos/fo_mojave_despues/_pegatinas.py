# Baja las pegatinas (imágenes reales de Fallout Wiki) a pegatinas/<slug>.png (RGBA, lado máx. 1000 px).
# fo_mojave_despues (Radio Yermo, 3-dic): copia de videos/fo_yermo_capital/_pegatinas.py con el diccionario P nuevo.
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
    "i_mojave": ("page:Mojave Wasteland", "Yermo de Mojave", "FNV", "intro"),
    "i_fnv": ("page:Fallout: New Vegas", "portada de Fallout: New Vegas", "FNV", "intro"),
    "i_serie_t2": ("file:Fallout Season 2 November Poster.jpeg", "póster T2 de la serie (New Vegas)", "serie T2", "intro"),
    # ---- línea de tiempo ----
    "l_mensajero": ("file:LR Courier.jpg", "el Mensajero (arte oficial)", "FNV LR", "linea"),
    "l_batalla_presa": ("file:SecondBattleOfHooverDam.jpg", "Segunda Batalla de la Presa Hoover", "FNV", "linea"),
    # ---- c1 Shady Sands ----
    "c1_shady": ("page:Shady Sands", "Shady Sands (serie)", "serie", "c1"),
    "c1_caida": ("file:Fall of Shady Sands nuclear detonation.jpg", "la bomba sobre Shady Sands", "serie", "c1"),
    "c1_hank": ("file:Hank MacLean The End.png", "Hank MacLean", "serie T2", "c1"),
    "c1_maximus": ("page:Maximus", "Maximus", "serie", "c1"),
    "c1_refugio4": ("page:Vault 4", "Refugio 4", "serie", "c1"),
    "c1_hildern": ("page:Thomas Hildern", "Thomas Hildern", "FNV", "c1"),
    "c1_necrofago": ("page:The Ghoul", "el Necrófago (Cooper Howard)", "serie T2", "c1"),
    "c1_todd": ("page:Todd Howard", "Todd Howard (foto real)", "real", "c1"),
    "c1_guia": ("page:Wasteland Survival Guide (Fallout: New Vegas)", "Guía de supervivencia del Yermo", "FO3/FNV", "c1"),
    # 3-dic (rev. 38): la pizarra con la línea de tiempo de Shady Sands en el aula del Refugio 4 (T1 E6 «The Trap»)
    # 4-dic: pegatinas/c1_pizarra.png ya NO sale de este still (solo trae 2198): es el cuadro 31,5 s de YouTube 2m2-Kb-lAGA
    # con «THE FALL OF SHADY SANDS · 2277» (ver _fuentes.txt). No volver a bajarla de la wiki.
    "c1_pizarra": ("file:FTV S1E6 Still 140.png", "pizarra del aula del Refugio 4: línea de tiempo de Shady Sands (T1 E6)",
                   "serie T1", "c1"),
    # ---- c2 RNC ----
    "c2_rnc": ("file:NCR Flag.png", "bandera de la RNC (el sello de la página es una recreación de usuario)", "FNV", "c2"),
    "c2_rodriguez": ("page:Rodriguez", "capitana Rodríguez", "serie T2", "c2"),
    "c2_biff": ("page:Biff (TV series)", "Biff", "serie T2", "c2"),
    "c2_golf": ("page:Camp Golf", "Campamento Golf", "FNV", "c2"),
    "c2_ranger": ("page:NCR Veteran Ranger", "ranger veterano de la RNC", "FNV", "c2"),
    "c2_silver_rush": ("page:Silver Rush", "Silver Rush", "FNV", "c2"),
    "c2_freeside": ("page:Freeside", "Freeside", "FNV", "c2"),
    "c2_lucy": ("page:Lucy MacLean", "Lucy MacLean", "serie T2", "c2"),
    # 3-dic (rev. 5/15/39): Freeside en 2296 (galería de Freeside: «The Strip», T2 E8); los créditos no tienen fotograma en la wiki
    "c2_freeside_serie": ("file:FTV S2E8 Still 116.png", "Freeside en la serie (T2 E8)", "serie T2", "c2"),
    # ---- c3 Strip ----
    "c3_strip": ("page:New Vegas Strip", "el Strip de New Vegas", "FNV", "c3"),
    "c3_securitron": ("page:Securitron", "Securitrón", "FNV", "c3"),
    "c3_gomorra": ("page:Gomorrah", "Gomorrah", "FNV", "c3"),
    "c3_garra": ("page:Deathclaw (TV series)", "garra mortal en el Strip", "serie T2", "c3"),
    "c3_jeff": ("page:Shotgun Jeff", "Shotgun Jeff", "serie T2", "c3"),
    "c3_wrangler": ("page:Atomic Wrangler Casino", "Atomic Wrangler", "FNV", "c3"),
    "c3_quarry": ("page:Quarry Junction", "Quarry Junction", "FNV", "c3"),
    "c3_reyes": ("page:The King", "el Rey (jefe de los Reyes, humano)", "FNV", "c3"),
    # 3-dic (rev. 4/14/40): un Rey convertido en necrófago salvaje ante la puerta del Strip (galería de «Kings»)
    "c3_reyes_serie": ("file:FTV S2E4 Still 187.png", "Rey de Freeside necrófago salvaje, puerta del Strip (T2 E4)", "serie T2", "c3"),
    # ---- c4 Khan ----
    "c4_khans": ("file:Nv greatkhanflag.png", "Grandes Khan", "FNV", "c4"),
    "c4_novac": ("page:Novac", "Novac", "FNV", "c4"),
    "c4_dinky": ("file:FNV Novac Dinky T Rex side view.jpg", "Dinky el T-Rex", "FNV", "c4"),
    "c4_boone": ("page:Craig Boone", "Craig Boone", "FNV", "c4"),
    "c4_papakhan": ("page:Papa Khan", "Papa Khan", "FNV", "c4"),
    # ---- c5 Víctor ----
    "c5_victor": ("page:Victor (Securitron)", "Víctor, el Securitrón vaquero", "FNV", "c5"),
    "c5_cooper": ("file:Cooper Howard TV infobox.png", "Cooper Howard antes de la guerra", "serie", "c5"),
    "c5_theroux": ("page:Justin Theroux", "Justin Theroux (foto real)", "real", "c5"),
    "c5_lucky38": ("page:Lucky 38", "Lucky 38", "FNV", "c5"),
    # 3-dic (rev. 20/37): el recuerdo de antes de la guerra en «The Wrangler» (T2 E5): Víctor en el Lucky 38 y la ciudad de 2077
    "c5_victor_serie": ("file:FTV S2E5 Still 065.png", "Víctor en el Lucky 38 antes de la guerra (T2 E5)", "serie T2", "c5"),
    "c5_lucky38_serie": ("file:FTV S2E5 Still 049.png", "Las Vegas de 2077 con la torre del Lucky 38 (T2 E5)", "serie T2", "c5"),
    # ---- c6 Goodsprings / Primm ----
    "c6_goodsprings": ("page:Goodsprings", "Goodsprings", "FNV", "c6"),
    "c6_mitchell": ("page:Doc Mitchell", "doctor Mitchell", "FNV", "c6"),
    "c6_benny": ("page:Benny", "Benny", "FNV", "c6"),
    "c6_cementerio": ("page:Goodsprings Cemetery", "cementerio de Goodsprings", "FNV", "c6"),
    "c6_primm": ("page:Primm", "Primm", "FNV", "c6"),
    "c6_slim": ("page:Primm Slim", "Primm Slim", "FNV", "c6"),
    # 3-dic (rev. 6/43): los créditos de «The Innovator» (T2 E1): letreros de Primm y el Protectrón con sombrero vaquero
    "c6_primm_creditos": ("file:The Innovator credits Primm.png", "créditos T2 E1: Bison Steve y casino de Primm", "serie T2", "c6"),
    "c6_protectron": ("file:FOTV S2E1 Primm Slim.png", "créditos T2 E1: Protectrón con sombrero vaquero", "serie T2", "c6"),
    "c6_goggins": ("page:Walton Goggins", "Walton Goggins (foto real)", "real", "c6"),
    # 3-dic: foto REAL del pueblo (Wikimedia Commons, «Historic Pioneer Saloon Good Springs Nevada.jpg», Gayinspandex1, CC BY-SA 4.0)
    "c6_goodsprings_real": ("https://upload.wikimedia.org/wikipedia/commons/thumb/4/4f/Historic_Pioneer_Saloon_Good_Springs_Nevada.jpg/"
                            "960px-Historic_Pioneer_Saloon_Good_Springs_Nevada.jpg", "Pioneer Saloon, Goodsprings (foto real)", "real", "c6"),
    "c6_goggins_gs": ("file:Walton Goggins Fallout Fan Celebration 2025.png", "Walton Goggins en la fiesta de Goodsprings 2025 (foto real)",
                      "real", "c6"),
    "c6_moten": ("page:Aaron Moten", "Aaron Moten (foto real)", "real", "c6"),
    # ---- c7 Presa ----
    "c7_presa": ("file:Hoover Dam aerial view.jpg", "Presa Hoover", "FNV", "c7"),
    "c7_mccarran": ("page:Camp McCarran", "Campamento McCarran", "FNV", "c7"),
    "c7_turbinas": ("file:FNV Hoover Dam power plant 01 turbine.jpg", "turbina de la Presa Hoover", "FNV", "c7"),
    "c7_legionario": ("file:Nv-legion-armor.png", "legionario con máscara", "FNV", "c7"),
    # ---- c8 Hermandad ----
    "c8_mojave": ("file:Fallout New Vegas T-51b.jpg", "Hermandad del Acero, capítulo del Mojave", "FNV", "c8"),
    "c8_hidden": ("page:Hidden Valley bunker", "búnker de Hidden Valley", "FNV", "c8"),
    "c8_helios": ("page:HELIOS One", "HELIOS One", "FNV", "c8"),
    "c8_area51": (W + "5/59/FTV_S2E2_Still_209.png/revision/latest/scale-to-width-down/1000?cb=20260105142550", "Área 51 (serie; imagen principal de su página, el original da 503)", "serie T2", "c8"),
    "c8_mcnamara": ("page:Nolan McNamara", "Elder McNamara", "FNV", "c8"),
    "c8_maxson": ("page:Arthur Maxson", "Elder Arthur Maxson", "FO4", "c8"),
    "c8_sawyer": ("page:Joshua Sawyer", "Josh Sawyer (foto real)", "real", "c8"),
    "c8_zeta": ("file:Mothership Zeta.jpg", "Mothership Zeta", "FO3 MZ", "c8"),
    "c8_guerra": ("page:Brotherhood civil war", "guerra civil de la Hermandad", "serie T2", "c8"),
    # ---- c9 Desaparecidos ----
    "c9_boomers": ("file:BoomersGuard.png", "los Boomers", "FNV", "c9"),
    "c9_seguidores": ("page:Followers of the Apocalypse", "Seguidores del Apocalipsis", "FNV", "c9"),
    "c9_servibot": ("page:Yes Man", "Yes Man", "FNV", "c9"),
    "c9_mensajero": ("file:DefaultCourier.png", "el Mensajero (otra imagen)", "FNV", "c9"),
    # ---- c10 DLC ----
    "c10_graham": ("file:HH Joshua Graham.jpg", "Joshua Graham", "FNV HH", "c10"),
    "c10_ulysses": ("file:Ulysses profile.jpg", "Ulysses", "FNV LR", "c10"),
    "c10_gran_vacio": ("page:Big MT", "el Gran Vacío (Big MT)", "FNV OWB", "c10"),
    "c10_divisoria": ("file:Divide2.png", "la Divisoria", "FNV LR", "c10"),
    "c10_sierra": ("page:Sierra Madre", "Sierra Madre", "FNV DM", "c10"),
    "c10_quintus": ("page:Quintus", "Quintus", "serie", "c10"),
    # 3-dic (rev. 19/36): la foto filtrada de la T3 NO está publicada en la wiki → lo del JUEGO, rotulado «en el juego»
    "c10_hh": ("file:HonestHeartscover.jpg", "Joshua Graham quemado (portada de Honest Hearts)", "FNV HH", "c10"),
    "c10_grafiti": ("file:FoNV Burned Man Graffiti.png", "grafiti del Hombre Quemado (Honest Hearts)", "FNV HH", "c10"),
    "c10_mural": ("file:The Burned Man.png", "mural del Hombre Quemado en un acantilado (Honest Hearts)", "FNV HH", "c10"),
    # ---- c11 Refugios ----
    "c11_refugio21": ("page:Vault 21", "Refugio 21", "FNV", "c11"),
    "c11_weintraub": ("page:Sarah Weintraub", "Sarah Weintraub", "FNV", "c11"),
    "c11_boveda": ("page:Las Vegas management Vault", "bóveda de gestión de Vault-Tec en Las Vegas", "serie T2", "c11"),
    "c11_barb": ("page:Barb Howard", "Barb Howard", "serie", "c11"),
    "c11_janey": ("page:Janey Howard", "Janey Howard", "serie", "c11"),
    "c11_refugio22": ("page:Vault 22", "Refugio 22", "FNV", "c11"),
    "c11_esporas": ("page:Spore carrier", "portador de esporas (NO es planta: huésped humano del hongo)", "FNV", "c11"),
    # 3-dic (rev. antes del render, hallazgo 12): las plantas que atacan en el Refugio 22 son las «spore plants»
    "c11_planta": ("page:Spore plant (Fallout: New Vegas)", "planta de esporas (Refugio 22)", "FNV", "c11"),
    # 3-dic (rev. 24/34): fotogramas REALES de la serie (galerías de episodio de la Fallout Wiki)
    "c11_biff_lavado": ("file:FTV S2E6 Still 164.png", "Biff y el legionario atados a las sillas de lavado de cerebro (T2 E6)",
                        "serie T2", "c11"),
    "c11_capsula_barb": ("file:FTV S2E8 Still 175.png", "cápsula criogénica «BARBARA HOWARD» (T2 E8)", "serie T2", "c11"),
    "c11_postal": ("file:FTV S2E8 Still 185.png", "la postal «Colorado was a good idea» (T2 E8)", "serie T2", "c11"),
    # ---- c12 Enclave ----
    "c12_remanentes": ("file:RemnantsHoover.jpg", "remanentes del Enclave", "FNV", "c12"),
    "c12_enclave": ("page:Enclave", "bandera del Enclave", "FO3", "c12"),
    "c12_mutante": ("page:Hooded super mutant", "supermutante encapuchado", "serie T2", "c12"),
    "c12_perlman": ("page:Ron Perlman", "Ron Perlman (foto real)", "real", "c12"),
    "c12_vertibird": ("file:EnclavevertibirdNewVegas.jpg", "vertibird del Enclave", "FNV", "c12"),
    # ---- c13 Legión ----
    "c13_cesar": ("page:Caesar", "César", "FNV", "c13"),
    "c13_lanius": ("page:Lanius", "Legado Lanius", "FNV", "c13"),
    "c13_legado": ("page:Lacerta Legate", "Legado Lacerta (Macaulay Culkin)", "serie T2", "c13"),
    "c13_legion": ("file:CaesarLegionSymbol.png", "emblema de la Legión de César", "FNV", "c13"),
    # 3-dic (rev. 36): el cartel de la T3 no está publicado → el cartel de propaganda de la RNC con Lanius del JUEGO (220 px)
    "c13_cartel_lanius": ("file:NCRPropaganda6.png", "cartel de propaganda de la RNC con Lanius", "FNV", "c13"),
    "c13_fortification": ("page:The Fort", "Fortification Hill (el Fuerte)", "FNV", "c13"),
    # ---- c14 House ----
    "c14_house": ("file:FNV Mr House Screen.png", "Robert House en su pantalla", "FNV", "c14"),
    "c14_ficha": ("page:Platinum chip", "ficha de platino", "FNV", "c14"),
    "c14_house_ia": ("page:Robert House", "House como IA en un monitor", "serie T2", "c14"),
    "c14_pipboy": ("page:Pip-Boy 3000 Mark V", "Pip-Boy de la serie", "serie", "c14"),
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
