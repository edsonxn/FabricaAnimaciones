# -*- coding: utf-8 -*-
"""Pueblos ENTEROS de New Vegas en su sitio real + su relieve real (receta §R73 / §8.17, como el Strip de _atlas_fo_modelos),
para los lugares candidatos del gancho de fo_lugares_perturbadores (15-dic-2026): Nipton (la lotería de la Legión, con sus
cruces donde el .esm las pone) y Fortification Hill (el Fuerte de César). Camp Searchlight queda sacado (refs) por si el guion lo pide.
  python -I -X utf8 videos/fo_lugares_perturbadores/atlas/pueblos.py refs        (solo lee el .esm: sin turno)
  python -I -X utf8 videos/fo_lugares_perturbadores/atlas/pueblos.py terreno     (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo fo_lugares_perturbadores "python -I -X utf8 videos/fo_lugares_perturbadores/atlas/pueblos.py ciudad"
Escala = la del afín del mapa (afin_mojave.json: 3,178e-6 uv por unidad → k = 0,000318 del motor, D = 100), sin giro.
"""
import json
import os
import subprocess
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(RAIZ)
K = "nucleo/atlas3d/bethesda/"
C = "videos/_kit_atlas3d/bethesda_crudo/fo/"
DIO = "videos/fo_lugares_perturbadores/atlas/diorama/"
A = json.load(open(C + "afin_mojave.json"))["_M"]
A_SM = json.load(open("videos/fo_lugares_perturbadores/atlas/dlc/afin_sierra_madre.json"))["_M"]   # 5 pares, resid ≤ 5 px/1024
A_LR = json.load(open("videos/fo_lugares_perturbadores/atlas/dlc/afin_divisoria.json", encoding="utf-8"))["_M"]   # 7 pares, resid ≤ 6 px/1024
DESIERTO = {"pasto": "#b49a6a", "tierra": "#8c7350", "roca": "#6e5c49", "nieve": "#ffffff", "nieve_z": None}
QUITA = "lod,effects,fx,sidewalk,decals,decal,litter,curb,lightpollution,lightswl,lightsclose,imposter,glows"

# centro = el edificio que nombra el lugar (posición del .esm): ayuntamiento de Nipton, tienda de César
PUEBLOS = {
    "nipton": dict(centro=[-33136, -89928, 6920], radio=5200, caja_m=9000, ciudad=2600,
                   incluye="architecture/,furniture/nv_crucifix,clutter/,vehicles/,landscape/roads,nv_rocks,landscape/rocks,trees/"),
    "fortification": dict(centro=[88267, 46380, 7935], radio=5200, caja_m=9000, ciudad=2800,
                          incluye="architecture/,furniture/,landscape/moat,nv_rocks,landscape/rocks,trees/"),
    # Sierra Madre (Dead Money, mundo NVDLC01Villa de DeadMoney.esm): centro = la fuente de la villa (marcador del .esm). El
    # casino «nvdlc01_sierramadreext» va aparte (-9705, 19547: telón gigante al N); su papel = dlc/sierra_madre_original.png
    "sierra": dict(centro=[-10334, 10349, 0], radio=5200, caja_m=9000, ciudad=3200, juego="fo_dm", mundo="NVDLC01Villa",
                   afin="sm", incluye="nvdlc01/architecture/,architecture/,nvdlc01/clutter/,landscape/rocks",
                   # 15-dic (T1 gancho): el relieve se corre al N para que el CASINO (-9705, 19547) quede APOYADO dentro del
                   # diorama (las celdas LAND de la Villa llegan a y = 20480; la villa baja hasta y ≈ 7150)
                   ter_centro=[-10000, 13800], ter_radio=6600),
    # 15-dic, plan de tomas T2-T6 (puestos 25-21): centro = marcador del .esm (`mapas/marcadores_nv.json`); z = None → se mide
    # en el LAND sacado (paso refs) para `ciudad`
    # Bitter Springs: centro corrido al SO (marcador 73323, 88910) para que entren el campo, la bandera al revés (73265, 93256)
    # y las 12 tumbas (x 66 850-68 140, y 87 250-88 500); tumbas, cascos y banderas van APARTE (sacar_modelos tanda3) para animarlos
    "bitter_springs": dict(centro=[70300, 90000, None], radio=6000, caja_m=9500, ciudad=3900, quita_extra="graves,khanhelmet,flags/,flagpole",
                           incluye="architecture/,furniture/,clutter/,landscape/rocks,nv_rocks,trees/,vehicles/,dungeons/"),
    "charlie": dict(centro=[4817, -50100, None], radio=4200, caja_m=8000, ciudad=2000,
                    incluye="architecture/,furniture/,clutter/,vehicles/,landscape/rocks,nv_rocks,trees/"),
    "black_mountain": dict(centro=[3171, 11634, None], radio=6000, caja_m=10000, ciudad=3000,
                           incluye="architecture/,furniture/,clutter/,landscape/rocks,nv_rocks,trees/,vehicles/"),
    "searchlight": dict(centro=[26319, -96652, None], radio=5200, caja_m=9000, ciudad=2800,
                        incluye="architecture/,furniture/,clutter/,vehicles/,landscape/roads,landscape/rocks,nv_rocks,trees/"),
    # Hopeville (Lonesome Road, mundo NVDLC04Road01World, NO el de la Divisoria): centro entre el cuartel, las dos entradas,
    # la estación de carga y el búnker del silo (marcadores del .esm; afín propio afin_divisoria.json, 15-dic: T8)
    "hopeville": dict(centro=[2000, 5000, None], radio=6000, caja_m=9500, ciudad=4200, juego="fo_lr", mundo="NVDLC04Road01World",
                      afin="lr", incluye="nvdlc04/,architecture/,clutter/,vehicles/,landscape/rocks,nv_rocks,dungeons/"),
}


def z_land(n, x, y):
    """altura del suelo del juego en (x, y), del LAND sacado en el paso refs (terreno.rejilla/muestrea)."""
    sys.path.insert(0, K)
    import numpy as np
    import terreno as T
    H, _, ox, oy = T.rejilla([C + f"{n}_wl.json"])
    return float(T.muestrea(np.nan_to_num(H, nan=float(np.nanmin(H))), np.array([x], float), np.array([y], float), ox, oy)[0])


def uv(x, y, M=None):
    M = M or A
    return [round(x * M[0][0] + y * M[1][0] + M[2][0], 4), round(x * M[0][1] + y * M[1][1] + M[2][1], 4)]


def run(cmd):
    r = subprocess.run([sys.executable, "-I", "-X", "utf8"] + cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(" ".join(cmd[:3]), "→", r.returncode, (r.stdout + r.stderr).strip().splitlines()[-3:], flush=True)


paso = sys.argv[1] if len(sys.argv) > 1 else "refs"
os.makedirs(DIO, exist_ok=True)
for n, P in PUEBLOS.items():
    x, y, z = P["centro"]
    m = P["caja_m"] + 2000
    Mf = {"sm": A_SM, "lr": A_LR}.get(P.get("afin"), A)
    kf = round(abs(Mf[0][0]) * 100, 6)                    # unidades del motor por unidad del juego (D = 100)
    if len(sys.argv) > 2 and n not in sys.argv[2:]:
        continue
    if paso == "refs":
        run([K + "esm.py", "saca", P.get("juego", "fo"), P.get("mundo", "WastelandNV"), C + f"{n}_wl.json", "--caja", str(x - m), str(y - m), str(x + m), str(y + m)])
    elif paso == "terreno":
        tx, ty = P.get("ter_centro", [x, y])
        cfg = {"land": [C + f"{n}_wl.json"], "centro": [tx, ty], "uv": uv(tx, ty, Mf), "k": kf, "D": 100, "radio": P.get("ter_radio", P["radio"]),
               "caja_m": P["caja_m"], "exag": 1.3, "zocalo": .35, "salida": DIO + n, "px": 768, "semilla": 5, "ruido": .17,
               "paleta": DESIERTO}
        json.dump(cfg, open(DIO + f"{n}_cfg.json", "w", encoding="utf-8"), indent=1)
        run([K + "terreno.py", DIO + f"{n}_cfg.json"])
    elif paso == "z":
        print(n, round(z_land(n, x, y), 1) if z is None else z)
    elif paso == "ciudad":
        c = P["ciudad"]
        z = z if z is not None else round(z_land(n, x, y))
        run([K + "ciudad.py", "fo", C + f"{n}_wl.json", f"{n}_pueblo", "--centro", str(x), str(y), str(z),
             "--incluye", P["incluye"], "--quita", QUITA + ("," + P["quita_extra"] if P.get("quita_extra") else ""), "--caja", str(x - c), str(y - c), str(x + c), str(y + c)])
