# -*- coding: utf-8 -*-
"""mc_mobs_secretos · convierte los modelos OFICIALES a un solo atlas/modelos/mobs.json que lee capas_mobs.js. Gavilán, 27-dic-2026.
  python -X utf8 videos/mc_mobs_secretos/atlas/modelos.py [ruta de java_models.json completo]
Dos fuentes:
  · JAVA 1.21.10 (la buena): modelos/Vuelca.java arranca el client.jar instalado, le pide TODOS sus LayerDefinition y escribe cada
    caja ya con sus vértices y UV → mismas cajas y mismo reparto de textura que el juego; por eso cuadra con las texturas Java del kit.
    Aquí se guarda recortado a lo que usa el video (modelos/java.json).
  · BEDROCK (geo_bedrock/*.geo.json): solo el ajolote (sus animaciones de nado necesitan las patas giradas del geo de Bedrock).
Espacio de salida (el del kit): píxeles, y hacia ARRIBA desde los pies, frente = +z, derecha de la criatura = −x, Euler ZYX.
  Java (y abajo, frente −z): (x, y, z) → (x, −y, −z), giros (rx, −ry, −rz); raíz a y = 24. Bedrock (frente −z, y arriba): (x, y, −z)."""
import json, math, os, sys
A = os.path.dirname(os.path.abspath(__file__)); M = os.path.join(A, "modelos")
QUIERO = ("phantom villager villager_baby zombie strider parrot iron_golem ghast creaking rabbit rabbit_baby warden ravager pillager evoker "
          "vindicator enderman cow cat creeper pig wolf squid ender_dragon player bed_head bed_foot vex").split()
r4 = lambda v: round(v, 4) + 0.0  # noqa: E731


def nor(q):
    a, b, c = (q[i][:3] for i in (0, 1, 2))
    u, v = [b[i] - a[i] for i in range(3)], [c[i] - b[i] for i in range(3)]
    n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]]
    k = math.sqrt(sum(x * x for x in n)); return [x / k for x in n] if k > 1e-9 else None


def java(D):
    sal = {}
    for n in QUIERO:
        P = D.get(f"minecraft:{n}#main") or sys.exit(f"falta {n}")
        # sentido de los vértices: se mide en las cajas gordas (normal hacia fuera) y se aplica a todas, también a las alas de papel
        voto = 0; huesos = []; crudo = n.startswith("bed_"); pila = {}
        for b in P:
            f = b["f"]; quads = []
            for c in b["cubos"]:
                qs = [[[p[i], p[i + 1], p[i + 2], p[i + 3], p[i + 4]] for i in range(0, 20, 5)] for p in c]
                qs = [[[v[0], v[1] if crudo else -v[1], v[2] if crudo else -v[2], v[3], v[4]] for v in q] for q in qs]
                todos = [v for q in qs for v in q]; cen = [sum(v[i] for v in todos) / len(todos) for i in range(3)]
                for q in qs:
                    N = nor(q)
                    if N is None: continue
                    m = [sum(v[i] for v in q) / 4 - cen[i] for i in range(3)]; d = sum(N[i] * m[i] for i in range(3))
                    voto += (d > .2) - (d < -.2); quads.append(q)
            s = 1 if crudo else -1; padre = pila.get(b["parent"], -1)
            pos = [f[0], s * f[1] + (24 if b["parent"] is None and not crudo else 0), s * f[2]]
            huesos.append(dict(n=b["name"] if b["parent"] is not None else "_raiz", p=padre, pos=[r4(x) for x in pos], rot=[r4(f[3]), r4(s * f[4]), r4(s * f[5])],
                               esc=[r4(x) for x in f[6:9]], q=quads))
            pila[b["name"]] = len(huesos) - 1
        for h in huesos:
            h["q"] = [[[r4(x) for x in v] for v in (q if voto > 0 else q[::-1])] for q in h["q"]]
        sal[n] = dict(fuente="java 1.21.10", huesos=huesos)
    return sal


def bedrock(archivo, ident, hueso_raiz=None):
    G = json.load(open(os.path.join(A, "geo_bedrock", archivo), encoding="utf-8"))
    g = next(x for x in G["minecraft:geometry"] if x["description"]["identifier"] == ident)
    tw, th = g["description"]["texture_width"], g["description"]["texture_height"]; piv, ix, hs = {None: [0, 0, 0]}, {None: -1}, []
    for b in g["bones"]:
        p, pp = b.get("pivot") or [0, 0, 0], piv[b.get("parent")]; rot = [math.radians(x) for x in b.get("rotation", b.get("bind_pose_rotation", [0, 0, 0]))]
        qs = []
        for c in b.get("cubes", []):
            assert not isinstance(c["uv"], dict) and "rotation" not in c, "caja con UV por cara o girada: usa el modelo Java"
            (ox, oy, oz), (w, h, d), (u, v), inf = c["origin"], c["size"], c["uv"], c.get("inflate", 0); mi = c.get("mirror", b.get("mirror", False))
            x0, x1, y0, y1, z0, z1 = ox - inf, ox + w + inf, oy - inf, oy + h + inf, -(oz + d + inf), -(oz - inf)      # z1 = frente
            R = dict(xm=[u, v + d, d, h], zp=[u + d, v + d, w, h], xp=[u + d + w, v + d, d, h], zm=[u + 2 * d + w, v + d, w, h], yp=[u + d, v, w, d], ym=[u + d + w, v, w, d])
            if mi: R["xm"], R["xp"] = R["xp"], R["xm"]
            C = dict(xm=[(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], zp=[(x0, y1, z1), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1)],       # esquinas: arriba-izq, abajo-izq, abajo-der, arriba-der
                     xp=[(x1, y1, z1), (x1, y0, z1), (x1, y0, z0), (x1, y1, z0)], zm=[(x1, y1, z0), (x1, y0, z0), (x0, y0, z0), (x0, y1, z0)],
                     yp=[(x0, y1, z0), (x0, y1, z1), (x1, y1, z1), (x1, y1, z0)], ym=[(x0, y0, z0), (x0, y0, z1), (x1, y0, z1), (x1, y0, z0)])
            for k, e in C.items():
                a, b_, cw, ch = R[k]
                if cw * ch == 0: continue
                us = [a, a, a + cw, a + cw]; vs = [b_, b_ + ch, b_ + ch, b_]
                if mi: us = [a + cw, a + cw, a, a]
                q = [[e[i][0] - p[0], e[i][1] - p[1], e[i][2] + p[2], us[i] / tw, vs[i] / th] for i in range(4)]
                if k == "ym": q = q[::-1]                             # la de abajo se pinta vista desde arriba (borde de abajo = frente)
                qs.append([[r4(x) for x in vv] for vv in q])
        ix[b["name"]] = len(hs); piv[b["name"]] = p
        hs.append(dict(n=b["name"], p=ix[b.get("parent")], pos=[r4(p[0] - pp[0]), r4(p[1] - pp[1]), r4(-(p[2] - pp[2]))], rot=[r4(rot[0]), r4(-rot[1]), r4(-rot[2])], esc=[1, 1, 1], q=qs))
    return dict(fuente="bedrock " + archivo, huesos=hs)


if __name__ == "__main__":
    f = os.path.join(M, "java.json")
    if len(sys.argv) > 1:
        D = json.load(open(sys.argv[1], encoding="utf-8")); D = {f"minecraft:{n}#main": D[f"minecraft:{n}#main"] for n in QUIERO}
        json.dump(D, open(f, "w", encoding="utf-8"), separators=(",", ":"))
    S = java(json.load(open(f, encoding="utf-8")))
    S["axolotl"] = bedrock("axolotl.geo.json", "geometry.axolotl")
    json.dump(S, open(os.path.join(M, "mobs.json"), "w", encoding="utf-8"), separators=(",", ":"))
    print(len(S), "modelos", os.path.getsize(os.path.join(M, "mobs.json")) // 1024, "KB")
