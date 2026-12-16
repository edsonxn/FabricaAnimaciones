# -*- coding: utf-8 -*-
"""Modelos REALES de Skyrim SE para las tomas Atlas de tes_recompensas_nunca (16-dic-2026, estilo_atlas3d §8.17).
Objetos (los que se reciben y se quedan fijos a tu nivel) + lugares (ciudad/terreno real) → videos/_kit_atlas3d/modelos_tes/.
Rutas .nif sacadas del .esm (atlas/objetos_esm.py: WEAP → MODL, ARMO → MOD2 = modelo en el suelo). Nada de esto va a git.

  python -I -X utf8 videos/tes_recompensas_nunca/atlas/sacar_modelos.py refs riften        (solo lee el .esm: sin turno)
  python -I -X utf8 videos/tes_recompensas_nunca/atlas/sacar_modelos.py terreno riften     (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo tes_recompensas_nunca "python -I -X utf8 videos/tes_recompensas_nunca/atlas/sacar_modelos.py objetos"
  python nucleo/atlas3d/turno.py --yo tes_recompensas_nunca "python -I -X utf8 videos/tes_recompensas_nunca/atlas/sacar_modelos.py ciudad riften"
"""
import json
import os
import subprocess
import sys
sys.stdout.reconfigure(encoding="utf-8")

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(RAIZ)
K = "nucleo/atlas3d/bethesda/"
C = "videos/_kit_atlas3d/bethesda_crudo/tes/"
MT = "videos/_kit_atlas3d/modelos_tes/"
DIO = "videos/tes_recompensas_nunca/atlas/diorama/"

# objeto → .nif de MUNDO (el que se ve tirado en el suelo / en el expositor). EDID del .esm entre paréntesis.
OBJETOS = {
    "obj_escalofrio": "meshes/weapons/glass/glassswordchillrend.nif",            # TG07Chillrend001-006 (Escalofrío)
    "obj_hoja_ruisenor": "meshes/weapons/nightingale/nightingalesword.nif",      # NightingaleBlade01-05
    "obj_arco_ruisenor": "meshes/weapons/nightingale/nightingalebow.nif",        # NightingaleBow01-05
    "obj_hoja_negra_gauldur": "meshes/weapons/draugr/draugrmagicsword.nif",      # dunFolgunthurMikrulSword (usa draugrsword; el
                                                                                 # brillo mágico es otro .nif: ver PLAN.md)
    "obj_espada_antigua": "meshes/weapons/draugr/draugrsword.nif",               # Hoja Pálida (dunFrostmereCryptPaleBlade) y Hoja negra
    "obj_arco_negro_gauldur": "meshes/weapons/draugr/draugrbowskinned.nif",      # dunGeirmundSigdisBow02-06
    "obj_daga_valdr": "meshes/weapons/steel/steeldagger.nif",                    # dunMossMotherValdrDagger
    "obj_escudo_ensangrentados": "meshes/weapons/spikedshield/spikedshield.nif",  # dunTargeOfTheBloodedShield
    "obj_espada_harkon": "meshes/dlc01/weapons/vampire/sword.nif",               # DLC1HarkonsSword
    "obj_amuleto_articulacion": "meshes/armor/amuletsandrings/talismanoftreachery/talismanoftreacherygo.nif",  # TGAmuletofArticulation
    "obj_yelmo_yngol": "meshes/armor/yngolshelm/yngolshelm_go.nif",              # DunYngolBarrowSteelPlateHelmet
    "obj_amuleto_gauldur": "meshes/armor/amuletsandrings/ancientnord/ancientnordamuletgo.nif",               # dunGauldurAmulet
    # utilería del gancho / mesa
    "aspen01": "meshes/landscape/trees/treeaspen01.nif", "aspen03": "meshes/landscape/trees/treeaspen03.nif",
    "cofre_noble": "meshes/clutter/upperclass/upperchest01.nif", "cofre_nordico": "meshes/clutter/ruins/ruins_largechest.nif",
    "vitrina": "meshes/clutter/displaycases/displaycaselgflat01.nif",      # Escalofrío está en una vitrina de la Mansión Riftweald
    "placa_arma": "meshes/clutter/weaponrack/wrplaque01.nif",
    # 16-dic, tras investigacion.md: hacha de Carrera Blanca = hacha de guerra genérica por nivel (8 materiales), armas de thane,
    # Azote de dragones (katana akaviri), Miraak (espada + máscara), Aro de mago (diadema)
    "hacha_1_hierro": "meshes/weapons/iron/waraxe.nif", "hacha_2_acero": "meshes/weapons/steel/steelwaraxe.nif",
    "hacha_3_orco": "meshes/weapons/orcish/orcishhandaxe.nif", "hacha_4_enano": "meshes/weapons/dwarven/dwarvenhandaxe.nif",
    "hacha_5_elfico": "meshes/weapons/elven/elvenwaraxe.nif", "hacha_6_cristal": "meshes/weapons/glass/glasswaraxe.nif",
    "hacha_7_ebano": "meshes/weapons/ebony/ebonywaraxe.nif", "hacha_8_daedrico": "meshes/weapons/daedric/daedricwaraxe.nif",
    "espada_hierro": "meshes/weapons/iron/longsword.nif", "espada_acero": "meshes/weapons/steel/steelsword.nif",
    "espada_ebano": "meshes/weapons/ebony/ebonysword.nif", "espada_daedrica": "meshes/weapons/daedric/daedricsword.nif",
    "obj_azote_dragones": "meshes/weapons/akaviri/bladessword.nif",
    "obj_espada_miraak": "meshes/dlc02/weapons/miraak/miraaksword.nif",
    "obj_mascara_miraak": "meshes/dlc02/clothes/miraakrobes/miraakhelm_gnd.nif",
    "obj_aro_mago": "meshes/armor/circlets/circlet2_go.nif",
}
OPACOS = {"hacha_1_hierro", "hacha_2_acero", "hacha_3_orco", "hacha_4_enano", "hacha_5_elfico", "hacha_6_cristal", "hacha_7_ebano",
          "hacha_8_daedrico", "espada_hierro", "espada_acero", "espada_ebano", "espada_daedrica", "obj_azote_dragones", "obj_espada_miraak",
          "obj_mascara_miraak", "obj_aro_mago", "obj_escalofrio", "obj_hoja_ruisenor", "obj_arco_ruisenor", "obj_hoja_negra_gauldur", "obj_espada_antigua",
          "obj_arco_negro_gauldur", "obj_daga_valdr", "obj_escudo_ensangrentados", "obj_espada_harkon",
          "obj_amuleto_articulacion", "obj_yelmo_yngol", "obj_amuleto_gauldur", "cofre_noble", "cofre_nordico", "vitrina", "placa_arma"}
# armadura del Ruiseñor = 4 piezas de suelo juntas (torso, capucha, guantes, botas), separadas para que se vean
ARMADURA = ["meshes/armor/nightingale/m/torsognd.nif@0,0,0,0", "meshes/armor/nightingale/m/cowlgnd.nif@0,0,46,0",
            "meshes/armor/nightingale/m/gauntletsgnd.nif@30,0,8,0", "meshes/armor/nightingale/m/bootsgnd.nif@-30,0,0,0"]

# lugares: centro en coordenadas del juego (marcador UESP / refs del .esm) y uv = el ícono DIBUJADO en el papel
LUGARES = {
    # Riften (Escalofrío en la Mansión Riftweald; Gremio de Ladrones): RiftenWorld comparte coordenadas con Tamriel
    "riften": dict(mundo="RiftenWorld", centro=[173600, -96400], uv=[.877, .787], radio=6200, caja_m=9000, ciudad=5200,
                   incluye="architecture/,landscape/rocks,landscape/trees,landscape/cliffs,clutter/docks,clutter/boats",
                   paleta={"pasto": "#8f7840", "tierra": "#6e5a3c", "roca": "#6f6a62", "nieve": "#e8ecf0", "nieve_z": 16500}, agua_z=10624, agua_semilla=[[164000, -96400], [168000, -92000]]),   # agua = XCLW de las celdas del lago Honrich
    # Carrera Blanca (Hacha de Carrera Blanca, Balgruuf en la Cuenca del Dragón): WhiterunWorld comparte coordenadas con Tamriel
    "whiterun": dict(mundo="WhiterunWorld", centro=[22600, -3600], uv=[.544, .515], radio=6200, caja_m=9000, ciudad=6200,
                     incluye="architecture/,landscape/rocks,landscape/trees,landscape/cliffs,clutter/",
                     paleta={"pasto": "#8b8448", "tierra": "#6e5f40", "roca": "#77736a", "nieve": "#e8ecf0", "nieve_z": 30000}),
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
    if not pedidos or "obj_armadura_ruisenor" in pedidos:
        if not os.path.exists(MT + "obj_armadura_ruisenor.glb") or pedidos:
            run([K + "modelo.py", "tes", "obj_armadura_ruisenor", *ARMADURA], NIF_OPACO="1")
else:
    for n, P in LUGARES.items():
        if pedidos and n not in pedidos:
            continue
        x, y = P["centro"]
        m = P["caja_m"] + 3000
        if paso == "refs":
            run([K + "esm.py", "saca", "tes", P["mundo"], C + f"{n}_refs.json"])
            run([K + "esm.py", "saca", "tes", "Tamriel", C + f"{n}_tamriel.json", "--caja", str(x - m), str(y - m), str(x + m), str(y + m)])
        elif paso == "terreno":
            cfg = {"land": [C + f"{n}_tamriel.json"],      # solo Tamriel: el LAND de RiftenWorld dejaba un rectángulo
                   "agua_z": P.get("agua_z"), "agua_semilla": P.get("agua_semilla"), "centro": [x, y], "uv": P["uv"], "k": .000219,
                   "D": 75, "radio": P["radio"], "caja_m": P["caja_m"], "exag": 1.3, "zocalo": .35, "salida": DIO + n,
                   "px": 768, "semilla": 7, "ruido": .16, "paleta": P["paleta"]}
            json.dump(cfg, open(DIO + f"{n}_cfg.json", "w", encoding="utf-8"), indent=1)
            run([K + "terreno.py", DIO + f"{n}_cfg.json"])
        elif paso == "ciudad":
            ter = json.load(open(DIO + n + ".json", encoding="utf-8"))
            c = P["ciudad"]
            run([K + "ciudad.py", "tes", C + f"{n}_refs.json", f"{n}_rn_ciudad" if n == "whiterun" else f"{n}_ciudad",    "--centro", str(x), str(y), str(round(ter["nivel_centro"])),
                 "--incluye", P["incluye"], "--quita", "lod,effects,fx,decal", "--caja", str(x - c), str(y - c), str(x + c), str(y + c)])
