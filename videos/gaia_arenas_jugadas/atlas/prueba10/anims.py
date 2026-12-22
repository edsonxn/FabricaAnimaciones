# anims.py modelo.glb …: animaciones (con duración) y mallas de un GLB
import json, struct, sys
for p in sys.argv[1:]:
    b = open(p, "rb"); h = b.read(20); j = json.loads(b.read(struct.unpack("<I", h[12:16])[0])); A = j["accessors"]
    print("==", p, "| huesos cabeza:", any("bone_Head" == n.get("name") for n in j["nodes"]))
    print("  anim:", " · ".join(f"{a.get('name')} {max(A[s['input']]['max'][0] for s in a['samplers']):.2f}" for a in j.get("animations", [])))
    print("  mallas:", ", ".join(n["name"] for n in j["nodes"] if "mesh" in n)[:300])
