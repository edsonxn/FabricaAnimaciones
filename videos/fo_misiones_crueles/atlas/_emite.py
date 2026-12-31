"""31-dic (revisor): Jason El Iluminado BRILLA: su piel (cuerpo, manos, cara) se emite a sí misma. Se corre tras rearmarlo con personas.py."""
import json, struct
from _pose import K
f = K + "/vivo_jason.glb"; b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); R = b[20 + n:]
for m in J["materials"]:
    p = m.get("pbrMetallicRoughness", {}); t = p.get("baseColorTexture")
    if not t: continue
    im = J["images"][J["textures"][t["index"]].get("source", 0)].get("name", "").lower(); print(m["name"], im)
    if any(s in im for s in ("jasonbright", "jason_")): m["emissiveTexture"] = {"index": t["index"]}; m["emissiveFactor"] = [.34, .42, .22]; print("  brilla")
j = json.dumps(J, separators=(",", ":")).encode(); j += b" " * (-len(j) % 4); open(f, "wb").write(struct.pack("<4sII", b"glTF", 2, 20 + len(j) + len(R)) + struct.pack("<I4s", len(j), b"JSON") + j + R)
