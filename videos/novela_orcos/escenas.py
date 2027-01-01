# -*- coding: utf-8 -*-
"""Lo común de las escenas 2 y 4-12: tiempos (planos.py), voces ya grabadas (audio/lineas/plan.json), bocas y cierre.
En toma<N>.py:  from escenas import *; S = Escena_(2, dict(a=(0, 7), b=(7, 15)), voz={8: .3, …})  → S.C cortes, S.V[plano] inicio de la voz, S.D[plano] lo que dura."""
import json, sys
AV = _av = sys.argv[1:]; sys.argv = [sys.argv[0], *_av[1:]]
from base_o import *; import planos
def _k(k): return ("o" if k in "ao" else k)
class Escena_:
    def __init__(s, n, tomas, voz=None):
        s.n = n; s.nom = next(k for k in planos.P if k.startswith(f"{n} ")); L = planos.lee(planos.P[s.nom]); d = [float(x[0]) for x in L]; s.C = [q(sum(d[:i])) for i in range(len(d) + 1)]; s.FIN = s.C[-1]; s.TOM = tomas; s.L = L
        pl = json.load(open(O + "/audio/lineas/plan.json", encoding="utf-8")).get(s.nom, []); s.pl = {}; s.V, s.D, s.K = {}, {}, {}
        for p, ini, dur, clave, dv, tx in pl: s.V[p] = q(s.C[p] + (voz or {}).get(p, min(.3, max(.05, (dur - dv) / 2)))); s.D[p] = dv; s.K[p] = clave; s.pl[p] = tx
    def habla(s, t0, *P, a=15, b=0):
        "la boca abre con cada sílaba mientras suena la frase del plano p; p puede ser (plano, desde, hasta) si solo habla un pedazo"
        K = [[t0, 0, 0, b]]
        for p in P:
            if isinstance(p, tuple): p, x, y = p; t, d = s.V[p] + x, y - x
            else: t, d = s.V[p], s.D[p]
            n = max(2, round(d / .15)); K += [[t, 0, 0, b]] + [[t + d * (i + .5) / n, 0, 0, b - a * (1 if i % 2 == 0 else .25) * (1 - .3 * i / n), "l"] for i in range(n)] + [[t + d, 0, 0, b]]
        return K
    def hace(s, f, x, lugar="valle", ap=3, luz=None):
        i, j = s.TOM[x]; T = Toma(lugar, s.C[i], s.C[j], luz); f(T, s.C); cierra(T, f"e{s.n}{x}", s.C[i:j], ap)
def corren(T, t0, t1, L, vel, sent=-1, desde=0, n0=0):
    "polvito bajo los pies de los que corren: L = [(x en t0, z)…], vel en yardas por segundo"
    T.polvo(*[dict(t=t, x=x + sent * vel * (t - t0), y=T.a(x + sent * vel * (t - t0), z) + .08, z=z, n=4, r=.32, dur=.45, abre=.6, sube=.4, s=i + 7 * k + n0) for k, (x, z) in enumerate(L) for i, t in enumerate([t0 + desde + .16 * j + .05 * k for j in range(int((t1 - t0 - desde) / .16))])])
