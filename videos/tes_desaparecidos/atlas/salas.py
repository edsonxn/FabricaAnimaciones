# -*- coding: utf-8 -*-
"""SALAS REALES del juego de cada toma → modelos_tes/s_d_<nombre>.glb (origen = centro de la acción, z = 0 en el piso; 1 unidad de motor = 1/K del juego).
  python -X utf8 atlas/salas.py [nombre …] [--hoja salida.jpg]"""
import json, os, sys
import numpy as np
RAIZ = "C:/FabricaAnimaciones"; sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda"); os.chdir(RAIZ)
import celda as C
import esm
T = "textures/landscape/"
G = {-90: 0, 0: 90, 90: 180, 180: -90}
# nombre: (celda, centro (x, y, z del piso), radios, cam, extras)
CAV = ("textures/dungeons/caves/cavebaseground01.dds", -14, 300); CAV2 = ("textures/dungeons/caves/cavebaseground02.dds", -14, 300)
S = dict(
    timon=("BrokenHelmHollow01", (-820, 1960, 90), (1150, 620), -90, dict(tope=640, zlo=-160, zhi=620, piso=CAV)),
    cuarto=("BrokenHelmHollow01", (-1440, 1930, 90), (520, 460), -90, dict(tope=330, zlo=-160, zhi=300, piso=CAV)),
    tumulo=("ShroudHearthBarrow01", (980, 5700, -1696), (640, 560), -90, dict(tope=300, piso=("textures/dungeons/imperial/impfloorstone01.dds", -6, 300))),
    ari=("MossMotherCavernWorld", (-54577, -52063, 2280), (760, 620), -90, dict(tope=420, piso=(T + "pineforest01.dds", -14, 260))),
    niels=("MossMotherCavernWorld", (-54789, -55096, 2105), (760, 620), -90, dict(tope=420, piso=(T + "pineforest01.dds", -14, 260))),
    entrada=("Tamriel", (-56662, -49624, None), (900, 760), 90, dict(suelo=T + "fieldgrass01.dds")),
    viento=("ChillwindDepths01", (-1540, 930, 6018), (620, 540), -90, dict(tope=330, piso=CAV)),
    hroldan=("OldHroldanInn", (1040, -330, 0), (620, 560), -90, dict(tope=230, piso=("textures/dungeons/imperial/impfloorstone01.dds", -4, 200))),
    botica=("SolitudeAngelinesAromatics", (0, -150, 0), (460, 420), -90, dict(tope=230)),
    duramen=("Tamriel", (133420, -95350, None), (1250, 1050), -90, dict(suelo=T + "fallforestgrass01.dds", quita=("fxs", "fxr", "fxm", "mineore"))),
    patio=("SolitudeWorld", (-60250, 109250, -7950), (900, 760), -90, dict(tope=420, piso=("textures/architecture/solitude/sfloorhouse01.dds", -8, 300))),
    soledad=("SolitudeWorld", (-61700, 107700, -8060), (3300, 2700), -90, dict(tope=2600, zlo=-700, zhi=1500, tex=512, quita=("plants", "flora", "grass"), piso=("textures/architecture/solitude/sfloorhouse01.dds", -260, 400))),
    foso=("DarkwaterWorld", (104600, -51300, -2050), (620, 560), -90, dict(tope=430, zhi=560, piso=("textures/dungeons/caves/cavebaseground01.dds", -10, 300))),
)
MUNDOS = ("Tamriel", "DarkwaterWorld", "MossMotherCavernWorld", "SolitudeWorld", "SouthfringeWorld")
CO = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "coords.json"), encoding="utf-8"))


def hace(n):
    cel, c, R, cam, k = S[n]; k = dict(k); f = C.ovalo(*R, sem=len(n) * 1.3 + R[0] * .01); r = max(R) * 1.25; zlo, zhi = k.pop("zlo", -160), k.pop("zhi", 430); su = k.pop("suelo", None); saca = k.pop("saca", None); ba = k.pop("baja", {}); ll = k.pop("llano", None)
    k.setdefault("fondo", -30 if cel != "Tamriel" else -700); k["quita"] = tuple(k.get("quita", ())) + ("blackplane", "water/")
    if cel in MUNDOS and cel != "Tamriel":
        B = C._bases(); q, _ = C._L.saca(cel, (c[0] - r, c[1] - r, c[0] + r, c[1] + r)); L = [(B[b[0]][0], B[b[0]][1], B[b[0]][2], *b[1:]) for b in q if b[0] in B]
    elif cel == "Tamriel":
        c = c or (*CO[n][2:4], None); B = C._bases(); q, land = C._L.saca("Tamriel", (c[0] - r, c[1] - r, c[0] + r, c[1] + r)); L = [(B[b[0]][0], B[b[0]][1], B[b[0]][2], *b[1:]) for b in q if b[0] in B]
        H = H0 = lambda x, y: C.altura(land, x, y); z0 = c[2] if c[2] is not None else float(H(np.array([c[0]]), np.array([c[1]]))[0]); c = (c[0], c[1], z0)
        if ll:      # la ladera que baja se aplana (si no, el frente de la sala queda bajo el papel) y lo plantado sube con ella
            H = lambda x, y: z0 + ll[1] * np.logaddexp((H0(x, y) - z0) / ll[1], ll[0] / ll[1]); L = [(*q[:5], q[5] + float(H(np.array([q[3]]), np.array([q[4]]))[0] - H0(np.array([q[3]]), np.array([q[4]]))[0]), *q[6:]) for q in L]
        k["piso"] = (su, lambda x, y: H(x + c[0], y + c[1]) - z0, 420); k.setdefault("tope", 2500); zlo, zhi = -900, 1500
    else: L = C.refs(cel)
    X = [q for q in L if abs(q[3] - c[0]) < r and abs(q[4] - c[1]) < r and zlo < q[5] - c[2] < zhi and not (saca and saca(q))]
    X = [(*q[:5], q[5] - next((v for w, v in ba.items() if w in q[1]), 0), *q[6:]) for q in X]
    fl = C.arma("s_d_" + n, X, c, cam=cam, forma=f, **k)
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
