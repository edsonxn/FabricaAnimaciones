# -*- coding: utf-8 -*-
"""Ajolote: cielo que se cuela con la cala final (§R87, tope 3 %). Dentro de turno.py: python ajo_cielo.py <toma sin .json>… → previews/cielo/<toma>_cala.txt/.jpg
Pinta de magenta el cielo del ambiente Y el cielo pintado del telón de la boca (todo lo que ajo_risco.py no tapa con acantilado)."""
import io, json, os, struct, subprocess, sys
import numpy as np; from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); R = "/videos/novela_vancleef/set/"
def magenta(n):
    q, s = f"{A}/set/ajo_cala_{n}_g.glb", f"{A}/set/ajo_cala_{n}_s.glb"
    if os.path.exists(s) and os.path.getmtime(s) > os.path.getmtime(q): return
    b = open(q, "rb").read(); L = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + L]); B = b[28 + L:]
    m = [m for m in j["materials"] if m.get("name") == "ajo_cielo"][0]; im = j["images"][j["textures"][m["emissiveTexture"]["index"]]["source"]]; w = j["bufferViews"][im["bufferView"]]; o = w.get("byteOffset", 0)
    a = np.asarray(Image.open(io.BytesIO(B[o:o + w["byteLength"]])).convert("RGB")).copy(); k = np.asarray(Image.open(f"{A}/previews/_ajo/risco_cielo.png").convert("L").resize((a.shape[1], a.shape[0]))) > 127; a[k] = (255, 0, 255); f = io.BytesIO(); Image.fromarray(a).save(f, "PNG"); f = f.getvalue(); f += b"\0" * (-len(f) % 4)
    B += b"\0" * (-len(B) % 4); j["bufferViews"].append(dict(buffer=0, byteOffset=len(B), byteLength=len(f))); im["bufferView"] = len(j["bufferViews"]) - 1; im["mimeType"] = "image/png"; B += f; j["buffers"][0]["byteLength"] = len(B)
    J = json.dumps(j).encode(); J += b" " * (-len(J) % 4); open(s, "wb").write(struct.pack("<4sII", b"glTF", 2, 28 + len(J) + len(B)) + struct.pack("<I4s", len(J), b"JSON") + J + struct.pack("<I4s", len(B), b"BIN\0") + B)
for n in ("dia", "noche"): magenta(n)
for e in sys.argv[1:]:
    e, _, cada = e.partition(":"); s = open(f"{A}/toma/{e}.json", encoding="utf8").read(); dia = "fondo_boca_dia" in s or "cala_dia" in s; c = "ajo_cala_%s_s.glb" % ("dia" if dia else "noche"); d = json.loads(s); k = 0
    for m in d["capas"]:
        x = m.get("anexos")
        if not x: continue
        y = [R + c if any(t in q for t in ("fondo_cueva", "ajo_cala_")) else R + "ajo_barco_g.glb" if q.endswith(("/barco.glb", "/ajo_barco.glb")) else q for q in x if "fondo_boca" not in q]; k += R + c in y; m["anexos"] = y
        if str(m.get("gltf")).endswith(("/barco.glb", "/ajo_barco.glb")): m["gltf"] = R + "ajo_barco_g.glb"
    if not k: print(e, "SIN CALA: no se mide"); continue
    t = f"toma/_ajo_{e.replace('_ajo_', '')}_s.json"; json.dump(d, open(f"{A}/{t}", "w", encoding="utf8"))
    if os.environ.get("SOLO"): print(t); continue
    r = subprocess.run([sys.executable, "-X", "utf8", "nucleo/atlas3d/hueco_cielo.py", f"videos/novela_vancleef/{t}", "--cada", cada or "1.5", "--hoja", f"videos/novela_vancleef/previews/cielo/{e.replace('_ajo_', '')}_cala.jpg"], cwd=A + "/../..", capture_output=True, text=True, encoding="utf8", errors="replace"); o = r.stdout + r.stderr[-600:]
    open(f"{A}/previews/cielo/{e.replace('_ajo_', '')}_cala.txt", "w", encoding="utf8").write(o); print(e, o.strip().splitlines()[-1], flush=True); os.remove(f"{A}/{t}")
