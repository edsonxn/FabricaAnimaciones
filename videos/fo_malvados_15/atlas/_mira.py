# -*- coding: utf-8 -*-
"""_mira.py T1 [n ...]  dónde cae cada modelo en el cuadro según chequeo.py (x, y en -1..1) cada .4 s, y dónde el rasante no tiene 3D grande."""
import sys, os, json
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQ, "../../../nucleo/atlas3d"))
import chequeo as Q
def carga(n):
    import inspect
    p = os.path.join(AQ, "tomas", n + ".json")
    return p
if __name__ == "__main__":
    n = sys.argv[1]; ids = [int(x) for x in sys.argv[2:]]
    d = json.load(open(os.path.join(AQ, "tomas", n + ".json"), encoding="utf-8")); lis = json.load(open(os.path.join(AQ, "tomas", "_lista.json"), encoding="utf-8")) if os.path.exists(os.path.join(AQ, "tomas", "_lista.json")) else {}
    g0 = lis.get(n, [0])[0]
    T = Q.Toma(os.path.join(AQ, "tomas", n + ".json"), d, g0)
    Q.actividad_3d(T)
    if "-c" in sys.argv: pass
    cur = d.get("curva") is not False; inc = {t: Q.camara_en(T.cam, t, cur)["incl"] for t in T.muestras}
    for a, b in Q.tramos(T.muestras, lambda t: inc[t] < Q.INCL_HORIZONTE and not T.grande.get(t)):
        print(f"RASANTE sin 3D: {a + g0:.1f}-{b + g0:.1f} incl {min(inc[t] for t in T.muestras if a <= t <= b):.0f}")
    T.cam_ok = True; cams = Q.camaras(T); dm = Q.dims_textura(d["capas"][0]["textura"]); prof = 100. * dm[1] / dm[0]
    for i in ids or [k for k, c in enumerate(d["capas"]) if c["tipo"] in ("modelo",)]:
        c = d["capas"][i]; t0, t1 = Q._vida(c, T); out = []
        for t in [x for x in T.muestras if t0 <= x <= t1 and x in cams][::max(1, int(.4 / Q.PASO))]:
            cc = c; K = c.get("camina")
            if K:
                j = 0
                while j < len(K) - 2 and t > K[j + 1][0]: j += 1
                a, b = K[j], K[min(j + 1, len(K) - 1)]; x = Q.clamp((t - a[0]) / (b[0] - a[0])) if b[0] > a[0] else 0
                cc = dict(c, u=a[1] + (b[1] - a[1]) * x, v=a[2] + (b[2] - a[2]) * x)
            if Q.es_claves(c.get("dy")): cc = dict(cc, dy=Q.claves(c["dy"], t, 0))
            q = Q.proyectar([Q._puntos_capa(cc, prof, cams[t])[0]], cams[t], prof, 16 / 9)
            out.append(f"{t + g0:.1f}:" + (f"({q[0][0]:.1f},{q[0][1]:.1f})" if q else "x"))
        print(f"#{i} {c.get('gltf', c['tipo']).split('/')[-1]}", " ".join(out))
