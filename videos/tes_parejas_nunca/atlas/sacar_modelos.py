# -*- coding: utf-8 -*-
"""Modelos REALES de Skyrim SE para las tomas Atlas de tes_parejas_nunca (17-dic-2026, estilo_atlas3d §8.17).
Copia del MECANISMO de tes_recompensas_nunca/atlas/sacar_modelos.py (no de sus escenas, §R58). Objetos de la boda + lugares
(ciudad/terreno real) → videos/_kit_atlas3d/modelos_tes/ (compartido, fuera de git). Rutas .nif del .esm con atlas/objetos_esm.py.

  python -I -X utf8 videos/tes_parejas_nunca/atlas/objetos_esm.py mara matrim …        (solo lee el .esm: sin turno)
  python nucleo/atlas3d/turno.py --yo tes_parejas_nunca "python -I -X utf8 videos/tes_parejas_nunca/atlas/sacar_modelos.py objetos"
  python -I -X utf8 videos/tes_parejas_nunca/atlas/sacar_modelos.py refs <lugar>           (solo lee el .esm: sin turno)
  python -I -X utf8 videos/tes_parejas_nunca/atlas/sacar_modelos.py terreno <lugar>        (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo tes_parejas_nunca "python -I -X utf8 videos/tes_parejas_nunca/atlas/sacar_modelos.py ciudad <lugar>"
Riften (gancho, Templo de Mara) NO se vuelve a sacar: su diorama está copiado en atlas/diorama/riften_* y la ciudad es
videos/_kit_atlas3d/modelos_tes/riften_ciudad.glb (502 refs, incluye rttempleofmara01 en 176768, −97024, z 11136).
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
DIO = "videos/tes_parejas_nunca/atlas/diorama/"

# objeto → .nif de MUNDO (el que se ve en el suelo / en el expositor). EDID del .esm entre paréntesis.
OBJETOS = {
    "obj_amuleto_mara": "meshes/armor/amuletsandrings/mara/maraamuletgo.nif",        # ReligiousMaraLove 000C891B (Amuleto de Mara)
    "obj_anillo_matrimonio": "meshes/armor/amuletsandrings/goldringgo.nif",          # MarriageBondofMatrimony 000C5809
    "obj_corona_boda": "meshes/clothes/weddingdress/wreathgo.nif",                   # ClothesWeddingWreath 0008895A
    "cuenco_mara": "meshes/architecture/riften/clutter/riftentempleofmarabowl01.nif",  # braseros de la plaza del templo (2 refs)
}
OPACOS = {"obj_amuleto_mara", "obj_anillo_matrimonio", "cuenco_mara"}     # la corona lleva hojas con recorte alfa: sin NIF_OPACO
# utilería de las parejas (investigacion.md, 17-dic): rutas del .bsa (bsa.py busca)
OBJETOS.update({
    "colmillo_mamut": "meshes/clutter/ingredients/mammothtusk.nif",       # 11 Ysolda (requisito)
    "savia_arbol": "meshes/clutter/quest/sleepingtreesap01.nif",           # 11 Ysolda (la trampa: savia de Árbol Somnoliento)
    "moneda_oro": "meshes/clutter/coin01.nif",                             # 12 Angrenor (boda por 1 moneda)
    "bolsa_monedas": "meshes/plants/coinbaglarge.nif",                     # 2 Taarie / tienda del cónyuge
    "cama_noble_doble": "meshes/furniture/noble/noblebeddouble01.nif",     # 8 Anwen / 6 Jordis / 5 Uthgerd (+15 % imposible)
    "altar_mara": "meshes/clutter/shrines/shrinemara.nif",                 # altar de Mara (gancho / cierre)
    "estatua_mago": "meshes/architecture/winterhold/magestatue.nif",       # 15-14 Colegio de Hibernalia
})
OBJETOS.update({   # fase 2 (17-dic)
    "garra_dorada": "meshes/clutter/ruins/ruinsdragonclaw01.nif",          # 9 Camila (la garra dorada de Lucano)
    "espada_cercenadora": "meshes/weapons/glass/glasssword.nif",           # 10 Mjoll (Cercenadora sombría = FFRiften09Grimsever)
    "saco_dormir": "meshes/furniture/bedroll/bedroll01.nif",               # 7 Benor (sin cama)
    "llave": "meshes/clutter/key01.nif",                                   # 7 Benor (sin llave) / 12 casa Aretino
})
OPACOS |= {"garra_dorada", "espada_cercenadora", "saco_dormir", "llave"}
OPACOS |= {"colmillo_mamut", "moneda_oro", "bolsa_monedas", "cama_noble_doble", "altar_mara", "estatua_mago"}

# lugares de las parejas: se llenan con investigacion.md (centro = marcador UESP / refs del .esm; uv = ícono DIBUJADO del papel)
LUGARES = {
    # Colegio de Hibernalia (15 Onmund, 14 Brelyna): está en el mundo Tamriel (sin mundo propio) → refs = la caja de Tamriel
    "colegio": dict(mundo="Tamriel", centro=[116259, 111530], uv=[.7447, .1762], radio=6200, caja_m=9000, ciudad=5600,
                    incluye="architecture/winterhold,landscape/rocks,landscape/trees,landscape/cliffs,landscape/snow,clutter/",
                    paleta={"pasto": "#7d7a66", "tierra": "#5e5a50", "roca": "#6c6c6e", "nieve": "#eef2f6", "nieve_z": 0},
                    agua_z=-14000, agua_semilla=[[116259, 118500], [123000, 111530]]),   # mar de Fantasmas: agua por defecto del mundo Tamriel (WRLD DNAM = −14000)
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
