"""sec_torre_noche.glb: la torre de control (y todo lo que lleva dentro) gira 90° sobre su eje para que la ventana rota de la radio, que en el juego mira al ESTE,
quede de cara a la cámara (la cámara del kit no pasa de ±40° de giro). Se corre UNA vez tras `pueblos.py ciudad torre_noche`."""
import json, struct, math, os
p = "../../_kit_atlas3d/modelos_fo/sec_torre_noche.glb"; d = open(p, "rb").read(); L = struct.unpack("<I", d[12:16])[0]; J = json.loads(d[20:20 + L])
LISTA = J["asset"].get("extras", {}).get("torre")
CX, CZ = -2478 + 900, -(-27835 + 27300); g = math.radians(-90); c, s = math.cos(g), math.sin(g); q0 = (0, math.sin(g / 2), 0, math.cos(g / 2)); n = 0
for x in ([] if LISTA else J["nodes"]):
    t = x.get("translation", [0, 0, 0])
    if math.hypot(t[0] - CX, t[2] - CZ) > 560 or "runway" in x["name"] or "wallend" in x["name"]: continue
    a, b = t[0] - CX, t[2] - CZ; x["translation"] = [CX + a * c + b * s, t[1], CZ - a * s + b * c]
    x2, y2, z2, w2 = x.get("rotation", [0, 0, 0, 1]); x1, y1, z1, w1 = q0; n += 1
    x["rotation"] = [w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2, w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2, w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2, w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2]
    print(x["name"], [round(v) for v in (x["translation"][0] - 900, -x["translation"][2] - 27300, x["translation"][1] + 10090)])
J["asset"].setdefault("extras", {})["torre"] = 1
J["scenes"][0]["nodes"] = [i for i in J["scenes"][0]["nodes"] if J["nodes"][i]["name"] not in ("woodpalettenv.002", "officechairruined01")]      # la tabla que tapaba la cara y la silla donde se para Curtis
b = json.dumps(J, separators=(",", ":")).encode(); b += b" " * (-len(b) % 4); r = d[20 + L:]
open(p, "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(b) + len(r)) + struct.pack("<I4s", len(b), b"JSON") + b + r); print(n)
