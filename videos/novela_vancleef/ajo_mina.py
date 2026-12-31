# -*- coding: utf-8 -*-
"""Ajolote, 27-dic: lo que faltaba de la entrada de las Minas (az_deadmines_a, casilla 29_52): el túnel al fondo del silo y el tiro. CPU → set/ajo_mina.glb, anexo de arroyo.glb (mismas coordenadas).
En el juego: puerta de la calle (36.5, 0, 3.5) → salón del granero → escalera → piso alto → pasillo to_silo (58, 6.6, -18) → silo con rampa en espiral → boca del túnel al fondo (72, -9, -43) → cueva."""
import csv, math, os, sys, numpy as np
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, A + "/previews/_ajo"]
import lugar as L, mina_plano as Q; import sets2; from sets1 import nuevo
OCULTOS = ("cave1_", "cave2_", "mineshaft"); XMAX = 126      # cave2_ va debajo: sin ella el pozo del fondo del silo deja ver cielo
def tri(grupos=("",)): return np.concatenate([P @ Q.M.T + Q.po for g, tx, b, P, N, U, i in L.obj(Q.f) if any(k in g for k in grupos)])
_T = None
def pisos(x, z):
    """alturas de todas las caras más o menos planas bajo (x, z)"""
    global _T
    if _T is None: _T = tri()
    a, b, c = _T[:, 0], _T[:, 1], _T[:, 2]; d = (b[:, 2] - c[:, 2]) * (a[:, 0] - c[:, 0]) + (c[:, 0] - b[:, 0]) * (a[:, 2] - c[:, 2]); ok = abs(d) > 1e-6; d = np.where(ok, d, 1); u = ((b[:, 2] - c[:, 2]) * (x - c[:, 0]) + (c[:, 0] - b[:, 0]) * (z - c[:, 2])) / d; v = ((c[:, 2] - a[:, 2]) * (x - c[:, 0]) + (a[:, 0] - c[:, 0]) * (z - c[:, 2])) / d; m = ok & (u >= 0) & (v >= 0) & (u + v <= 1); return sorted(set((u * a[:, 1] + v * b[:, 1] + (1 - u - v) * c[:, 1])[m].round(1)))
FAROL = [(61, 9, -28), (72, -5, -9), (38, 10, -17), (89, 4, -23)]      # colgantes, donde los pone el juego
def techo(x, z, y): return min([q for q in pisos(x, z) if q > y + 2] or [y + 4])
# colgados de la roca para que la boca y el túnel se lean (en el juego hay faroles de piso ahí mismo)
BOCA_M = [(80.5, -46.0), (87.5, -43.0)]      # más uno en cada marco
SUELO = [(91, -9, -33), (63, 0, -33), (60, 3., -12), (59, 10, -8), (44, 4, -3)]      # faroles de piso del juego: solo su luz
MARCOS = [((72.0, -42.2), (77, -46)), ((83.0, -46.3), (88, -42)), ((90.6, -38.6), (95, -37))]      # (centro, hacia dónde sigue el túnel): el primero es la boca
def choca(o, d):
    a = _T[:, 0]; e1 = _T[:, 1] - a; e2 = _T[:, 2] - a; h = np.cross(d, e2); D = (e1 * h).sum(1); ok = abs(D) > 1e-9; i = np.where(ok, 1 / np.where(ok, D, 1), 0); w = o - a; u = (w * h).sum(1) * i; q = np.cross(w, e1); v = (q @ d) * i; t = (e2 * q).sum(1) * i; m = ok & (u >= 0) & (v >= 0) & (u + v <= 1) & (t > .05); return float(t[m].min()) if m.any() else 9.
def marcos(S):
    """marcos de mina completos: dos postes con los pies en el suelo, cabezal metido en la roca, riostras y cuñas. Sustituyen los palos sueltos del túnel, que entraban a la roca pero se veían en el aire (crítico, 27-dic)"""
    import PIL.Image as I; im = I.open(os.path.dirname(Q.f) + "/127311.png").convert("RGB").crop((124, 31, 186, 207)).rotate(90, expand=True); e = I.new("RGB", (im.width * 2, im.height)); e.paste(im, (0, 0)); e.paste(im.transpose(I.FLIP_LEFT_RIGHT), (im.width, 0)); m = S.textura(e.resize((1408, 248), I.LANCZOS), "madera_mina", .95); r = np.random.default_rng(4); col = []
    # la textura es solo el tablón: la imagen entera trae topes, herrajes y piedra
    for n, (c, h) in enumerate(MARCOS):
        d = np.array([h[0] - c[0], 0, h[1] - c[1]], float); d /= np.linalg.norm(d); l = np.array([-d[2], 0, d[0]]); y0 = max(q for q in pisos(*c) if -12 < q < -7); al = 4.6 if n == 0 else 4.2; W = []
        for sg in (1, -1): W.append(min(choca(np.array([c[0], y0 + k, c[1]]), l * sg) for k in (1.2, 2.4, 3.6)) - .25)
        for sg, w in zip((1, -1), W):
            w = min(w, 3.7); p = np.array([c[0], 0, c[1]]) + l * sg * w; ps = [q for q in pisos(p[0], p[2]) if y0 - 1.5 < q < y0 + 1.6]; py = min(ps) if ps else y0
            pie, top = p + [0, py - 1.8, 0] + l * sg * .12, p + [0, y0 + al, 0]; sets2.viga(S, pie, top, .46, .46, m, 1.6, "marco", d)
            sets2.viga(S, p + [0, y0 + al - 1.25, 0], p - l * sg * 1.15 + [0, y0 + al - .05, 0], .28, .28, m, 1.6, "marco", d)
        a, b = [np.array([c[0], y0 + al + .22, c[1]]) + l * sg * (min(w, 3.7) + .9) for sg, w in zip((1, -1), W)]; sets2.viga(S, a, b, .52, .46, m, 1.6, "marco")
        for k in np.linspace(-.8, .8, 5): q = (a + b) / 2 + l * k * np.linalg.norm(a - b) / 2; sets2.viga(S, q + [0, .34, 0] - d * .5, q + [0, .42 + r.uniform(0, .1), 0] + d * 1.5, .62, .12, m, 1.6, "marco")      # tablas del techo
        q = np.array([c[0], y0 + al, c[1]]) + l * .9; col.append((float(q[0]), float(y0 + al - 1.75), float(q[2]), float(y0 + al))); print("marco", n, "medio ancho", np.round(W, 1), "piso", y0)
    return col
def tapa_silo(S):
    """la pared de fuera del silo asoma por el techo del túnel como un hueco de bordes rectos: se forra con roca del propio túnel"""
    import PIL.Image as I; p1, n1, p2, n2 = np.array([67.5, -44.5]), np.array([.35, -.94]), np.array([76.6, -37.2]), np.array([.89, -.45]); k = np.linalg.solve(np.stack([-n1, n2], 1), p2 - p1); c = p1 - n1 * k[0]; R = float(k[0]); c = p1 - n1 * R if R > 0 else p1 + n1 * R; R = abs(R); print("silo por fuera: centro", c.round(1), "radio", round(R, 1))
    a = np.linspace(np.arctan2(-47.5 - c[1], 62 - c[0]), np.arctan2(-32 - c[1], 79 - c[0]), 48); k = np.linspace(-1, 1, 22); Aa, K = np.meshgrid(a, k, indexing="ij"); rr = np.random.default_rng(9); f = sum(np.sin(Aa * R * w + p) * np.cos(K * 5 * v + q) / (i + 1.4) for i, (w, v, p, q) in enumerate(zip((.5, .9, 1.7, 2.9), (.6, 1.1, 1.5, 2.6), *rr.uniform(0, 6, (2, 4))))); d = R - .6 + 4.6 * K; e = abs(np.linspace(-1, 1, 48))[:, None]
    Y = -3.75 + 3.6 * np.abs(K) ** 2.4 + 3.2 * e ** 5 + .28 * f      # panza de roca bajo el borde del silo: las orillas suben y se pierden dentro del techo
    P = np.stack([c[0] + np.cos(Aa) * d, Y, c[1] + np.sin(Aa) * d], -1); N = np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9; o = np.array([0, -1., 0]); N *= np.sign((N * o).sum(-1).mean()); n, m_ = Aa.shape; q = np.arange(n * m_).reshape(n, m_); A_, B_, C_, D_ = q[:-1, :-1].ravel(), q[1:, :-1].ravel(), q[:-1, 1:].ravel(), q[1:, 1:].ravel(); T = np.concatenate([np.stack([A_, B_, C_], 1), np.stack([B_, D_, C_], 1)]).astype(np.uint32); V = P.reshape(-1, 3); t = V[T]
    if (np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]) * N.reshape(-1, 3)[T[:, 0]]).sum() < 0: T = T[:, ::-1]
    S.malla(V.astype(np.float32), N.reshape(-1, 3).astype(np.float32), np.stack([Aa * R / 8, d / 8], -1).reshape(-1, 2).astype(np.float32), T, S.textura(I.open(os.path.dirname(Q.f) + "/127286.png").convert("RGB"), "roca_silo", .97), "roca_silo")
def hace():
    S, v = nuevo(); B = L.Bolsa((0, 0, 0), 1e4)
    for g, tx, b, P, N, U, i in L.obj(Q.f):
        if not any(k in g for k in OCULTOS) or b >= 3 or not os.path.exists(tx): continue
        p = P @ Q.M.T + Q.po; k = p[..., 0].max(1) < XMAX
        if "cave1_" in g and any(q in tx for q in ("127310", "127311")): m = p.mean(1); k &= ~((m[:, 0] > 73) & (m[:, 0] < 102) & (m[:, 1] > -10.6))      # palos sueltos del túnel → marcos()
        if k.any(): B.d[(tx, b)].append((p[k], N[k] @ Q.M.T, U[k]))
    # utilería del juego que arroyo.glb corta por quedar a más de 85 yd del centro: barriles, picos, carretillas, telarañas y faroles del túnel
    h = Q.f[:-4] + "_ModelPlacementInformation.csv"; u = 0
    for y in csv.DictReader(open(h, encoding="utf8"), delimiter=";"):
        D = L.C @ np.array([float(y["Position" + q]) for q in "XYZ"]); d = Q.M @ D + Q.po; f = L.ruta(os.path.dirname(Q.f), y)
        if (abs(d[0] - 78.5) < .3 or abs(d[0] - 96.4) < .3) and "lantern" in f.lower(): continue      # farol tirado sobre el palo que ya no está
        if d[0] > XMAX or math.hypot(d[0], d[2]) < 86 or not os.path.exists(f): continue
        if "web" in f.lower():      # telaraña: su textura es recortada y el lector la da por opaca (salía un triángulo blanco)
            for g, tx, b, P, N, U, i in L.obj(f): q = Q.M @ (L.C @ L.quat(*[float(y["Rotation" + k]) for k in "WXYZ"]) @ L.C.T * float(y["ScaleFactor"] or 1)); B.d[(tx, 1)].append((P @ q.T + d, N @ Q.M.T, U))
            u += 1; continue
        R = L.C @ L.quat(*[float(y["Rotation" + q]) for q in "WXYZ"]) @ L.C.T * float(y["ScaleFactor"] or 1); B.mete(f, Q.M @ R, d); u += 1
    n = B.cierra(S); fa = sets2.farol()
    cu = []; mt = S.textura(__import__("PIL.Image", fromlist=["x"]).new("RGB", (8, 8), (58, 46, 34)), "cadena", .8)
    pisos(72, -42); mc_ = marcos(S); tapa_silo(S)
    for x, y, z, te in mc_ + [(x, None, z, None) for x, z in BOCA_M[:1]]:      # cuelgan de una cadena, del cabezal del marco o de la roca
        if y is None: su = max(q for q in pisos(x, z) if q < -8); te = float(techo(x, z, su)) + .3; y = min(su + 3.0, te - 1.8)
        cu.append((x, float(y), z)); w = .035
        for a, b in (((w, 0), (0, w)), ((0, w), (w, 0))):
            P = np.array([(x + k * a[0], h, z + k * a[1]) for h in (y + 1.2, te) for k in (-1, 1)], np.float32); N = np.tile(np.array([b[0], 0, b[1]], np.float32) / w, (4, 1)); S.malla(P, N, np.array([[0, 0], [1, 0], [0, 1], [1, 1]], np.float32), np.array([[0, 1, 2], [1, 3, 2], [0, 2, 1], [1, 2, 3]], np.uint32), mt, "cadena")
    print('colgados', cu)
    for x, y, z in cu: v.pon(fa, x, y, z, 0, .62)      # FAROL ya está dibujado en arroyo.glb: aquí solo lleva luz
    print(u, "piezas del juego")
    T3 = np.array([(-.02, 0, 0), (.02, 0, 0), (0, .03, 0)], np.float32)      # el motor ignora los nodos vacíos: cada luz lleva una pizca de malla dentro de su farol
    for k, q in enumerate([(x, y + .35, z) for x, y, z in cu] + FAROL + [(x, y + .8, z) for x, y, z in SUELO]): S.malla(T3 + np.array(q, np.float32), np.tile(np.float32([0, 0, 1]), (3, 1)), np.zeros((3, 2), np.float32), np.uint32([[0, 1, 2]]), mt, f"farolmina_{'t' if q[0] > 60.5 else 's'}{k}")      # t = túnel y silo; s = salón y pasillo
    v.cierra()
    for m in S.J["materials"]:      # v.pon pierde el brillo de sets2.farol(): el vidrio (relleno opaco; la jaula es MASK) se vuelve a prender
        if m["name"].startswith("relleno") and m.get("alphaMode") != "MASK": m.update(emissiveFactor=[.9, .6, .25], emissiveTexture=m["pbrMetallicRoughness"]["baseColorTexture"])
    S.guarda(A + "/set/ajo_mina.glb"); print(n, "triángulos")
if __name__ == "__main__":
    hace()
    for x, z in ((45, -10), (45, -20), (50, -25), (56, -20), (58, -14), (58, -18), (58, -23), (60, -27), (63, -29), (66, -26), (69, -30), (67, -36), (62, -37), (57, -33), (70, -41), (73, -44), (78, -47), (84, -46), (91, -38), (88, -30)): print((x, z), pisos(x, z))
