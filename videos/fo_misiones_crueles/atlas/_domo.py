"""_domo.py: vivo_rex.glb con el domo de VIDRIO y el cerebro a la vista (rev. 31-dic: la textura del skullcap es azul opaca y parecía gorra). El domo va al final de sus hermanos para pintarse sobre el cerebro."""
import json, os, struct
f = "C:/FabricaAnimaciones/videos/_kit_atlas3d/modelos_fo/vivo_rex.glb"; b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n])
for m in J["materials"]:
    p = m["pbrMetallicRoughness"]
    if m["name"].startswith("##SkullCap"): m["alphaMode"] = "BLEND"; m.pop("alphaCutoff", None); p.pop("baseColorTexture", None); p["baseColorFactor"] = [.62, .86, 1.0, .24]; p["roughnessFactor"] = .06; p["metallicFactor"] = .0; m["emissiveFactor"] = [.02, .05, .07]; m["doubleSided"] = False
    if m["name"].startswith("##BrainMesh"): p["roughnessFactor"] = .35; m["emissiveTexture"] = dict(p["baseColorTexture"]); m["emissiveFactor"] = [1.0, .95, .95]
k = next(i for i, d in enumerate(J["nodes"]) if "SkullCap" in d.get("name", "") and "mesh" in d)
for d in J["nodes"]:
    if k in d.get("children", []): d["children"].remove(k); d["children"].append(k)
for s in J["scenes"]:
    if k in s["nodes"]: s["nodes"].remove(k); s["nodes"].append(k)
j = json.dumps(J, separators=(",", ":"), ensure_ascii=False).encode(); j += b" " * (-len(j) % 4); r = b[20 + n:]
open(f + ".tmp", "wb").write(b[:8] + struct.pack("<I", 20 + len(j) + len(r)) + struct.pack("<I", len(j)) + b"JSON" + j + r); os.replace(f + ".tmp", f); print("domo de vidrio")
