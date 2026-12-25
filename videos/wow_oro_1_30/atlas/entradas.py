# -*- coding: utf-8 -*-
"""Nadie aparece ni se esfuma de golpe a cuadro (25-dic, hallazgo del revisor). `corrige(X)` mira cada PERSONAJE (o1_*.glb) cuyo t0/t1 cae a media toma con él a la vista:
   si camina, alarga su camino hacia atrás (o hacia adelante) a su mismo paso hasta salir del cuadro; si no alcanza o está quieto, se funde en FUN segundos.
   Se saltan: `entra`, los que nacen/mueren bajo el suelo (dy < -.3) o en el aire, y los relevos (uno se apaga donde otro se enciende)."""
import json, math, os, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "..", "..", "..", "nucleo", "atlas3d"))
import chequeo as Q
FUN, MAX, LEJOS, PASO = .30, 1.7, 2.8, .05


def lado(X):
    from PIL import Image; Image.MAX_IMAGE_PIXELS = None
    tx = next(k["textura"] for k in X["capas"] if k["tipo"] == "mapa" and k.get("textura")); im = Image.open("C:/FabricaAnimaciones" + tx); return 100 * im.height / im.width


def visible(X, D, t, u, v, y, al):
    """parte (0-1) del personaje dentro del cuadro, por su caja aproximada"""
    C = Q.camara_en(X["camara"], t); ri, rg = math.radians(C["incl"]), math.radians(C["giro"]); R = C["dist"]
    o = ((C["u"] - .5) * 100, C["sobre"], (C["v"] - .5) * D); c = (o[0] + R * math.cos(ri) * math.sin(rg), o[1] + R * math.sin(ri), o[2] + R * math.cos(ri) * math.cos(rg))
    f = [(o[i] - c[i]) / R for i in range(3)]; L = math.hypot(f[0], f[2]); r = (-f[2] / L, 0, f[0] / L); up = (r[1] * f[2] - r[2] * f[1], r[2] * f[0] - r[0] * f[2], r[0] * f[1] - r[1] * f[0])
    def pr(h):
        p = ((u - .5) * 100 - c[0], h - c[1], (v - .5) * D - c[2]); z = sum(a * b for a, b in zip(p, f)); q = 540 / math.tan(math.radians(C["fov"] / 2)) / max(z, .05)
        return 960 + q * sum(a * b for a, b in zip(p, r)), 540 - q * sum(a * b for a, b in zip(p, up)), q, z
    a, b = pr(y), pr(y + al)
    if a[3] <= .3: return 0
    w = max(al * .55, .5) * a[2]; x0, x1, y0, y1 = min(a[0], b[0]) - w, max(a[0], b[0]) + w, b[1], a[1] + .1 * w
    return max(0, min(x1, 1920) - max(x0, 0)) * max(0, min(y1, 1080) - max(y0, 0)) / max((x1 - x0) * (y1 - y0), 1)


def pos(k, t):
    c = k.get("camina")
    if not c: return k["u"], k["v"]
    if t <= c[0][0]: return c[0][1], c[0][2]
    for a, b in zip(c, c[1:]):
        if t <= b[0]: s = (t - a[0]) / max(b[0] - a[0], 1e-6); return a[1] + (b[1] - a[1]) * s, a[2] + (b[2] - a[2]) * s
    return c[-1][1], c[-1][2]


def corrige(X, decir=True):
    if str(X.get("_nota", "")).startswith("P7A"): return []      # las crías salen del lomo del monte: así se aprobó
    D, f, L = lado(X), X["a"], X["capas"]; per = [k for k in L if k["tipo"] == "modelo" and "/o1_" in k["gltf"].replace("\\", "/")]; hecho = []
    alto = lambda k, t: Q.claves(k.get("alto"), t, 1.) or 1.
    def relevo(k, w):
        t = k[w]; otro = "t1" if w == "t0" else "t0"; p = pos(k, t)
        return any(o is not k and o.get(otro) is not None and abs(o[otro] - t) < .06 and math.dist(pos(o, t), p) < .012 for o in L if o["tipo"] == "modelo" and o.get("u") is not None)
    for k in per:
        for w, s in (("t0", -1), ("t1", 1)):
            t = k.get(w)
            if t is None or not .05 < t < f - .05 or k.get("ya_" + w): continue
            y = Q.claves(k.get("dy"), t, 0.)
            if (w == "t0" and k.get("entra")) or y < -.3 or y > 1.5 or alto(k, t) < .5 or relevo(k, w) or visible(X, D, t, *pos(k, t), y, alto(k, t)) < .06: continue
            c = k.get("camina"); n = None
            if c and len(c) > 1:
                a, b = (c[0], c[1]) if s < 0 else (pos(k, t - .1), pos(k, t))
                if s < 0: ini = max(t, c[0][0]); vel = [(b[i] - a[i]) / max(b[0] - a[0], 1e-6) for i in (1, 2)]; p0 = pos(k, t)
                else: ini = t; vel = [(b[i] - a[i]) / .1 for i in (0, 1)]; p0 = b
                if math.hypot(vel[0] * 100, vel[1] * D) > .4:
                    d = PASO
                    while d <= MAX and 0 < t + s * d < f:
                        q = (p0[0] + s * vel[0] * d, p0[1] + s * vel[1] * d)
                        if visible(X, D, t + s * d, *q, y, alto(k, t)) < .03: break
                        d += PASO
                    if d <= MAX: n = max(0., min(f, round(t + s * d, 2))); d = abs(n - t); q = [n, round(p0[0] + s * vel[0] * d, 5), round(p0[1] + s * vel[1] * d, 5)]
            if n is None and s < 0 and c and len(c) > 1 and math.hypot(vel[0] * 100, vel[1] * D) > .4:      # de frente no alcanza: que venga de otro lado (±80° de su rumbo), a su paso
                sp, ru, mej = math.hypot(vel[0] * 100, vel[1] * D), math.atan2(vel[1] * D, vel[0] * 100), None
                for g in range(-80, 81, 10):
                    a_ = ru + math.radians(g); d = PASO
                    while d <= min(LEJOS, t):
                        q_ = (p0[0] - math.cos(a_) * sp / 100 * d, p0[1] - math.sin(a_) * sp / D * d)
                        if visible(X, D, t - d, *q_, y, alto(k, t)) < .03:
                            if mej is None or d + abs(g) / 200 < mej[0]: mej = (d + abs(g) / 200, d, q_, g)
                            break
                        d += PASO
                if mej: n = round(t - mej[1], 2); q = [n, round(mej[2][0], 5), round(mej[2][1], 5)]; k["_rumbo"] = mej[3]
            if n is not None:
                if s < 0: k["camina"] = [q] + [x for x in c if x[0] >= t - 1e-6] if abs(c[0][0] - t) < .011 else [q, [t, *p0]] + [x for x in c if x[0] > t]
                else: k["camina"] = [x for x in c if x[0] < t - 1e-6] + [[t, *p0], q]
                k[w] = n; hecho.append(f"{k.get('ancla')} {w} {t}→{n} camino" + (f" (rumbo {k.pop('_rumbo'):+d}°)" if "_rumbo" in k else ""))
            elif k.get("op") is None:
                k["op"] = [[t, 0], [round(t + FUN, 2), 1]] if s < 0 else [[round(t - FUN, 2), 1], [t, 0]]; k["manchaOp"] = True; hecho.append(f"{k.get('ancla')} {w} {t} fundido")
            else: hecho.append(f"{k.get('ancla')} {w} {t} ¡ya tiene op!")
    if decir and hecho: print("   entradas:", " · ".join(hecho))
    return hecho
