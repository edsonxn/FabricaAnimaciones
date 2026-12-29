# -*- coding: utf-8 -*-
"""Lector propio de Havok 2010.2 de 64 bits (Skyrim SE): esqueleto y animaciones REALES del juego (29-dic-2026, tes_enemigos_mal).
Quita la limitación de estilo_atlas3d §8.17 («sin animaciones Havok de SE»). Solo numpy; solo lectura.
  esqueleto(bytes) → dict(nombres, padres, T (n,3), R (n,4 xyzw), S (n,3))        character assets/skeleton.hkx
  animacion(bytes) → dict(dur, cuadros, hueso [índice por pista], T (f,p,3), R (f,p,4), S (f,p,3))   animations/*.hkx (hkaSplineCompressedAnimation)
Lo usa actor.py. Datos del juego: nunca a git.
"""
import struct

import numpy as np


class Pack:
    def __init__(s, d):
        if d[:8] != bytes.fromhex("57e0e05710c0c010") or d[16] != 8: raise ValueError("no es hkx packfile de 64 bits")
        s.d = d; s.sec = []
        for i in range(struct.unpack_from("<I", d, 0x14)[0]):
            o = 0x40 + i * 0x30; s.sec.append((d[o:o + 19].split(b"\0")[0].decode(), *struct.unpack_from("<7I", d, o + 20)))
        s.ptr, s.obj = {}, []
        for k, (n, base, loc, glo, vir, exp, imp, fin) in enumerate(s.sec):
            for o in range(base + loc, base + glo - 7, 8):
                a, b = struct.unpack_from("<ii", d, o)
                if a >= 0: s.ptr[base + a] = base + b
            for o in range(base + glo, base + vir - 11, 12):
                a, q, b = struct.unpack_from("<iii", d, o)
                if a >= 0: s.ptr[base + a] = s.sec[q][1] + b
            for o in range(base + vir, base + exp - 11, 12):
                a, q, b = struct.unpack_from("<iii", d, o)
                if a >= 0: s.obj.append((s.cad(s.sec[q][1] + b), base + a))

    def cad(s, o): return s.d[o:s.d.index(b"\0", o)].decode("latin1")
    def u(s, f, o): return struct.unpack_from("<" + f, s.d, o)
    def arr(s, o): return s.ptr.get(o, 0), s.u("i", o + 8)[0]


def esqueleto(d):
    p = Pack(d); o = [q for n, q in p.obj if n == "hkaSkeleton"]
    mejor = None
    for q in o:                                             # el de animación es el de más huesos (el otro es el del muñeco de trapo)
        n = p.arr(q + 40)[1]
        if mejor is None or n > mejor[1]: mejor = (q, n)
    q, n = mejor; a, _ = p.arr(q + 24); b, _ = p.arr(q + 40); c, _ = p.arr(q + 56)
    pose = np.frombuffer(d, "<f4", n * 12, c).reshape(n, 12)
    return dict(nombres=[p.cad(p.ptr[b + 16 * i]) for i in range(n)], padres=list(p.u(f"{n}h", a)), T=pose[:, :3].copy(), R=pose[:, 4:8].copy(), S=pose[:, 8:11].copy())


def _al(o, k): return (o + k - 1) // k * k


def _quat40(d, o):
    v = int.from_bytes(d[o:o + 5], "little"); x = [((v >> (12 * i) & 4095) - 2047) * .000345436 for i in range(3)]
    w = max(0., 1 - sum(q * q for q in x)) ** .5
    if v >> 38 & 1: w = -w
    x.insert(v >> 36 & 3, w); return x


def _quat48(d, o):
    a = struct.unpack_from("<3H", d, o); sh = (a[1] >> 14 & 2) | (a[0] >> 15 & 1); x = [((q & 32767) - 16383) * .000043161 for q in a]
    w = max(0., 1 - sum(q * q for q in x)) ** .5
    if a[2] >> 15: w = -w
    x.insert(sh, w); return x


ROT = {1: (5, 1, _quat40), 2: (6, 2, _quat48), 5: (16, 4, lambda d, o: list(struct.unpack_from("<4f", d, o)))}


def _spline(u, g, nud, cp):
    """valor en u de una B-spline de grado g con nudos `nud` y puntos cp (n+1, k)"""
    n = len(cp) - 1
    if u >= nud[n + 1]: i = n
    else:
        i = g
        while i < n and u >= nud[i + 1]: i += 1
    N = [1.0]
    for j in range(1, g + 1):
        q = [0.0] * (j + 1)
        for r in range(j):
            a, b = nud[i + r + 1], nud[i + 1 - j + r]; w = N[r] / (a - b) if a != b else 0.
            q[r] += (a - u) * w; q[r + 1] += (u - b) * w
        N = q
    return sum(N[k] * cp[i - g + k] for k in range(g + 1))


def _vector(d, o, tipo, q16, base):
    """pista de posición o escala → (función(u) o constante, nuevo desplazamiento)"""
    est, spl = tipo & 7, tipo >> 4 & 7
    if not spl:
        v = list(base)
        for i in range(3):
            if est >> i & 1: v[i] = struct.unpack_from("<f", d, o)[0]; o += 4
        return np.array(v, float), o
    n, g = struct.unpack_from("<HB", d, o); o += 3; nud = d[o:o + n + g + 2]; o = _al(o + n + g + 2, 4)
    v, lim = list(base), {}
    for i in range(3):
        if spl >> i & 1: lim[i] = struct.unpack_from("<2f", d, o); o += 8
        elif est >> i & 1: v[i] = struct.unpack_from("<f", d, o)[0]; o += 4
    k = len(lim); cp = np.tile(np.array(v, float), (n + 1, 1)); tam = 2 if q16 else 1
    a = np.frombuffer(d, "<u2" if q16 else "u1", (n + 1) * k, o).reshape(n + 1, k) / (65535. if q16 else 255.)
    for j, i in enumerate(lim): cp[:, i] = lim[i][0] + (lim[i][1] - lim[i][0]) * a[:, j]
    return (g, nud, cp), _al(o + (n + 1) * k * tam, 4)


def animacion(d):
    p = Pack(d); q = next(o for n, o in p.obj if n == "hkaSplineCompressedAnimation")
    dur, npis, nflo = p.u("fii", q + 20); nf, nb, mfb, masc = p.u("4i", q + 56); da, dn = p.arr(q + 152); bo, _ = p.arr(q + 88)
    offs = p.u(f"{nb}I", bo); D = d[da:da + dn]
    lig = next((o for n, o in p.obj if n == "hkaAnimationBinding"), None); hueso = list(range(npis))
    if lig is not None:
        a, n = p.arr(lig + 32)
        if n: hueso = list(p.u(f"{n}h", a))
    pis = []
    for b in range(nb):
        o0 = offs[b]; m = [struct.unpack_from("<4B", D, o0 + 4 * i) for i in range(npis)]; o = o0 + masc; L = []
        for cu, tp, tr, ts in m:
            t, o = _vector(D, o, tp, cu & 3, (0, 0, 0)); o = _al(o, 4)
            qr = cu >> 2 & 15
            if tr >> 4 or tr & 15:
                tam, al, lee = ROT[qr]
                if tr >> 4:
                    n, g = struct.unpack_from("<HB", D, o); o += 3; nud = D[o:o + n + g + 2]; o = _al(o + n + g + 2, al)
                    r = (g, nud, np.array([lee(D, o + tam * i) for i in range(n + 1)])); o += tam * (n + 1)
                else: o = _al(o, al); r = np.array(lee(D, o)); o += tam
            else: r = np.array([0., 0, 0, 1])
            o = _al(o, 4); s, o = _vector(D, o, ts, cu >> 6 & 3, (1, 1, 1)); o = _al(o, 4); L.append((t, r, s))
        fin = offs[b + 1] if b + 1 < nb else dn
        if o > _al(fin, 16) + 16: raise ValueError(f"bloque {b}: se pasó ({o} > {fin})")
        pis.append(L)
    T, R, S = np.zeros((nf, npis, 3)), np.zeros((nf, npis, 4)), np.zeros((nf, npis, 3))
    val = lambda x, u: x if isinstance(x, np.ndarray) else _spline(u, *x)
    for f in range(nf):
        b = min(f // max(mfb - 1, 1), nb - 1); u = f - b * (mfb - 1)
        for i, (t, r, s) in enumerate(pis[b]):
            T[f, i], S[f, i] = val(t, u), val(s, u); x = val(r, u); R[f, i] = x / (np.linalg.norm(x) or 1)
    return dict(dur=dur, cuadros=nf, hueso=hueso, T=T, R=R, S=S)
