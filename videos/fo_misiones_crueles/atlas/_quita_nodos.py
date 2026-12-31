"""_quita_nodos.py <glb> nodo… : vacía esos nodos (sin su malla). `oculta` de atlas.js no alcanza a las piezas de VARIOS materiales: three.js nombra sus mallas <malla>_1, _2 y pierde el número del nodo."""
import json, os, struct, sys
f = sys.argv[1]; Q = set(sys.argv[2:]); b = open(f, "rb").read(); n = struct.unpack("<I", b[12:16])[0]; J = json.loads(b[20:20 + n]); k = 0
for d in J["nodes"]:
    if d.get("name") in Q and "mesh" in d: del d["mesh"]; k += 1
j = json.dumps(J, separators=(",", ":"), ensure_ascii=False).encode(); j += b" " * (-len(j) % 4); r = b[20 + n:]
open(f + ".tmp", "wb").write(b[:8] + struct.pack("<I", 20 + len(j) + len(r)) + struct.pack("<I", len(j)) + b"JSON" + j + r); os.replace(f + ".tmp", f); print(os.path.basename(f), k, "nodos vaciados")
