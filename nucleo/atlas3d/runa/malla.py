# -*- coding: utf-8 -*-
"""KIT RUNA · piezas de escenario con detalle, en numpy (Ajolote, 29-dic-2026). Sin Blender ni GPU.
Coordenadas = las del motor: x este, y arriba, z sur; 1 = 1 m. Cada pieza sale con uv de textura (en metros / lado de la loseta), uv de LUZ sin encimarse (una carta por cara), normal y tinte.
  O = Obra(); O.caja('roble', w, h, d, x, y, z, ry) · O.torno(mat, perfil, x, y, z) · O.tubo(mat, puntos, radios) · O.muro(...) · O.parche(mat, rejilla) · tela(...) = simulación de paño
  O.guarda(carpeta, lado_px) → geo.bin + geo.json (lo leen `hornear.py` y `escenario_runa.js`)"""
import json, math, os
import numpy as np
from numba import njit
from texturas_runa import LADO, SAL as TEX
LADO = dict(LADO, cera=1.0, carbon=.5, alfombra=1.0, pintura=1.0, mesa=1.0, vidrio=1.0, follaje=1.0)
A_ = np.asarray


def ruido3(p, f=1.0, s=0):
    """ruido de valor suave en 3D, -1..1"""
    q = A_(p, np.float64) * f + s * 17.31; i = np.floor(q).astype(np.int64); w = q - i; w = w * w * w * (w * (w * 6 - 15) + 10); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                h = ((i[..., 0] + a) * 73856093) ^ ((i[..., 1] + b) * 19349663) ^ ((i[..., 2] + c) * 83492791) ^ (s * 2654435761 & 0x7fffffff); h = (h ^ (h >> 13)) * 1274126177 & 0x7fffffff
                r = r + (h % 100003 / 100003 * 2 - 1) * (w[..., 0] if a else 1 - w[..., 0]) * (w[..., 1] if b else 1 - w[..., 1]) * (w[..., 2] if c else 1 - w[..., 2])
    return r


def fbm(p, f=1.0, s=0, n=3):
    return sum(ruido3(p, f * 2.03 ** k, s + k) * .5 ** k for k in range(n)) / 1.6


def giro(ry=0, rx=0, rz=0):
    c, s = math.cos(ry), math.sin(ry); Y = A_([[c, 0, s], [0, 1, 0], [-s, 0, c]]); c, s = math.cos(rx), math.sin(rx); X = A_([[1, 0, 0], [0, c, -s], [0, s, c]]); c, s = math.cos(rz), math.sin(rz); return Y @ X @ A_([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def suaviza(perfil, n=5):
    """Catmull-Rom de un perfil [[r, y], …]; un punto repetido deja la arista viva"""
    p = A_(perfil, float); q = np.vstack([p[0], p, p[-1]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o = []
    for i in range(1, len(q) - 2):
        a, b, c, d = q[i - 1], q[i], q[i + 1], q[i + 2]
        if np.allclose(b, c): continue
        if np.allclose(a, b): a = b - (c - b)
        if np.allclose(c, d): d = c + (c - b)
        o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    r = np.vstack(o + [p[-1:]]); r[:, 0] = np.maximum(r[:, 0], 0); return r


class Obra:
    def __init__(s, semilla=1):
        s.r = np.random.default_rng(semilla); s.P = []; s.velas = []; s.M = np.eye(3); s.T = np.zeros(3); s.dens = 1.0; s.tinte = None

    def en(s, x=0, y=0, z=0, ry=0):
        """mueve el origen de lo que venga después (muebles hechos en su propio sitio)"""
        s.M, s.T = giro(ry), A_([x, y, z], float); return s

    def parche(s, mat, V, uv, luz=None, N=None, fuera=None, tinte=None, dens=1.0, hueco=None, doble=False):
        """rejilla [ny, nx, 3]; uv [ny, nx, 2] en METROS; luz = tamaño (w, h) en m de su carta o coordenadas [ny, nx, 2]; fuera = dirección o punto interior que decide el lado; hueco = máscara de celdas a quitar"""
        V = A_(V, np.float64); ny, nx = V.shape[:2]
        if N is None:
            N = np.cross(np.gradient(V, axis=1), np.gradient(V, axis=0)); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-12
            if fuera is not None and np.sum(N * (V - A_(fuera[1]) if isinstance(fuera[0], str) else A_(fuera, float))) < 0: N = -N
        i = np.arange(ny * nx).reshape(ny, nx); a, b, c, d = i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]; ok = np.ones(a.shape, bool) if hueco is None else ~hueco
        F = np.concatenate([np.stack([a[ok], b[ok], c[ok]], 1), np.stack([a[ok], c[ok], d[ok]], 1)]); v = V.reshape(-1, 3); n = N.reshape(-1, 3); fn = np.cross(v[F[:, 1]] - v[F[:, 0]], v[F[:, 2]] - v[F[:, 0]])
        if np.sum(fn * n[F[:, 0]]) < 0: F = F[:, ::-1]
        if luz is None or np.ndim(luz) == 1:
            w = np.linalg.norm(np.diff(V, axis=1), axis=-1).sum(1).max() if luz is None else luz[0]; h = np.linalg.norm(np.diff(V, axis=0), axis=-1).sum(0).max() if luz is None else luz[1]
            luz = np.stack(np.meshgrid(np.linspace(0, w, nx), np.linspace(0, h, ny)), -1)
        t = tinte if tinte is not None else s.tinte if s.tinte is not None else (1, 1, 1); t = np.broadcast_to(A_(t, float), (ny, nx, 3)).reshape(-1, 3)
        s.P.append(dict(mat=mat, V=v @ s.M.T + s.T, N=n @ s.M.T, uv=A_(uv, float).reshape(-1, 2) / LADO[mat], luz=A_(luz, float).reshape(-1, 2), F=F, t=t, d=dens * s.dens, doble=doble)); return s

    # ---------------------------------------------------------------- caja con canto redondeado (6 caras, la veta sigue el lado largo)
    def caja(s, mat, w, h, d, x=0, y=0, z=0, ry=0, rx=0, rz=0, canto=.008, paso=.12, bulto=0.0, f=3.0, fn=None, tinte=None, dens=1.0, caras="xXyYzZ", var=.12, veta=None):
        H = A_([w, h, d], float) / 2; c = min(canto, H.min() * .95); I = H - c; R = giro(ry, rx, rz); C = A_([x, y, z], float); L = int(np.argmax(H)) if veta is None else "xyz".index(veta); of = s.r.uniform(0, 5, 2); an = np.tan([math.pi / 4, math.pi / 8, 0]); sem = int(s.r.integers(1, 9999))
        t = A_(tinte if tinte is not None else (1, 1, 1), float) * (1 + s.r.uniform(-var, var))
        for eje, sg, ltr in ((0, 1, "X"), (0, -1, "x"), (1, 1, "Y"), (1, -1, "y"), (2, 1, "Z"), (2, -1, "z")):
            if ltr not in caras: continue
            a, b = [q for q in range(3) if q != eje]; g = []
            for q in (a, b):
                k = max(1, int(round(2 * I[q] / paso))); m = np.linspace(-I[q], I[q], k + 1); g.append((np.concatenate([[-I[q]] * 2, m, [I[q]] * 2]), np.concatenate([-an[:2], np.zeros(k + 1), an[1::-1]])))
            (pa, ta), (pb, tb) = g; PA, PB = np.meshgrid(pa, pb); TA, TB = np.meshgrid(ta, tb); n = np.zeros(PA.shape + (3,)); n[..., a], n[..., b], n[..., eje] = TA, TB, sg; n /= np.linalg.norm(n, axis=-1, keepdims=True); p = np.zeros_like(n); p[..., a], p[..., b], p[..., eje] = PA, PB, sg * I[eje]; p = p + n * c
            if bulto: p = p + n * (fbm(p, f, sem) * bulto)[..., None]
            ua, ub = p[..., a], p[..., b]; uv = np.stack([ub, ua] if L == a else [ua, ub], -1) + of + eje * .37 + (sg > 0) * .19
            luz = np.stack([p[..., a] + H[a] + .01, p[..., b] + H[b] + .01], -1)
            if fn is not None: s.parche(mat, fn(p @ R.T + C), uv, luz, fuera=("p", fn(C[None])[0]), tinte=t, dens=dens)
            else: s.parche(mat, p @ R.T + C, uv, luz, n @ R.T, tinte=t, dens=dens)
        return s

    def torno(s, mat, perfil, x=0, y=0, z=0, n=28, k=1.0, liso=5, bulto=0.0, f=6.0, ry=0, rx=0, rz=0, gajos=None, tinte=None, dens=1.0, var=.10, arco=(0, 2 * math.pi)):
        """perfil [[radio, alto], …] de abajo arriba. gajos = (número, hondo) para acanalar"""
        p = suaviza(perfil, liso) if liso else A_(perfil, float); p = p * k; l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); a = np.linspace(*arco, n + 1); rm = max(p[:, 0].max() * .8, .004); R = p[:, 0][:, None] * np.ones(n + 1); sem = int(s.r.integers(1, 9999))
        if gajos: R = R * (1 - gajos[1] * np.abs(np.sin(a * gajos[0] / 2)) ** 1.0)
        V = np.stack([R * np.cos(a), np.broadcast_to(p[:, 1][:, None], R.shape), R * np.sin(a)], -1); tg = np.gradient(p, axis=0); n2 = np.stack([tg[:, 1], -tg[:, 0]], 1); n2 /= np.linalg.norm(n2, axis=1, keepdims=True) + 1e-9
        N = np.stack([n2[:, 0][:, None] * np.cos(a), np.broadcast_to(n2[:, 1][:, None], R.shape), n2[:, 0][:, None] * np.sin(a)], -1)
        if gajos: N = np.cross(np.gradient(V, axis=1), np.gradient(V, axis=0)); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-9; N *= np.sign(np.sum(N * V * [1, 0, 1])) or 1
        if bulto: V = V + N * (fbm(V, f, sem) * bulto)[..., None]
        G = giro(ry, rx, rz); uv = np.stack(np.meshgrid((a - a[0]) * rm, l), -1) + s.r.uniform(0, 5, 2); t = A_(tinte if tinte is not None else (1, 1, 1), float) * (1 + s.r.uniform(-var, var))
        return s.parche(mat, V @ G.T + [x, y, z], uv, np.stack(np.meshgrid((a - a[0]) * rm, l), -1), N @ G.T, tinte=t, dens=dens)

    def tubo(s, mat, pts, rad, n=8, liso=6, tinte=None, dens=1.0, plano=1.0, var=.08):
        p = A_(pts, float); rad = np.broadcast_to(A_(rad, float), (len(p),))
        if liso and len(p) > 2: q = suaviza3(np.hstack([p, rad[:, None]]), liso); p, rad = q[:, :3], q[:, 3]
        T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; u = A_([0, 1., 0]) if abs(T[0, 1]) < .9 else A_([1., 0, 0]); U = []
        for t in T: u = u - t * (u @ t); u = u / (np.linalg.norm(u) + 1e-9); U.append(u)
        U = A_(U); W = np.cross(T, U); a = np.linspace(0, 2 * math.pi, n + 1); N = U[:, None] * np.cos(a)[None, :, None] + W[:, None] * np.sin(a)[None, :, None]; V = p[:, None] + (U[:, None] * np.cos(a)[None, :, None] * plano + W[:, None] * np.sin(a)[None, :, None]) * rad[:, None, None]; l = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); uv = np.stack(np.meshgrid(a * rad.max(), l), -1)
        return s.parche(mat, V, uv + s.r.uniform(0, 5, 2), uv, N, tinte=A_(tinte if tinte is not None else (1, 1, 1), float) * (1 + s.r.uniform(-var, var)), dens=dens)

    def bola(s, mat, r, x, y, z, ex=(1, 1, 1), n=16, **k):
        a = np.linspace(-math.pi / 2, math.pi / 2, n // 2 + 2); m0, t0 = s.M, s.T; s.T = t0 + m0 @ A_([x, y, z], float); s.M = m0 @ np.diag(A_(ex, float)); s.torno(mat, np.stack([np.cos(a) * r, np.sin(a) * r], 1), n=n, liso=0, **k); s.M, s.T = m0, t0; return s

    # ---------------------------------------------------------------- muro con el relieve REAL de su piedra (el mismo mapa de altura de la textura)
    def muro(s, mat, org, eu, w, h, nor, arcos=(), paso=.03, k=1.0, dens=1.0, uv0=(0, 0), tinte=None, h0=0.0, ev=(0, 1, 0), sucio=True, techo=None):
        """org = esquina de abajo; eu = dirección del ancho; nor = hacia el cuarto; arcos = [(centro, base, ancho, alto)] (medio punto) en coordenadas del muro"""
        H = _alto(mat); nx, ny = int(w / paso) + 1, int((h - h0) / paso) + 1; a, b = np.meshgrid(np.linspace(0, w, nx), np.linspace(h0, h, ny)); eu, nor, ev = A_(eu, float), A_(nor, float), A_(ev, float); uv = np.stack([a + uv0[0], b + uv0[1]], -1); L = LADO[mat]; q = H.shape[0]
        iu = (uv[..., 0] / L * q).astype(int) % q; iv = ((-uv[..., 1] / L) * q).astype(int) % q; al = H[iv, iu] * k; V = A_(org, float) + a[..., None] * eu + b[..., None] * ev + (al[..., None]) * nor; hu = np.zeros((ny - 1, nx - 1), bool); ca, cb = (a[:-1, :-1] + a[1:, 1:]) / 2, (b[:-1, :-1] + b[1:, 1:]) / 2
        for c, y0, an, alt in arcos: r = an / 2; yc = y0 + alt - r; hu |= (np.abs(ca - c) < r) & (cb > y0) & (cb < yc) | (np.hypot(ca - c, cb - yc) < r)
        if techo is not None: hu |= cb > techo(ca)
        t = A_(tinte if tinte is not None else (1, 1, 1), float)[None, None] * np.ones((ny, nx, 1))
        if sucio: m = fbm(V, .9, 3)[..., None]; bajo = np.exp(-b / .45)[..., None] * (.75 + .5 * fbm(V, 3, 5)[..., None]); t = t * (1 + .16 * m) * (1 - .42 * np.clip(bajo, 0, 1)) * (1 - A_([.0, .10, .24]) * np.clip(bajo, 0, 1) * .5); chor = np.clip(fbm(np.stack([a * 5.5, b * .45, a * 0 + 7], -1), 1, 9) - .18, 0, 1)[..., None]; t = t * (1 - .75 * chor)
        s.parche(mat, V, uv, np.stack([a, b - h0], -1), np.broadcast_to(nor, V.shape), tinte=t, dens=dens, hueco=hu); return s

    def dovelas(s, mat, org, eu, nor, arco, ancho=.26, fondo=.34, n=11, sale=.03, jambas=True, tinte=None, dens=1.0, doble=False):
        """arco de piedras de verdad: dovelas, clave y jambas de sillares alternos"""
        c, y0, an, alt = arco; r = an / 2; yc = y0 + alt - r; org, eu, nor = A_(org, float), A_(eu, float), A_(nor, float); ev = A_([0, 1., 0])
        def dob(p): return org + ((c + (r + p[..., 1]) * np.cos(p[..., 0]))[..., None] * eu + (yc + (r + p[..., 1]) * np.sin(p[..., 0]))[..., None] * ev + p[..., 2][..., None] * nor)
        for i in range(n):
            a0 = (i + .5) / n * math.pi; clave = i == n // 2; da = math.pi / n; g = .010 / r; m0, t0 = s.M, s.T
            hh = ancho * (1.12 if clave else 1 + s.r.uniform(-.05, .05)); W = (da - g) * (r + hh / 2)
            s.caja(mat, W, hh, fondo + (.05 if clave else 0), 0, hh / 2 - .012, sale - fondo / 2 + (.02 if clave else 0) + s.r.uniform(-.006, .006), canto=.014, paso=.05, bulto=.007, f=7, tinte=tinte, dens=dens, fn=lambda p, a0=a0, hh=hh: dob(np.stack([a0 + p[..., 0] / (r + hh / 2), p[..., 1], p[..., 2]], -1)))
            if doble: s.caja(mat, W * 1.12, .07, .10, 0, hh + .035, sale + .02, canto=.02, paso=.05, tinte=tinte, dens=dens, fn=lambda p, a0=a0, hh=hh: dob(np.stack([a0 + p[..., 0] / (r + hh) / 1.0, p[..., 1], p[..., 2]], -1)))
        # mortero: una tira por junta, del ancho justo de la junta (una caja entera escondida hornea negro y ensucia lo poco que asoma)
        mo = A_(tinte if tinte is not None else (1, 1, 1), float) * .92; H_ = ancho * .90
        for i in range(1, n): a0 = i / n * math.pi; s.caja(mat, .014, H_, fondo - .012, 0, H_ / 2 - .004, sale - fondo / 2, canto=.001, paso=.05, bulto=.003, f=14, tinte=mo, dens=dens * .7, fn=lambda p, a0=a0: dob(np.stack([a0 + p[..., 0] / (r + p[..., 1]), p[..., 1], p[..., 2]], -1)))
        if jambas:
            for l in (-1, 1):
                y, j = y0, int(s.r.integers(0, 2))
                while y < yc - .02:
                    hh = min(s.r.uniform(.20, .31), yc - y); hh = yc - y if yc - y - hh < .12 else hh; q = ancho * (1.25 if j % 2 else .85); p = org + (c + l * (r + q / 2 - .012)) * eu + (y + hh / 2) * ev + (sale - fondo / 2 + s.r.uniform(-.007, .007)) * nor
                    ry = math.atan2(-eu[2], eu[0]); s.caja(mat, q, hh - .009, fondo, *p, ry, canto=.014, paso=.06, bulto=.007, f=6, tinte=tinte, dens=dens); y += hh; j += 1; q = ancho * .82; p = org + (c + l * (r + q / 2 - .006)) * eu + y * ev + (sale - fondo / 2) * nor; s.caja(mat, q, .013, fondo - .012, *p, ry, canto=.001, paso=.05, bulto=.003, f=14, tinte=mo, dens=dens * .7)
        return s

    def columna(s, x, z, alto, r=.15, mat="talla", n=26, tinte=(.86, .77, .66), dens=1.0, collar=None):
        s.caja(mat, r * 2.9, .10, r * 2.9, x, .05, z, canto=.012, bulto=.005, tinte=tinte, dens=dens)
        s.torno(mat, [[r * 1.38, .10], [r * 1.42, .13], [r * 1.36, .165], [r * 1.14, .18], [r * 1.12, .205], [r * 1.24, .235], [r * 1.18, .265], [r * 1.02, .285], [r, .33]], x, 0, z, n, tinte=tinte, dens=dens)
        y, yt = .33, alto - .42
        while y < yt - .01: h = min(s.r.uniform(.42, .62), yt - y); h = yt - y if yt - y - h < .2 else h; e = r * s.r.uniform(.985, 1.012); s.torno(mat, [[e * .955, y], [e, y + .012], [e, y + .012], [e, y + h - .012], [e, y + h - .012], [e * .955, y + h]], x + s.r.uniform(-.003, .003), 0, z, n, liso=2, bulto=.006, f=5, tinte=tinte, dens=dens); y += h
        c = alto - .42; s.torno(mat, [[r, c], [r * 1.16, c + .02], [r * 1.16, c + .05], [r * 1.02, c + .065], [r * 1.05, c + .12], [r * 1.25, c + .24], [r * 1.62, c + .31]], x, 0, z, n, tinte=tinte, dens=dens)
        for q in range(8):      # hojas del capitel
            a = q * math.pi / 4 + .2; d = A_([math.cos(a), 0, math.sin(a)]); b = A_([x, c + .07, z]); s.tubo(mat, [b + d * r * 1.03, b + d * r * 1.22 + [0, .10, 0], b + d * r * 1.62 + [0, .19, 0], b + d * r * 1.80 + [0, .165, 0]], [r * .26, r * .30, r * .17, r * .05], 8, 4, tinte=tinte, dens=dens, plano=.45)
        s.caja(mat, r * 3.5, .10, r * 3.5, x, alto - .05, z, canto=.014, bulto=.004, tinte=tinte, dens=dens); return s

    # ---------------------------------------------------------------- utilería
    def libro(s, x, y, z, w=.17, h=.24, g=.05, ry=0, rx=0, rz=0, color=None, dens=1.4):
        """tomo cerrado: g = grueso en x, h = alto en y, w = fondo en z, lomo hacia +z"""
        C = A_([(.62, .24, .16), (.26, .32, .20), (.95, .74, .50), (.22, .25, .34), (.72, .46, .24), (.24, .20, .17), (.50, .13, .10), (.55, .42, .28)])[s.r.integers(0, 8)] if color is None else A_(color); m0, t0 = s.M, s.T; s.T = t0 + m0 @ A_([x, y, z], float); s.M = m0 @ giro(ry, rx, rz); e = .0045
        for l in (-1, 1): s.caja("cuero", e, h, w, l * (g / 2 - e / 2), h / 2, 0, canto=.0018, paso=.08, tinte=C, dens=dens, var=.04)
        a = np.linspace(-1, 1, 9); yy = np.linspace(0, h, 44); ner = sum(np.exp(-((yy - h * q) / .006) ** 2) for q in (.14, .34, .64, .86)) * .004; A, Y = np.meshgrid(a, yy); q0 = s.r.random(); V_ = Y / h; oro = sum((np.abs(Y - h * q - .008 * l) < .0026) for q in (.14, .34, .64, .86) for l in (-1, 1)) * (q0 < .7); tej = (V_ > .69) & (V_ < .81) & (np.abs(A) < .86) & (q0 < .8); let = tej & (np.abs((V_ - .715) % .034 - .017) < .007) & (np.abs(A) < .62)
        lomo = (np.broadcast_to(C * 1.05, Y.shape + (3,)) * (.82 + .30 * np.abs(A) ** 3)[..., None]).copy(); lomo[tej] = A_([(.30, .10, .07), (.16, .13, .11), (.95, .78, .52)][s.r.integers(0, 3)]); lomo[let] = (1.7, 1.25, .62); lomo[oro > 0] = (1.55, 1.12, .55); X = A * g / 2; Z = w / 2 + (1 - A ** 2) * (g * .22) + ner[:, None] * (1 - A ** 4); s.parche("cuero", np.stack([X, Y, Z], -1), np.stack([X + w, Y], -1), fuera=(0, 0, 1), tinte=lomo, dens=dens)
        s.caja("papel", g - 2 * e, h - .012, w - .010, 0, h / 2, -.003, canto=.002, paso=.08, tinte=(1, .97, .9), dens=dens, caras="yYz", veta="x"); s.M, s.T = m0, t0; return s

    def pila(s, x, z, n=5, y=0.0, w=.24, dx=.02):
        for i in range(n): g = s.r.uniform(.03, .065); s.libro(x + s.r.uniform(-dx, dx), y + g / 2, z + s.r.uniform(-dx, dx), w * s.r.uniform(.68, .82), w * s.r.uniform(.95, 1.2), g, s.r.uniform(-.5, .5) + (math.pi if s.r.random() < .4 else 0), 0, -math.pi / 2); y += g
        return y

    def abierto(s, x, y, z, ry=0, w=.17, h=.25):
        m0, t0 = s.M, s.T; s.T = t0 + m0 @ A_([x, y, z], float); s.M = m0 @ giro(ry); s.caja("cuero", w * 2 + .02, .006, h + .012, 0, .003, 0, canto=.002, dens=1.3)
        for l in (-1, 1): a, b = np.meshgrid(np.linspace(0, 1, 14), np.linspace(-.5, .5, 5)); s.parche("papel", np.stack([l * a * w, .008 + .030 * np.sin(np.minimum(a * 5, math.pi / 2)) * (1 - a ** 2 * .75), b * h], -1), np.stack([a * .1, b * .002], -1) + s.r.uniform(0, 1, 2), fuera=(0, 1, 0), tinte=(1.05, 1.0, .9), dens=1.4)
        s.M, s.T = m0, t0; return s

    def hoja(s, x, y, z, ry=0, w=.16, h=.22, riza=.02, tinte=(.98, .92, .80)):
        m0, t0 = s.M, s.T; s.T = t0 + m0 @ A_([x, y, z], float); s.M = m0 @ giro(ry); a, b = np.meshgrid(np.linspace(-.5, .5, 9), np.linspace(-.5, .5, 11)); k = s.r.uniform(-1, 1, 4); s.parche("papel", np.stack([a * w, .003 + riza * (np.maximum(0, a * k[0] + b * k[1]) ** 2 * 3 + np.maximum(0, -a * k[2] + b * k[3]) ** 2 * 2), b * h], -1), np.stack([a * .1, b * .002], -1) + s.r.uniform(0, 1, 2), fuera=(0, 1, 0), tinte=tinte, dens=1.2, doble=True); s.M, s.T = m0, t0; return s

    def vela(s, x, y, z, h=.12, r=.014, plato=True, grupo="velas"):
        a = s.r.uniform(0, 6.28); s.torno("cera", [[r * 1.7, 0], [r * 1.25, .006], [r * 1.02, .02], [r, h * .6], [r * 1.05, h - .006], [r * .96, h], [r * .6, h - .005], [0, h - .007]], x, y, z, 12, bulto=.0022, f=45, dens=1.6, var=.04)
        for i in range(4): b = a + i * 1.7 + s.r.uniform(-.3, .3); l = h * s.r.uniform(.25, .8); d = A_([math.cos(b), 0, math.sin(b)]); s.tubo("cera", [[x + d[0] * r, y + h - .002, z + d[2] * r], [x + d[0] * r * 1.12, y + h - l * .5, z + d[2] * r * 1.12], [x + d[0] * r * 1.1, y + h - l, z + d[2] * r * 1.1]], [.002, .0028, .0036], 6, 3, dens=1.4)
        if plato: s.torno("cera", [[r * 2.6, 0], [r * 2.3, .004], [r * 1.2, .008]], x, y, z, 12, bulto=.004, f=60)
        s.tubo("carbon", [[x, y + h - .008, z], [x + .001, y + h + .006, z], [x + .003, y + h + .011, z]], [.0012, .0012, .0008], 5, 2); s.velas.append([*(s.M @ A_([x, y + h + .012, z]) + s.T), grupo]); return s

    def jarro(s, x, z, k=1.0, y=0.0, tinte=None, boca=1.0, asas=False, rx=0, rz=0, mat="barro"):
        s.torno(mat, [[0, .006], [.115, 0], [.135, .012], [.19, .10], [.255, .24], [.272, .36], [.245, .49], [.175, .59], [.128 * boca, .635], [.122 * boca, .665], [.150 * boca, .70], [.166 * boca, .716], [.160 * boca, .73], [.135 * boca, .722], [.104 * boca, .66], [.092 * boca, .60], [.06, .54], [0, .52]], x, y, z, 40, k, liso=5, bulto=.012, f=4, tinte=tinte, rx=rx, rz=rz)
        for yy, rr in (): s.tubo(mat, [[x + math.cos(a) * rr * k, y + yy * k, z + math.sin(a) * rr * k] for a in np.linspace(0, 2 * math.pi, 41)], .007 * k, 6, 0, tinte=tinte) if not (rx or rz) else None
        if asas:
            for l in (0, math.pi): c, q = math.cos(l + .5), math.sin(l + .5); s.tubo(mat, [[x + c * a * k, y + b * k, z + q * a * k] for a, b in ((.15, .60), (.235, .635), (.275, .56), (.245, .47))], .017 * k, 8, 5, tinte=tinte)
        return s

    # ---------------------------------------------------------------- empaquetado de la luz y salida
    def guarda(s, car, px=4096, nombre="geo", borde=3):
        os.makedirs(car, exist_ok=True); D = []
        for p in s.P: q = p["luz"] - p["luz"].min(0); p["_l"] = q * p["d"]; D.append(p["_l"].max(0) + 1e-4)
        D = A_(D)
        def cabe(k, pon=False):
            W = np.ceil(D * k).astype(int) + 2 * borde + 1; gira = W[:, 1] > W[:, 0]; w = np.where(gira, W[:, 1], W[:, 0]); h = np.where(gira, W[:, 0], W[:, 1]); o = np.lexsort((-w, -h)); x = y = alto = 0; X = np.zeros((len(D), 2), int); est = []      # estantes; los huecos que sobran a la derecha se rellenan con lo pequeño
            for i in o:
                if w[i] > px: return None
                for e in est:
                    if e[2] >= h[i] and px - e[0] >= w[i]: X[i] = e[0], e[1]; e[0] += w[i]; break
                else:
                    if y + h[i] > px: return None
                    est.append([w[i], y, h[i]]); X[i] = 0, y; y += h[i]
            return X, gira
        a, b = 10., 4000.
        for _ in range(26):
            m = (a + b) / 2
            if cabe(m) is None: b = m
            else: a = m
        X, gira = cabe(a); mats = sorted({p["mat"] for p in s.P}); V, N, U, L, T, F, G = [], [], [], [], [], [], []; nv = ni = 0
        for m in mats:
            i0 = ni
            for j, p in enumerate(s.P):
                if p["mat"] != m: continue
                q = p["_l"] * a; q = q[:, ::-1] if gira[j] else q; L.append((q + X[j] + borde + .5) / px); V.append(p["V"]); N.append(p["N"] / (np.linalg.norm(p["N"], axis=1, keepdims=True) + 1e-9)); U.append(p["uv"]); T.append(p["t"]); F.append(p["F"] + nv); nv += len(p["V"]); ni += p["F"].size
            G.append([m, i0, ni - i0])
        f4 = lambda x: np.concatenate(x).astype("<f4"); V, N, U, L = f4(V), f4(N), f4(U), f4(L); T = (np.clip(np.concatenate(T) / 2, 0, 1) * 255 + .5).astype("u1"); T = np.hstack([T, np.full((len(T), 1), 255, "u1")]); F = np.concatenate(F).astype("<u4")
        with open(os.path.join(car, nombre + ".bin"), "wb") as h:
            for q in (V, N, U, L, T, F): h.write(q.tobytes())
        json.dump(dict(nv=len(V), ni=int(F.size), px=px, grupos=G, velas=[[round(float(q), 4) for q in v[:3]] + [v[3]] for v in s.velas], px_por_m=round(a, 1)), open(os.path.join(car, nombre + ".json"), "w")); print(nombre, len(s.P), "cartas ·", len(V), "vértices ·", F.size // 3, "triángulos ·", round(a, 1), "px/m de luz", flush=True); return V, N, U, L, T, F, G


def suaviza3(p, n):
    q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); t = np.linspace(0, 1, n, endpoint=False)[:, None]; o = [.5 * (2 * q[i] + (q[i + 1] - q[i - 1]) * t + (2 * q[i - 1] - 5 * q[i] + 4 * q[i + 1] - q[i + 2]) * t * t + (3 * q[i] - q[i - 1] - 3 * q[i + 1] + q[i + 2]) * t ** 3) for i in range(1, len(q) - 2)]; return np.vstack(o + [p[-1:]])


_H = {}
def _alto(m):
    if m not in _H:
        import cv2
        h = np.load(os.path.join(TEX, m + "_h.npy")).astype(np.float32); g = cv2.GaussianBlur(np.pad(h, 32, mode="wrap"), (0, 0), 9)[32:-32, 32:-32]; _H[m] = g
    return _H[m]


# ==================================================================== paño: simulación por posiciones (peso, roce, choque contra cajas redondas y cojines)
@njit(cache=True)
def _sim(P, Q, M, L, sol, cj, el, pasos, g, roce, rad, piso, it):
    ny, nx = M.shape; n0 = len(L)
    for paso in range(pasos):
        for j in range(ny):
            for i in range(nx):
                if M[j, i] == 0: continue
                for d in range(3): v = (P[j, i, d] - Q[j, i, d]) * .982; Q[j, i, d] = P[j, i, d]; P[j, i, d] += v
                P[j, i, 1] -= g
        for _ in range(it):
            for c in range(n0):
                j, i, b, a = sol[c, 0], sol[c, 1], sol[c, 2], sol[c, 3]; dx, dy, dz = P[b, a, 0] - P[j, i, 0], P[b, a, 1] - P[j, i, 1], P[b, a, 2] - P[j, i, 2]; l = (dx * dx + dy * dy + dz * dz) ** .5 + 1e-9; k = (l - L[c]) / l; r = 1.0 if sol[c, 4] == 0 else (.55 if sol[c, 4] == 1 else .10)
                w0, w1 = M[j, i], M[b, a]; w = w0 + w1
                if w == 0: continue
                k *= r / w; P[j, i, 0] += dx * k * w0; P[j, i, 1] += dy * k * w0; P[j, i, 2] += dz * k * w0; P[b, a, 0] -= dx * k * w1; P[b, a, 1] -= dy * k * w1; P[b, a, 2] -= dz * k * w1
            for j in range(ny):
                for i in range(nx):
                    if M[j, i] == 0: continue
                    for q in range(len(cj)):          # caja redonda: centro 0-2, medio 3-5, canto 6
                        c = cj[q]; e0, e1, e2 = P[j, i, 0] - c[0], P[j, i, 1] - c[1], P[j, i, 2] - c[2]; q0, q1, q2 = abs(e0) - c[3] + c[6], abs(e1) - c[4] + c[6], abs(e2) - c[5] + c[6]; m0, m1, m2 = max(q0, 0.), max(q1, 0.), max(q2, 0.); fu = (m0 * m0 + m1 * m1 + m2 * m2) ** .5; de = fu + min(max(q0, max(q1, q2)), 0.) - c[6] - rad
                        if de < 0:
                            if fu > 1e-6: n = (m0 / fu * np.sign(e0), m1 / fu * np.sign(e1), m2 / fu * np.sign(e2))
                            elif q1 >= q0 and q1 >= q2: n = (0., np.sign(e1), 0.)
                            elif q0 >= q2: n = (np.sign(e0), 0., 0.)
                            else: n = (0., 0., np.sign(e2))
                            for d in range(3): P[j, i, d] -= de * n[d]; Q[j, i, d] += (P[j, i, d] - Q[j, i, d]) * roce
                    for q in range(len(el)):          # cojín: elipsoide
                        c = el[q]; e0, e1, e2 = (P[j, i, 0] - c[0]) / (c[3] + rad), (P[j, i, 1] - c[1]) / (c[4] + rad), (P[j, i, 2] - c[2]) / (c[5] + rad); l = (e0 * e0 + e1 * e1 + e2 * e2) ** .5
                        if l < 1 and l > 1e-6:
                            for d in range(3): P[j, i, d] = c[d] + (P[j, i, d] - c[d]) / l; Q[j, i, d] += (P[j, i, d] - Q[j, i, d]) * roce
                    if P[j, i, 1] < piso + rad: P[j, i, 1] = piso + rad; Q[j, i, 0] += (P[j, i, 0] - Q[j, i, 0]) * roce; Q[j, i, 2] += (P[j, i, 2] - Q[j, i, 2]) * roce


def tela(V0, cajas=(), cojines=(), fijo=None, pasos=420, g=.00045, roce=.5, rad=.006, piso=0.0, it=10, encoge=1.0, semilla=1):
    """V0 [ny, nx, 3] = paño antes de caer; fijo = máscara de puntos clavados; encoge > 1 deja tela de sobra (más arruga). Devuelve la rejilla asentada."""
    P = A_(V0, float).copy(); ny, nx = P.shape[:2]; P += np.random.default_rng(semilla).normal(0, .0015, P.shape); S, L = [], []; B = A_(V0, float)
    for (dj, di, t) in ((0, 1, 0), (1, 0, 0), (1, 1, 1), (1, -1, 1), (0, 2, 2), (2, 0, 2)):
        for j in range(ny - dj):
            for i in range(max(0, -di), nx - max(0, di)): S.append((j, i, j + dj, i + di, t)); L.append(np.linalg.norm(B[j + dj, i + di] - B[j, i]) * encoge)
    r = np.random.default_rng(3).permutation(len(S)); _sim(P, P.copy(), (np.ones((ny, nx)) if fijo is None else 1. - fijo).astype(float), A_(L)[r], A_(S, np.int64)[r], A_(cajas, float).reshape(-1, 7), A_(cojines, float).reshape(-1, 6), pasos, g, roce, rad, piso, it); return P


def refina(P, k=2):
    from scipy.ndimage import zoom
    ny, nx = P.shape[:2]; return np.stack([zoom(P[..., d], ((ny * k - k + 1) / ny, (nx * k - k + 1) / nx), order=3, mode="nearest", grid_mode=False) for d in range(3)], -1)


def almohada(w, d, h, n=40, hunde=.0, semilla=1):
    """cojín relleno: dos parches (arriba, abajo) con costura, orejas en las puntas y arrugas que salen del canto"""
    a, b = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, n)); k = (1 - np.abs(a) ** 2.6).clip(0) ** .55 * (1 - np.abs(b) ** 2.6).clip(0) ** .55; ore = 1 - .10 * (1 - np.abs(b) ** 2) * np.abs(a) ** 3; ore2 = 1 - .12 * (1 - np.abs(a) ** 2) * np.abs(b) ** 3; X, Z = a * w / 2 * ore, b * d / 2 * ore2; P = np.stack([X * 9, Z * 9, X * 0 + semilla], -1)
    an = np.arctan2(b, a); ra = np.maximum(np.abs(a), np.abs(b)); ar = np.sin(an * 11 + 9 * ruido3(P, .30, semilla)) * np.exp(-((ra - .80) / (.20 + .10 * ruido3(P, .5, semilla + 9))) ** 2) * .009 * (.55 + .75 * ruido3(P, .45, semilla + 2)) + .010 * ruido3(P, .7, semilla + 4) * k; hu = hunde * np.exp(-((a - .1) ** 2 + (b * .8) ** 2) / .22); return [np.stack([X, l * (h / 2 * k + ar * np.minimum(1, k * 2) - (hu if l > 0 else 0)), Z], -1) for l in (1, -1)]
