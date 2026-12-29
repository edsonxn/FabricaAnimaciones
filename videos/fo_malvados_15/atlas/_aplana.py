"""_aplana.py — sec_<n>.glb → sec_<n>_llano.glb: las MISMAS piezas del juego, cada una bajada a ras del mapa plano (sin relieve debajo).
Las piezas a < 330 unidades entre sí bajan juntas (la choza no se desarma); paredes de barranco fuera. Solo toca `translation` del JSON del GLB."""
import json, struct, re, numpy as np
from tomas import DIO, pt, suelo
MFD = "../../_kit_atlas3d/modelos_fo/"
QUITA = {"novac_noche": "cliff|canyon|hiddenchest|recessedlight|car03hulk", "crimson_patio": "cliff|canyon", "outpost_sitio": "cliff|canyon", "griffin_sitio": "cliff|canyon", "legado_campo": "cliff|canyon"}
RADIO = {"novac_noche": 2650, "crimson_patio": 2300, "outpost_sitio": 2500, "griffin_sitio": 1500, "legado_campo": 2400}
import sys, os
SUELTAS = {"legado_campo": (109950, 20600, 1150)}      # terreno muy quebrado: cada pieza baja por su cuenta y solo las de alrededor de la tienda
if sys.argv[1:]: QUITA = {k: v for k, v in QUITA.items() if k in sys.argv[1:]}
for n, qu in QUITA.items():
    S = DIO(n); d = open(MFD + f"sec_{n}.glb", "rb").read(); L = struct.unpack("<I", d[12:16])[0]; J = json.loads(d[20:20 + L]); N = J["nodes"]
    c0 = suelo(S, S["uv"]); k = S["escala"] * S["estiraY"]
    P = np.array([x.get("translation", [0, 0, 0]) for x in N], float)
    dif = np.array([(suelo(S, pt(S, S["centro"][0] + p[0], S["centro"][1] - p[2])) - c0) / k for p in P])
    lab = list(range(len(N)))
    for i in range(len(N)):
        for j in range(i):
            if n not in SUELTAS and np.hypot(*(P[i] - P[j])[[0, 2]]) < 330 and lab[i] != lab[j]:
                a, b = lab[i], lab[j]; lab = [b if q == a else q for q in lab]
    lab = np.array(lab); quedan = []
    for g in set(lab):
        m = lab == g; s = float(np.median(dif[m]))
        for i in np.where(m)[0]:
            planta = re.search("bush|nettle|flower|grass|rock|boulder|cactus|yucca|tree", N[i]["name"], re.I)
            y = P[i][1] - (dif[i] if planta else s)
            N[i]["translation"] = [float(P[i][0]), float(y), float(P[i][2])]
    s_ = float(np.median([N[i]['translation'][1] for i in range(len(N)) if 'tent' in N[i]['name']] or [0]))
    for i, x in enumerate(N):
        if not re.search(qu, x["name"], re.I) and (np.hypot(P[i][0], P[i][2]) < RADIO[n] if n not in SUELTAS else np.hypot(P[i][0] + S['centro'][0] - SUELTAS[n][0], S['centro'][1] - P[i][2] - SUELTAS[n][1]) < SUELTAS[n][2] and abs(N[i]['translation'][1] - s_) < 90):
            quedan.append(i)
    J["scenes"][0]["nodes"] = quedan
    b = json.dumps(J, separators=(",", ":")).encode(); b += b" " * (-len(b) % 4); resto = d[20 + L:]
    open(MFD + f"sec_{n}_llano.glb", "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(b) + len(resto)) + struct.pack("<I4s", len(b), b"JSON") + b + resto)
    ys = [N[i]["translation"][1] for i in quedan]
    print(n, len(quedan), "de", len(N), "piezas · grupos", len(set(lab)), "· y", round(min(ys)), round(max(ys)), sorted((round(N[i]["translation"][1]), N[i]["name"]) for i in quedan)[-4:], sorted((round(N[i]["translation"][1]), N[i]["name"]) for i in quedan)[:4])
