# -*- coding: utf-8 -*-
"""SALAS REALES del juego de cada toma → modelos_tes/s_<nombre>.glb (origen = centro de la acción, z = 0 en el piso; 1 unidad de motor = 1/K del juego).
  python -X utf8 atlas/salas.py [nombre …] [--hoja salida.jpg]"""
import json, os, sys
import numpy as np
RAIZ = "C:/FabricaAnimaciones"; sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda"); os.chdir(RAIZ)
import celda as C
import esm
T = "textures/landscape/"
G = {-90: 0, 0: 90, 90: 180, 180: -90}
# nombre: (celda, centro (x, y, z del piso), radios, cam, extras)
S = dict(
    cataratas=("BleakFallsBarrow02", (-7400, -330, 540), (980, 880), -90, dict(zlo=-900, zhi=760, tope=520, quita=("dummypotion", "linenwrap", "ruinschest", "chest", "norsarcophagustopanim", "candlelamp"), baja={"sarcophagus": 9}, piso=("textures/dungeons/caves/cavebaseground01.dds", -22, 260))),
    fellglow=("FellglowKeep02", (-2780, -2600, -1551), (680, 600), -90, dict(tope=235, quita=("soulgem", "candlelamp", "commonbench"), piso=("textures/dungeons/imperial/impfloorstone01.dds", -3, 300))),
    frostflow=("FrostflowAbyss", (-2500, 5900, -1690), (1150, 900), -90, dict(tope=420, saca=lambda q: "pillar" in q[1] and abs(q[3] + 2500) < 700, quita=("water/", "blackplane", "caveisfloor", "glowingmushrooms"), piso=("textures/dungeons/caves/cavebaseground01.dds", 2, 300))),
    mzulft=("Mzulft01", (-1184, 4960, -224), (820, 680), -90, dict(tope=300, quita=("dwechandelier",), saca=lambda q: ("dwepipe" in q[1] or "spherecenturionport" in q[1]) and abs(q[3] + 1100) < 200 and q[4] < 4720 or any(w in q[1] and abs((q[3] + 1184) * .0148 - x) < .3 and abs((4960 - q[4]) * .0148 - z) < .3 for w, x, z in (("columnfixed", -4.5, -.2), ("smcorin01", -6.4, 1.7), ("smwall02", 1.2, 1.7), ("wallhalf01", 5., 5.), ("rubbleflat", -4.1, -.1), ("dwemerbowl02", -5.3, -1.8))), piso=("textures/dungeons/dwemerruins/dwestonefloor02.dds", -12, 260))),
    alftand=("Alftand02", (6250, -4350, -8684), (900, 760), -90, dict(tope=330, piso=("textures/dungeons/caves/cavebaseground02.dds", -14, 300))),
    mzinchaleft=("Mzinchaleft03", (-3150, 5573, -1120), (900, 760), -90, dict(tope=360, recorta=lambda P: ~((P[:, 1] < -190) & (P[:, 2] > 12) & (P[:, 0] < 330)), piso=("textures/dungeons/dwemerruins/dwestonefloor02.dds", -12, 260))),
    arboleda=("ShroudedGrove01", (1180, 1400, -576), (860, 720), -90, dict(tope=420, zlo=-160, zhi=300, piso=("textures/dungeons/caves/cavebaseground02.dds", -14, 300))),
    skyborn=("Tamriel", (-4600, 48249, None), (820, 900), 180, dict(tope=520, suelo=T + "snow01.dds")),
    # gato: tras regenerar, el piso lleva a mano baseColorFactor 1.75 1.68 1.58 (nieve blanca, no pizarra)
    gato=("Tamriel", (-78300, 111000, None), (1500, 1150), -90, dict(llano=(-20, 14), suelo=T + "snow01.dds", saca=lambda q: ("tree" in q[1] and abs(q[3] + 78300) < 900 and -1000 < q[4] - 111000 < 420) or ("rockm03" in q[1] and abs(q[3] + 78033) < 60))),
)
CO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "coords.json"), encoding="utf-8"))


def hace(n):
    cel, c, R, cam, k = S[n]; k = dict(k); f = C.ovalo(*R, sem=len(n) * 1.3 + R[0] * .01); r = max(R) * 1.25; zlo, zhi = k.pop("zlo", -160), k.pop("zhi", 430); su = k.pop("suelo", None); saca = k.pop("saca", None); ba = k.pop("baja", {}); ll = k.pop("llano", None)
    k.setdefault("fondo", -30 if cel != "Tamriel" else -700); k["quita"] = tuple(k.get("quita", ())) + ("blackplane", "water/")
    if cel == "Tamriel":
        c = c or (*CO[n][2:4], None); B = C._bases(); q, land = C._L.saca("Tamriel", (c[0] - r, c[1] - r, c[0] + r, c[1] + r)); L = [(B[b[0]][0], B[b[0]][1], B[b[0]][2], *b[1:]) for b in q if b[0] in B]
        H = H0 = lambda x, y: C.altura(land, x, y); z0 = c[2] if c[2] is not None else float(H(np.array([c[0]]), np.array([c[1]]))[0]); c = (c[0], c[1], z0)
        if ll:      # la ladera que baja se aplana (si no, el frente de la sala queda bajo el papel) y lo plantado sube con ella
            H = lambda x, y: z0 + ll[1] * np.logaddexp((H0(x, y) - z0) / ll[1], ll[0] / ll[1]); L = [(*q[:5], q[5] + float(H(np.array([q[3]]), np.array([q[4]]))[0] - H0(np.array([q[3]]), np.array([q[4]]))[0]), *q[6:]) for q in L]
        k["piso"] = (su, lambda x, y: H(x + c[0], y + c[1]) - z0, 420); k.setdefault("tope", 2500); zlo, zhi = -900, 1500
    else: L = C.refs(cel)
    X = [q for q in L if abs(q[3] - c[0]) < r and abs(q[4] - c[1]) < r and zlo < q[5] - c[2] < zhi and not (saca and saca(q))]
    X = [(*q[:5], q[5] - next((v for w, v in ba.items() if w in q[1]), 0), *q[6:]) for q in X]
    fl = C.arma("s_" + n, X, c, cam=cam, forma=f, **k)
    M = [(q[3] - c[0], q[4] - c[1], q[5] - c[2], q[2][:16]) for q in X if q[0] == "ACHR"] + [(0, 0, 0, "+"), (300, 0, 0, "300E"), (0, 300, 0, "300N")]
    return C.vista(fl, giro=G[cam], incl=42, px=950, marca=M)


if __name__ == "__main__":
    a = sys.argv[1:]; o = a[a.index("--hoja") + 1] if "--hoja" in a else None; ns = [x for x in a if x in S] or list(S); I = []
    for n in ns: I.append(hace(n))
    if o:
        from PIL import Image
        H = Image.new("RGB", (960 * min(2, len(I)), 760 * ((len(I) + 1) // 2)), "#3c4650")
        for i, im in enumerate(I): im.thumbnail((950, 750)); H.paste(im, ((i % 2) * 960, (i // 2) * 760), im)
        H.save(o)
