# -*- coding: utf-8 -*-
"""Modelos REALES de Skyrim SE para las tomas Atlas de tes_builds_trampa (18-dic-2026, estilo_atlas3d §8.17).
Copia del MECANISMO de tes_recompensas_nunca/atlas/sacar_modelos.py (no de sus escenas, §R58). Objetos de las builds + lugares
(ciudad/terreno real) → videos/_kit_atlas3d/modelos_tes/ (compartido, fuera de git). Rutas .nif del .esm con atlas/objetos_esm.py.

  python -I -X utf8 videos/tes_builds_trampa/atlas/objetos_esm.py hircine spellbreaker …        (solo lee el .esm: sin turno)
  python nucleo/atlas3d/turno.py --yo tes_builds_trampa "python -I -X utf8 videos/tes_builds_trampa/atlas/sacar_modelos.py objetos"
  python -I -X utf8 videos/tes_builds_trampa/atlas/sacar_modelos.py refs <lugar>           (solo lee el .esm: sin turno)
  python -I -X utf8 videos/tes_builds_trampa/atlas/sacar_modelos.py terreno <lugar>        (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo tes_builds_trampa "python -I -X utf8 videos/tes_builds_trampa/atlas/sacar_modelos.py ciudad <lugar>"
"""
import json, shutil
import os
import subprocess
import sys
sys.stdout.reconfigure(encoding="utf-8")

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(RAIZ)
K = "nucleo/atlas3d/bethesda/"
C = "videos/_kit_atlas3d/bethesda_crudo/tes/"
MT = "videos/_kit_atlas3d/modelos_tes/"
DIO = "videos/tes_builds_trampa/atlas/diorama/"

# objeto → .nif de MUNDO (rutas del .bsa: `modelo.py tes busca`, 18-dic). Candidatos de las 10 builds (investigacion.md);
# se sacan todos de una vez (pedido §R63) aunque alguno no entre en el guion final.
OBJETOS = {
    # piedras guardianas (las 13 + el círculo de base); el ícono de cada una va grabado en la piedra
    **{f"piedra_{n}": f"meshes/clutter/powershrines/powershrine01/{f}stone.nif" for n, f in (
        ("guerrero", "warrior"), ("maga", "wizard"), ("ladron", "thief"), ("senor", "lord"), ("dama", "lady"),
        ("amante", "lover"), ("atronach", "atronach"), ("ritual", "ritual"), ("serpiente", "serpent"),
        ("sombra", "shadow"), ("corcel", "steed"), ("torre", "tower"), ("aprendiz", "apprentice"))},
    "piedra_circulo": "meshes/clutter/powershrines/powshrinecircle01.nif",
    # hombre lobo / Hircine
    "anillo_hircine": "meshes/armor/amuletsandrings/ringofhircinego.nif",
    "santuario_hircine": "meshes/clutter/statues/shrineofhircine.nif",
    "hombre_lobo": "meshes/actors/werewolfbeast/character assets/malebodywerewolf_1.nif",   # actor: pose bind → `posa`/`tumba`
    # paladín rompehechizos
    "escudo_rompehechizos": "meshes/armor/spellbreaker/spellbreaker.nif",
    # ballestero de la Guardia del Alba
    "ballesta": "meshes/dlc01/weapons/crossbow/crossbow.nif",
    "ballesta_enana": "meshes/dlc01/weapons/dwarven crossbow/dwarvencrossbow.nif",
    "virote_acero": "meshes/dlc01/weapons/crossbow/steelbolt.nif",
    "escudo_guardia_alba": "meshes/dlc01/armor/dawnguard/dawnguardshield.nif",
    # Thu'um
    "muro_palabras": "meshes/dungeons/nordic/chambers/norrunicamphitheatre01.nif",
    "palabra_fus": "meshes/dungeons/nordic/chambers/powerwordfus.nif",
    # invocador ligado
    "espada_ligada": "meshes/weapons/boundweapons/boundsword01.nif",
    "arco_ligado": "meshes/weapons/boundweapons/boundbow.nif",
    "atronach_llama": "meshes/actors/atronachflame/character assets/atronachflame.nif",
    "atronach_escarcha": "meshes/actors/atronachfrost/character assets/atronachfrost.nif",
    # señor vampiro (por si una build lo pide)
    "senor_vampiro": "meshes/actors/vampirelord/character assets/vampirelord.nif",
    # tes_builds_trampa fase 2 (guion congelado 18-dic)
    "libro_negro": "meshes/dlc02/clutter/dlc2blackbook01.nif", "guantelete_daedrico": "meshes/armor/daedric/daedricgauntletsgo.nif",
    "cubo": "meshes/clutter/bucket01.nif", "linterna": "meshes/clutter/common/candlelanternwithcandle01.nif",
    "tomo_conjuracion": "meshes/clutter/books/book02/character assets/spelltomeconjuration.nif",
    "hacha_batalla_orca": "meshes/weapons/orcish/orcishbattleaxe.nif",
    "craneo": "meshes/clutter/bones/humanskullfull.nif",
    "costillar": "meshes/clutter/bones/humanribcagefull.nif",       # p5b: los muertos que levanta la piedra ritual (18-dic)
    "daga_hierro": "meshes/weapons/iron/irondagger.nif",            # p10_4: daga en la izquierda → puño a velocidad de daga
    "flecha_hueso": "meshes/dlc01/weapons/dragonbone/arrow.nif",     # p8_4: flechas de hueso de dragón en el arco ligado
    "libro_negro2": "meshes/clutter/books/book02/dlc2blackbook01.nif",  # p9: el 1.º libro negro salió caja gris (sin textura)
    "diana_disco": "meshes/clutter/common/archerytarget01.nif",         # p7: el trípode solo no se lee como diana
    "diana": "meshes/clutter/common/archerytargettripod01.nif", "engranaje_enano": "meshes/clutter/dwemer/dwarvengear.nif",
    "chatarra_enana": "meshes/clutter/dwemer/dwarvenscrap2.nif", "yunque": "meshes/clutter/blacksmith/blacksmithanvil01.nif",
}
TRANSLUCIDOS = {"espada_ligada", "arco_ligado", "palabra_fus", "atronach_llama"}     # brillo/recorte: sin NIF_OPACO
OPACOS = set(OBJETOS) - TRANSLUCIDOS

# lugares con 3D grande candidato (refs + terreno sin GPU; ciudad dentro de turno.py). uv = coords.json (afín local UESP)
LUGARES = {
    "guardianas": dict(mundo="Tamriel", centro=[2807, -59216], uv=[.5045, .6763], radio=3200, caja_m=4200, ciudad=1600,
                       incluye="clutter/powershrines,landscape/rocks,landscape/trees,landscape/plants,clutter/",
                       paleta={"pasto": "#7f7a46", "tierra": "#655840", "roca": "#76726a", "nieve": "#e8ecf0", "nieve_z": 30000}),
    "hrothgar": dict(mundo="Tamriel", centro=[52071, -36267], uv=[.6145, .5960], radio=7000, caja_m=9000, ciudad=2600,
                     incluye="architecture/highhrothgar,landscape/rocks,landscape/cliffs,landscape/snow,clutter/",
                     paleta={"pasto": "#80806e", "tierra": "#66625a", "roca": "#707074", "nieve": "#eef2f6", "nieve_z": 9000}),
    "dawnguard": dict(mundo="Tamriel", centro=[219678, -109576], uv=[.9932, .8184], radio=4500, caja_m=6000, ciudad=2600,
                      incluye="dlc01/,architecture/,landscape/rocks,landscape/trees,landscape/cliffs,clutter/",
                      paleta={"pasto": "#8f7840", "tierra": "#6e5a3c", "roca": "#6f6a62", "nieve": "#e8ecf0", "nieve_z": 16500}),
}


def run(cmd, **kw):
    env = dict(os.environ, **kw)
    r = subprocess.run([sys.executable, "-I", "-X", "utf8"] + cmd, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env)
    print(" ".join(cmd[:3]), "→", r.returncode, (r.stdout + r.stderr).strip().splitlines()[-4:], flush=True)
    return r.returncode


paso = sys.argv[1] if len(sys.argv) > 1 else "objetos"
pedidos = sys.argv[2:]
os.makedirs(DIO, exist_ok=True)
if paso == "objetos":
    for n, nif in OBJETOS.items():
        if pedidos and n not in pedidos:
            continue
        if os.path.exists(MT + n + ".glb") and not pedidos:
            print("ya está", n)
            continue
        run([K + "modelo.py", "tes", n, nif], **({"NIF_OPACO": "1"} if n in OPACOS else {}))
else:
    for n, P in LUGARES.items():
        if pedidos and n not in pedidos:
            continue
        x, y = P["centro"]
        m = P["caja_m"] + 3000
        if paso == "refs":
            if P["mundo"] != "Tamriel":
                run([K + "esm.py", "saca", "tes", P["mundo"], C + f"{n}_refs.json"])
            run([K + "esm.py", "saca", "tes", "Tamriel", C + f"{n}_tamriel.json", "--caja", str(x - m), str(y - m), str(x + m), str(y + m)])
            if P["mundo"] == "Tamriel":                       # sin mundo propio: los edificios están en la misma caja
                shutil.copyfile(C + f"{n}_tamriel.json", C + f"{n}_refs.json")
        elif paso == "terreno":
            cfg = {"land": [C + f"{n}_tamriel.json"], "agua_z": P.get("agua_z"), "agua_semilla": P.get("agua_semilla"),
                   "centro": [x, y], "uv": P["uv"], "k": .000219, "D": 75, "radio": P["radio"], "caja_m": P["caja_m"], "exag": 1.3,
                   "zocalo": .35, "salida": DIO + n, "px": 768, "semilla": 7, "ruido": .16, "paleta": P["paleta"]}
            json.dump(cfg, open(DIO + f"{n}_cfg.json", "w", encoding="utf-8"), indent=1)
            run([K + "terreno.py", DIO + f"{n}_cfg.json"])
        elif paso == "ciudad":
            ter = json.load(open(DIO + n + ".json", encoding="utf-8"))
            c = P["ciudad"]
            run([K + "ciudad.py", "tes", C + f"{n}_refs.json", f"{n}_pj_ciudad", "--centro", str(x), str(y), str(round(ter["nivel_centro"])),
                 "--incluye", P["incluye"], "--quita", "lod,effects,fx,decal", "--caja", str(x - c), str(y - c), str(x + c), str(y + c)])
