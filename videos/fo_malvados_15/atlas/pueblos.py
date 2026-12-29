# -*- coding: utf-8 -*-
"""ESCENARIOS de las 6 tomas (fo_malvados_15): los sitios reales de New Vegas a DOS escalas (24-dic-2026).
  · zona   = el lugar entero con su relieve (LAND del .esm)       · persona (k .004) = el mismo sitio a la medida de los actores:
    un hombre mide .51 y el remolque 3,6; decorado y gente guardan la proporción del juego.
  python -I -X utf8 videos/fo_malvados_15/atlas/pueblos.py terreno [n …]     (numpy: sin turno)
  python nucleo/atlas3d/turno.py --yo fo_malvados_15 "python -I -X utf8 videos/fo_malvados_15/atlas/pueblos.py ciudad [n …]"
Las refs (paso `esm.py saca`) ya están en bethesda_crudo/fo/<refs>_wl.json. Interiores: interior.py.
"""
import json, os, subprocess, sys

RAIZ = "C:/FabricaAnimaciones"
os.chdir(RAIZ)
K, C, AQ = "nucleo/atlas3d/bethesda/", "videos/_kit_atlas3d/bethesda_crudo/fo/", "videos/fo_malvados_15/atlas/"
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
    # T1 Novac: pueblo entero (de pie sobre el mapa) y el patio del motel con Dinky a escala de personas
    "novac_noche": dict(refs="mal_novac", centro=[24000, -31700, None], radio=3300, k=P, ciudad=3150),
    # T2 patio de la Crimson Caravan (mundo mini), el sitio de Griffin y el Puesto del Mojave
    "crimson_patio": dict(refs="mal_crimson_mini", centro=[13900, 18300, None], radio=2700, k=P, ciudad=2600, uv="crimson_caravan_company"),
    "griffin_sitio": dict(refs="mal_griffin", centro=[-54250, 123450, None], radio=2400, k=P, ciudad=2300),
    "outpost_sitio": dict(refs="mal_outpost", centro=[-81000, -101000, None], radio=2700, k=P, ciudad=2600),
    # T3 la base entera, la torre de control (mundo mini) y la vía hasta el Strip
    "mccarran_base": dict(refs="mal_mccarran", centro=[-11500, 67500, 4340], radio=11500, k=.0008, ciudad=11000, incluye="architecture/,rocks", quita=",imposter,strip/,urban/sidewalk"),
    "torre_noche": dict(refs="mal_pista", centro=[-900, -27300, 10090], radio=5200, k=.003, ciudad=5000, uv="camp_mccarran"),
    "via_monorriel": dict(refs="mal_mccarran", centro=[-10200, 90256, 4340], radio=6200, k=.0016, ciudad=6000, incluye="urban/monorail,strip/", quita=",imposter"),
    # T4 el Strip de detalle (TheStripWorldNew) con sus neones
    "strip_noche": dict(refs="mal_strip", centro=[-600, 3000, 1024], radio=8000, k=.0009, ciudad=7700, uv="the_strip_north_gate", q0=GLOW, incluye="architecture/,trees/,landscape/rocks,clutter/nv,plants/nv"),
    "gomorra_puerta": dict(refs="mal_strip", centro=[-1300, 8300, 1024], radio=2700, k=P, ciudad=2600, uv="the_strip_north_gate", q0=GLOW, incluye="architecture/,trees/,clutter/,plants/nv"),
    # T5 el campamento del Legado
    "legado_zona": dict(refs="mal_legate", centro=[105000, 19500, None], radio=7500, k=.0007, ciudad=7300),
    "legado_campo": dict(refs="mal_legate", centro=[109300, 20100, None], radio=3000, k=P, ciudad=2900),
}
INTER = {
    "crimson_oficina": dict(refs="mal_crimson_of", z=[8000, 8600], centro=[3000, 2100, 8137], corte=8137 + 190),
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
