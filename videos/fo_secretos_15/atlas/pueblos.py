# -*- coding: utf-8 -*-
"""ESCENARIOS de las 6 tomas (fo_secretos_15): los sitios reales de New Vegas a DOS escalas (24-dic-2026).
  · zona   = el lugar entero con su relieve (LAND del .esm)       · persona (k .004) = el mismo sitio a la medida de los actores:
    un hombre mide .51 y el remolque 3,6; decorado y gente guardan la proporción del juego.
  python -I -X utf8 videos/fo_secretos_15/atlas/pueblos.py terreno [n …]     (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo fo_secretos_15 "python -I -X utf8 videos/fo_secretos_15/atlas/pueblos.py ciudad [n …]"
Las refs (paso `esm.py saca`) ya están en bethesda_crudo/fo/<refs>_wl.json. Interiores: interior.py.
"""
import json, os, subprocess, sys

RAIZ = "C:/FabricaAnimaciones"
os.chdir(RAIZ)
K, C, AQ = "nucleo/atlas3d/bethesda/", "videos/_kit_atlas3d/bethesda_crudo/fo/", "videos/fo_secretos_15/atlas/"
DIO, MF = AQ + "diorama/", "videos/_kit_atlas3d/modelos_fo/"
A = json.load(open(C + "afin_mojave.json"))["_M"]
DESIERTO = {"pasto": "#b49a6a", "tierra": "#8c7350", "roca": "#6e5c49", "nieve": "#ffffff", "nieve_z": None}
QUITA = "lod,effects,fx,sidewalk,litter,curb,lightpollution,lightswl,lightsclose,imposter,glows,marker,collision"
BASE = "architecture/,clutter/,landscape/rocks,nv_rocks,trees/,dungeons/,furniture/,vehicles/,plants/,scol/,weapons/,ammo/"
P = 0.004
# refs, centro [x, y, z (None = suelo)], radio del relieve, k (motor por unidad), ciudad = medio lado de lo construido
SITIOS = {
    "hh_fabrica": dict(refs="hh_tools", centro=[-19400, 113550, 4357], radio=2700, k=.0012, ciudad=2300, plano=1),
    "chance_tumba": dict(refs="chance", centro=[-72139, 25942, None], radio=950, k=P, ciudad=900, quita=",grave02a"),
    "cementerio": dict(refs="goodsprings_cem", centro=[-61950, 12850, None], radio=950, k=P, ciudad=900),
    "lone_wolf": dict(refs="lone_wolf", centro=[-70816, -30350, None], radio=1250, k=.0032, ciudad=1150, sin_caja=[-71310, -30630, -70285, -30150, 8105]),
    "drifter_camp": dict(refs="drifter", centro=[40000, 14090, None], radio=950, k=P, ciudad=900),
    "wolfhorn_rancho": dict(refs="wolfhorn", centro=[-8200, -85600, None], radio=3300, k=.001, ciudad=3000),
    "wolfhorn_casa": dict(refs="wolfhorn", centro=[-7300, -86150, None], radio=1050, k=.0032, ciudad=980),
    "wolfhorn_colina": dict(refs="wolfhorn", centro=[-9930, -83680, None], radio=800, k=P, ciudad=760),
    "presa_hoover": dict(refs="hoover", centro=[74816, 25600, 0], radio=7600, k=.00055, ciudad=7400, incluye="architecture/hooverdam,electricity,powerstation"),
    "helios_uno": dict(refs="helios", centro=[21081, -2800, None], radio=5200, k=.0008, ciudad=5000, incluye="helios,architecture/"),
}
# interiores (casa de muñecas): refs filtradas por altura y techo cortado (corta_blender.py)
INTER = {
    "hh_oficinas": dict(refs="hh_int", z=[8090, 8420], centro=[2240, 3024, 8128], corte=8128 + 205),
    # el remolque de Lone Wolf aparte (con todo lo de dentro y las antenas): se levanta y gira solo (T3)
    "lone_remolque": dict(refs="lone_wolf", z=[8105, 8700], centro=[-70816, -30382, 8134], corte=8322, caja=[-71310, -30630, -70285, -30150], solo=["mobilehome", "antenna"]),
    "aces_teatro": dict(refs="aces", z=[8440, 9000], centro=[5264, 2715, 8512], corte=None, caja=[4700, 1900, 5620, 3480]),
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
            cfg = dict(land=[C + S["refs"] + "_wl.json"], centro=[x, y], uv=uv(x, y), k=S["k"], D=100, radio=S["radio"], caja_m=S["radio"] * 1.35, exag=1.0,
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
                 "--quita", QUITA + S.get("quita", ""), "--caja", str(x - c), str(y - c), str(x + c), str(y + c)])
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
