"""Placas de nombre del cuadro -> posición en el piso con la pose resuelta (Gavilán, 20-dic-2026).
  python posiciones.py <pose.json> '{"Chonn":[1128,375],...}' [--piso 34.0] [--alto 2.8]
pose.json = salida de blender_afina (pose = tx tz ty d yaw pitch vfov ppx). Devuelve x,z del pie (glTF del GLB)."""
import sys, json, math, numpy as np
a = sys.argv[1:]; op = dict(zip(a[2::2], a[3::2]))
p = json.load(open(a[0]))["pose"]; placas = json.loads(a[1])
piso = float(op.get("--piso", 34.0)); alto = float(op.get("--alto", 2.8))
tx, tz, ty, d, yaw, pitch, vfov, ppx = p
yr, pr = math.radians(yaw), math.radians(pitch)
fwd = np.array([math.sin(yr) * math.cos(pr), -math.sin(pr), -math.cos(yr) * math.cos(pr)])
C = np.array([tx, ty, tz]) - fwd * d
der = np.cross(fwd, [0, 1, 0]); der /= np.linalg.norm(der); arr = np.cross(der, fwd)
f = 540 / math.tan(math.radians(vfov) / 2)
out = {}
for n, (u, v) in placas.items():
    r = fwd * f + der * (u - ppx) + arr * (540 - v); r /= np.linalg.norm(r)
    y = piso + alto; t = (y - C[1]) / r[1]
    P = C + r * t
    out[n] = [round(float(P[0]), 2), round(float(P[2]), 2)]
    print(n, out[n], "dist cam %.1f" % t)
print(json.dumps(out))
