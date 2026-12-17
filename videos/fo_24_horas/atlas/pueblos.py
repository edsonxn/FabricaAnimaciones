# -*- coding: utf-8 -*-
"""Pueblos ENTEROS de New Vegas en su sitio real + su relieve real (receta §R73 / §8.17, como el Strip de _atlas_fo_modelos),
para los lugares candidatos del gancho de fo_24_horas (15-dic-2026): Nipton (la lotería de la Legión, con sus
cruces donde el .esm las pone) y Fortification Hill (el Fuerte de César). Camp Searchlight queda sacado (refs) por si el guion lo pide.
  python -I -X utf8 videos/fo_24_horas/atlas/pueblos.py refs        (solo lee el .esm: sin turno)
  python -I -X utf8 videos/fo_24_horas/atlas/pueblos.py terreno     (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo fo_24_horas "python -I -X utf8 videos/fo_24_horas/atlas/pueblos.py ciudad"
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
DIO = "videos/fo_24_horas/atlas/diorama/"
A = json.load(open(C + "afin_mojave.json"))["_M"]
A_SM = json.load(open("videos/fo_24_horas/atlas/dlc/afin_sierra_madre.json"))["_M"]   # 5 pares, resid ≤ 5 px/1024
A_LR = json.load(open("videos/fo_24_horas/atlas/dlc/afin_divisoria.json", encoding="utf-8"))["_M"]   # 7 pares, resid ≤ 6 px/1024
A_ZN = json.load(open("videos/fo_24_horas/atlas/dlc/afin_zion.json", encoding="utf-8"))["_M"]   # 46 pares, resid ≤ 10 px/1024
DESIERTO = {"pasto": "#b49a6a", "tierra": "#8c7350", "roca": "#6e5c49", "nieve": "#ffffff", "nieve_z": None}
QUITA = "lod,effects,fx,sidewalk,decals,decal,litter,curb,lightpollution,lightswl,lightsclose,imposter,glows"

# 17-dic (fo_24_horas, «los primeros 100 DÍAS»): solo lo NUEVO de este video (los dioramas de lugares siguen en ./diorama).
PUEBLOS = {
    # Base aérea de Nellis (marcadores «Base aérea de Nellis» 34322, 125976 y «Hangares de Nellis» 35606, 145733): centro entre
    # la pista y los hangares (cazas y bombarderos que despegaron y no volvieron)
    "nellis": dict(centro=[35000, 136000, None], radio=7000, caja_m=11000, ciudad=5200,
                   incluye="architecture/,clutter/,vehicles/,landscape/roads,landscape/rocks,nv_rocks,dungeons/,nellis"),
    # Zion (Honest Hearts, mundo NVDLC02ZionCanyon; afín propio dlc/afin_zion.json, 46 pares, ≤ 10 px/1024): centro entre la
    # Cueva de Roca Caída (28121, -22834; diario de Randall Clark) y el Campamento de los Caballos Muertos (27983, -29280)
    "zion": dict(centro=[28050, -25600, None], radio=5600, caja_m=9500, ciudad=4200, juego="fo_hh", mundo="NVDLC02ZionCanyon",
                 afin="zn", incluye="nvdlc02/,architecture/,clutter/,vehicles/,landscape/rocks,nv_rocks,trees/,dungeons/"),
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
    Mf = {"sm": A_SM, "lr": A_LR, "zn": A_ZN}.get(P.get("afin"), A)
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
