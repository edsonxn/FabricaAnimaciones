# -*- coding: utf-8 -*-
"""Pueblos ENTEROS de New Vegas en su sitio real + su relieve real (receta §R73 / §8.17, como el Strip de _atlas_fo_modelos),
para los lugares candidatos del gancho de fo_armas_nunca (19-dic-2026): Jacobstown (p13).
  python -I -X utf8 videos/fo_armas_nunca/atlas/pueblos.py refs        (solo lee el .esm: sin turno)
  python -I -X utf8 videos/fo_armas_nunca/atlas/pueblos.py terreno     (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo fo_armas_nunca "python -I -X utf8 videos/fo_armas_nunca/atlas/pueblos.py ciudad"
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
DIO = "videos/fo_armas_nunca/atlas/diorama/"
A = json.load(open(C + "afin_mojave.json"))["_M"]
A_SM = json.load(open("videos/fo_armas_nunca/atlas/dlc/afin_sierra_madre.json"))["_M"]   # 5 pares, resid ≤ 5 px/1024
A_LR = json.load(open("videos/fo_armas_nunca/atlas/dlc/afin_divisoria.json", encoding="utf-8"))["_M"]   # 7 pares, resid ≤ 6 px/1024
A_ZN = json.load(open("videos/fo_armas_nunca/atlas/dlc/afin_zion.json", encoding="utf-8"))["_M"]   # 46 pares, resid ≤ 10 px/1024
DESIERTO = {"pasto": "#b49a6a", "tierra": "#8c7350", "roca": "#6e5c49", "nieve": "#ffffff", "nieve_z": None}
QUITA = "lod,effects,fx,sidewalk,decals,decal,litter,curb,lightpollution,lightswl,lightsclose,imposter,glows"

# 19-dic (fo_armas_nunca, p13): Jacobstown, el refugio de los supermutantes en la montaña nevada (marcador «Jacobstown»
# −108 427, 96 470 del .esm). Searchlight y Nellis ya están en ./diorama (copiados de fo_lugares_perturbadores y fo_24_horas).
PUEBLOS = {
    "jacobstown": dict(centro=[-108427, 96470, None], radio=6000, caja_m=10000, ciudad=4500, paleta=dict(nieve="#e6edf0", nieve_z=11650),   # en el juego, nieve en todo el valle
                       incluye="architecture/,clutter/,landscape/rocks,nv_rocks,trees/,dungeons/,jacobstown"),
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
               "paleta": dict(DESIERTO, **P.get("paleta", {}))}
        json.dump(cfg, open(DIO + f"{n}_cfg.json", "w", encoding="utf-8"), indent=1)
        run([K + "terreno.py", DIO + f"{n}_cfg.json"])
    elif paso == "z":
        print(n, round(z_land(n, x, y), 1) if z is None else z)
    elif paso == "ciudad":
        c = P["ciudad"]
        z = z if z is not None else round(z_land(n, x, y))
        run([K + "ciudad.py", "fo", C + f"{n}_wl.json", f"{n}_pueblo", "--centro", str(x), str(y), str(z),
             "--incluye", P["incluye"], "--quita", QUITA + ("," + P["quita_extra"] if P.get("quita_extra") else ""), "--caja", str(x - c), str(y - c), str(x + c), str(y + c)])
