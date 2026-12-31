# -*- coding: utf-8 -*-
"""REVELADO DE CINE (Edson, 29-dic: «ponle los efectos cinematograficos de las pruebas comicas […] los post procesados como deph of field»)
python revelado.py <escena> [origen.json] [destino.json] → toma/rev/<escena>.json con la capa `pro` cambiada: enfoque a la cara de quien habla, desenfoque por plano, resplandor, contraste, viñeta, tintes.
Lee previews/foco/<escena>.json (mide_foco.py). No toca comun1.pro ni las tomas: quien no pasa por aquí se ve igual que siempre. MANO = lo que se decide a ojo, por escena y plano."""
import json, math, os, sys
A = os.path.dirname(os.path.abspath(__file__)); APS = [(.5, 14), (1.1, 13), (1.7, 10.5), (2.6, 8.5), (4.2, 6.5), (7, 5)]      # alto del cuadro a la distancia de foco (yd) → radio del desenfoque (px a 1080p)
MANO = dict(
    camino={13: dict(ap=6, foco=[[0, "nina"], [.2, "nuevo"]]), 16: dict(foco=[[0, "nina"]])},      # 13: Nuevo empieza a contar detrás de ella y el foco se va con él; 16: ella camina hacia la cámara
    despedida={0: dict(foco=[[0, "nina"]])},      # 30-dic, medido por Gavilán y el Ajolote: quien se mueve se lleva el foco
    escolta={14: dict(foco=[[0, 6.5]]), 18: dict(foco=[[0, "marda"]])},
    canon={3: dict(foco=[[0, "marda"]]), 7: dict(foco=[[0, "marda"], [.55, "olmo"], [1.35, "ines"]])},
    carta={11: dict(clave=.6)},      # el hombro claro se quemaba y le ganaba a la cara
    cocina={i: dict(clave=.6) for i in (2, 8, 15, 17, 19, 22)},      # Salma hincada junto al fogón: los brazos se quemaban y le ganaban a su cara
)      # escena: { plano: dict(ap=…, foco=[[t relativo al plano, "actor" | yardas]] ) }
CALIDA = dict(cocina=dict(contra=.85, contraste=1.08, exp=.83, farol=.7), cena=dict(contra=.85, contraste=1.08, exp=.93), sopa=dict(contra=1, contraste=1.09, exp=1))      # la lumbre quema la piel clara de Salma y Hope: sin filo extra, menos resplandor y las luces sin más amarillo (Ajolote, 29-dic)
def ap_de(h):
    if h <= APS[0][0]: return APS[0][1]
    for (a, x), (b, y) in zip(APS, APS[1:]):
        if h <= b: return x + (y - x) * (h - a) / (b - a)
    return APS[-1][1]
def voz(c, t):
    B = c.get("boca"); i = int((t - B.get("de", 0)) * B["fps"]) if B else -1; return max(B["v"][max(0, i - 4):i + 5], default=0) > .12 if B and i >= 0 else False
def revela(n, src=None, dst=None, dice=True):
    d = json.load(open(src or f"{A}/toma/{n}.json", encoding="utf8")); F = json.load(open(f"{A}/previews/foco/{n}.json", encoding="utf8")); act = {c["id"]: c for c in d["capas"] if c["tipo"] == "actor"}; pl = next(c for c in d["capas"] if c["tipo"] == "planos"); L = pl["lista"]; P = next(c for c in d["capas"] if c["tipo"] == "pro")
    assert abs(F[0][0] - d["de"]) < .1 and max(x[1]["p"] for x in F) == len(L) - 1, f"{n}: previews/foco es de otra toma, corre mide_foco.py"
    KA, KF, R = [], [], []
    for i, p in enumerate(L):
        S = [x for x in F if x[1]["p"] == i]
        if not S: continue
        ini, fin = max(p["de"], d["de"]), min(L[i + 1]["de"] if i + 1 < len(L) else d["a"], d["a"]); m = MANO.get(n, {}).get(i, {}); inserto = "hueso" in p or "papel" in p
        # caras a la vista: dentro del cuadro y viendo hacia la cámara
        def caras(q): return {a[0]: a[1] - .09 for a in q["act"] if a[1] and a[1] > .3 and abs(a[2]) < .96 and abs(a[3]) < .98 and (a[4] is None or a[4] > .05)}
        habla = {}
        for t, q in S:
            for a, z in caras(q).items():
                if a in act and voz(act[a], t): habla.setdefault(a, []).append(t)
        fijo = p.get("a") if p.get("h", .88) > .7 and not p.get("medio") and not inserto else None; Q = []
        for t, q in S:
            C = caras(q); f = q["f"]; W = [a for a in habla if a in C and not (fijo in C and fijo != a and C[a] > 2.2 * C[fijo])]      # quien habla lejísimos detrás del que se ve: se queda la reacción
            for k, v in reversed(m.get("foco", [])):
                if t - ini >= k: W = []; z = v if not isinstance(v, str) else C.get(v, f); break
            else:
                if inserto: z = f
                elif len(W) > 1: zz = sorted(C[a] for a in W); z = 2 / (1 / zz[0] + 1 / zz[-1])          # dos hablan: el foco en medio de los dos
                elif W: z = C[W[0]]
                elif fijo in C: z = C[fijo]
                else: z = f
            H = 2 * z * math.tan(math.radians(q["fov"] / 2)); ap = ap_de(H)
            for a in W: e = abs(1 - z / C[a]); ap = min(ap, 1.5 / e) if e > 1e-3 else ap                    # la cara de quien habla nunca pasa de 1.5 px
            for a in q["act"]:
                if a[1] and .3 < a[1] < z and abs(a[2]) < 1.3: ap = min(ap, 15 / (z / a[1] - 1 + 1e-6))     # hombros en primer término: borrosos, no fantasmas
            Q.append([t, z / f, ap])
        ap = m.get("ap", round(max(3., min(q[2] for q in Q)), 1)); K = [[t, round(r, 3)] for t, r, _ in Q]
        if max(r for _, r in K) - min(r for _, r in K) < .015: K = [[K[0][0], round(sum(r for _, r in K) / len(K), 3)]] * 2
        else: K = K[::2] + ([K[-1]] if len(K) % 2 == 0 else [])
        K = [[ini, K[0][1]], *K[1:-1], [round(fin - .004, 4), K[-1][1]]]; KF += K; KA += [[ini, ap], [round(fin - .004, 4), ap]]; R.append((i, round(ini - d["de"], 2), p.get("a") or "libre", "/".join(habla) or "-", ap, K[0][1], K[-1][1]))
    osc = min(1, max(0, (P["color"]["exposicion"] - 1.4) / .9))      # 0 de día, 1 de noche: ahí menos viñeta y contraste, para no tapar caras
    ca = CALIDA.get(n); P["lente"].update(apertura=KA, foco=KF, suave=1); P["muestras"] = 24; P["bloom"] = dict(k=.42, umbral=.85, abre=.95) if ca else dict(k=.6 - .08 * osc, umbral=.74 + .05 * osc, abre=.95); P["color"].update(contraste=round(1.14 - .03 * osc, 3), vineta=round(.5 - .06 * osc, 3), sombras="#b4c2ff", luces="#ffeccb"); P["ao"] = .8
    if ca: P["color"].update(contraste=ca["contraste"], exposicion=round(P["color"]["exposicion"] * ca["exp"], 3), luces="#fff0dc")
    for q in [pl, *L]:
        if (q.get("luz") or {}).get("contra"): q["luz"]["contra"]["int"] = round(q["luz"]["contra"]["int"] * (ca["contra"] if ca else 1.25), 3)          # filo de luz que despega del fondo
    for i, m in MANO.get(n, {}).items():
        if "clave" in m: L[i]["luz"] = json.loads(json.dumps(L[i].get("luz") or pl["luz"])); L[i]["luz"]["clave"]["int"] = round(L[i]["luz"]["clave"]["int"] * m["clave"], 3)
    if ca and ca.get("farol"):
        for c in d["capas"]:
            if c["tipo"] == "luces_mundo" and c.get("int"): c["int"] = round(c["int"] * ca["farol"], 3)          # bajar solo la clave no bastó: lo que quemaba eran los faroles y la exposición
    dst = dst or f"{A}/toma/rev/{n}.json"; os.makedirs(os.path.dirname(dst), exist_ok=True); json.dump(d, open(dst, "w", encoding="utf8"), ensure_ascii=False)
    if dice: print("==", n, os.path.relpath(dst, A)); [print("  plano %2d  +%5.2f  ve a %-8s habla %-14s ap %4.1f  foco %.2f→%.2f" % r) for r in R]
    return R
if __name__ == "__main__": revela(*sys.argv[1:4])
