# -*- coding: utf-8 -*-
"""ESCENARIOS de las 6 tomas (fo_misiones_crueles): los sitios reales de New Vegas a DOS escalas (24-dic-2026).
  · zona   = el lugar entero con su relieve (LAND del .esm)       · persona (k .004) = el mismo sitio a la medida de los actores:
    un hombre mide .51 y el remolque 3,6; decorado y gente guardan la proporción del juego.
  python -I -X utf8 videos/fo_misiones_crueles/atlas/pueblos.py terreno [n …]     (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo fo_misiones_crueles "python -I -X utf8 videos/fo_misiones_crueles/atlas/pueblos.py ciudad [n …]"
Las refs (paso `esm.py saca`) ya están en bethesda_crudo/fo/<refs>_wl.json. Interiores: interior.py.
"""
import json, os, subprocess, sys

RAIZ = "C:/FabricaAnimaciones"
os.chdir(RAIZ)
K, C, AQ = "nucleo/atlas3d/bethesda/", "videos/_kit_atlas3d/bethesda_crudo/fo/", "videos/fo_misiones_crueles/atlas/"
DIO, MF = AQ + "diorama/", "videos/_kit_atlas3d/modelos_fo/"
A = json.load(open(C + "afin_mojave.json"))["_M"]
DESIERTO = {"pasto": "#b49a6a", "tierra": "#8c7350", "roca": "#6e5c49", "nieve": "#ffffff", "nieve_z": None}
QUITA = "lod,effects,fx,sidewalk,litter,curb,lightpollution,lightswl,lightsclose,imposter,glows,marker,collision"
BASE = "architecture/,clutter/,landscape/rocks,nv_rocks,trees/,dungeons/,furniture/,vehicles/,plants/,scol/,weapons/,ammo/"
P = 0.004
LUG = json.load(open(AQ + "mapas/lugares.json", encoding="utf-8"))
# refs, centro [x, y, z (None = suelo)], radio del relieve, k (motor por unidad), ciudad = medio lado de lo construido
GLOW = "lod,effects/,fx,litter,imposter,marker,collision,lightpollution,shadow"
SITIOS = {
    # T1 la chatarrería de Gibson entera, a la medida de los actores
    "gibson_patio": dict(refs="mis_gibson", centro=[24100, -20150, None], radio=3300, k=P, ciudad=3200, incluye=BASE + "landscape/roads,architecture/wasteland", quita=",blackplane,watercooler"),
    # ---- T2-T6 (30-dic): sitios medidos con la posición REAL de cada personaje en el .esm (_refs2.py)
    "repconn_zona": dict(refs="mis_repconn", centro=[-8700, -30300, None], radio=5600, k=.0011, ciudad=5400, incluye=BASE + "landscape/roads,architecture/wasteland"),
    "repconn_domo": dict(refs="mis_repconn", centro=[-12800, -37900, None], radio=2600, k=.0022, ciudad=2500, incluye=BASE + "landscape/roads,architecture/wasteland"),
    "granjas_campo": dict(refs="mis_granjas", centro=[-5200, 85700, None], radio=2900, k=P, ciudad=2800, incluye=BASE + "landscape/roads,landscape/crop,architecture/wasteland"),
    "aerotech_campo": dict(refs="mis_aerotech", centro=[-500, 74900, None], radio=2700, k=P, ciudad=2600, incluye=BASE + "landscape/roads,architecture/wasteland"),
    "freeside_rey": dict(refs="mis_freeside", centro=[1750, -2250, 1010], radio=2500, k=P, ciudad=2400, uv="freeside_s_east_gate", q0=GLOW + ",lightbeam", incluye=BASE + "landscape/roads"),
    "strip_banca": dict(refs="mal_strip", centro=[1040, 1700, 1024], radio=2600, k=P, ciudad=2500, uv="the_strip_north_gate", q0=GLOW + ",lightbeam", incluye="architecture/,trees/,clutter/,plants/nv,scol/,furniture/"),
    "cotton_jaula": dict(refs="mis_cotton", centro=[65200, -88900, None], radio=3300, k=P, ciudad=3200, incluye=BASE + "landscape/roads,architecture/wasteland"),
}
INTER = {
    # T2 el foso de lanzamiento REAL de REPCONN (RocketLabBasement): tres cohetes en sus rampas y el cuarto de control; `corte` quita el techo
    "repconn_foso": dict(refs="mis_lab_b", z=[6600, 8700], centro=[9000, -3150, 7136], caja=[7300, -5400, 10950, 0], corte=7136 + 900),
    # T2/T3 el Refugio 34 REAL (celdas Vault34b y Vault34c): salas inundadas, tubería y la terminal
    "v34_sala": dict(refs="mis_v34b", z=[5980, 6700], centro=[3200, -1400, 6080], caja=[1100, -3300, 4600, -700], corte=6250),
    "v34_agua": dict(refs="mis_v34b", z=[5600, 6500], centro=[2700, 600, 5816], caja=[1100, -1100, 4600, 3100], corte=6010),
    "v34_reactor": dict(refs="mis_v34b", z=[5600, 6500], centro=[1800, 500, 5816], caja=[1330, 130, 2330, 1130], corte=6060),
    "v34_terminal": dict(refs="mis_v34b", z=[5980, 6700], centro=[3232, -1300, 6080], caja=[2650, -2000, 3950, -760], corte=6270),
    "v34_c": dict(refs="mis_v34c", z=[5600, 6600], centro=[1100, 1900, 5808], caja=[-1000, 200, 3000, 4100], corte=6010),
}


def z_land(n, x, y):
    sys.path.insert(0, K)
    import numpy as np, terreno as T
    H, _, ox, oy = T.rejilla([C + f"{n}_wl.json"])
    return round(float(T.muestrea(np.nan_to_num(H, nan=float(np.nanmin(H))), np.array([x], float), np.array([y], float), ox, oy)[0]))


def uv(x, y):
    return [round(x * A[0][i] + y * A[1][i] + A[2][i], 5) for i in (0, 1)]


def run(cmd, blender=False):
    r = subprocess.run(cmd if blender else [sys.executable, "-I", "-X", "utf8"] + cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    ls = [l for l in (r.stdout + r.stderr).strip().splitlines() if not blender or l.startswith(("CORTE", "GLB", "Trace", "Error"))]
    print(" ".join(str(c) for c in cmd[:4])[-110:], "→", r.returncode, ls[-3:], flush=True)


if __name__ == "__main__":
    paso, sel = sys.argv[1], sys.argv[2:]
    os.makedirs(DIO, exist_ok=True)
    for n, S in SITIOS.items():
        if sel and n not in sel:
            continue
        x, y, z = S["centro"]
        z = z if z is not None else z_land(S["refs"], x, y)
        if paso == "terreno":
            cfg = dict(land=[C + S["refs"] + "_wl.json"], centro=[x, y], uv=(LUG[S["uv"]]["uv"] if S.get("uv") else uv(x, y)), k=S["k"], D=100, radio=S["radio"], caja_m=S["radio"] * 1.35, exag=1.0,
                       zocalo=.35, salida=DIO + n, px=768, semilla=5, ruido=.12 if S["k"] < .003 else .07, paleta=DESIERTO)
            json.dump(cfg, open(DIO + f"{n}_cfg.json", "w", encoding="utf-8"), indent=1)
            run([K + "terreno.py", DIO + f"{n}_cfg.json"])
        elif paso == "ciudad":
            if "--faltan" in sel and os.path.exists(MF + f"sec_{n}.glb"):
                continue
            c = S["ciudad"]; f_ = C + S["refs"] + "_wl.json"
            if S.get("sin_caja"):
                q = S["sin_caja"]; d = json.load(open(f_, encoding="utf-8"))
                d["refs"] = [r for r in d["refs"] if not (q[0] <= r[1] <= q[2] and q[1] <= r[2] <= q[3] and r[3] >= q[4])]
                f_ = C + f"_{n}_sel.json"; json.dump(d, open(f_, "w", encoding="utf-8"))
            run([K + "ciudad.py", "fo", f_, f"sec_{n}", "--centro", str(x), str(y), str(z), "--incluye", S.get("incluye", BASE),
                 "--quita", S.get("q0", QUITA) + S.get("quita", ""), "--caja", str(x - c), str(y - c), str(x + c), str(y + c)])
    for n, S in INTER.items():
        if paso != "ciudad" or (sel and n not in sel):
            continue
        d = json.load(open(C + S["refs"] + "_wl.json", encoding="utf-8"))
        d["refs"] = [r for r in d["refs"] if S["z"][0] <= r[3] <= S["z"][1]]
        f = C + f"_{n}_sel.json"
        json.dump(d, open(f, "w", encoding="utf-8"))
        b = S.get("caja") or [-1e6, -1e6, 1e6, 1e6]
        run([K + "ciudad.py", "fo", f, f"sec_{n}", "--centro", *[str(v) for v in S["centro"]], "--incluye", BASE + ",decals/", "--quita",
             "lod,effects,fx,lightpollution,marker,collision,occlusion", "--caja", *[str(v) for v in b]])
        if S["corte"]:
            run(["C:/Program Files/Blender Foundation/Blender 4.2/blender.exe", "-b", "--factory-startup", "--python", AQ + "corta_blender.py", "--",
                 MF + f"sec_{n}.glb", MF + f"sec_{n}_abierto.glb", str(S["corte"] - S["centro"][2]),
                 *([S["solo"][0], S["solo"][1], str(S["corte"] - S["centro"][2])] if S.get("solo") else [])], blender=True)
