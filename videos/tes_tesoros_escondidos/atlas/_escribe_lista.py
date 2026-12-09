"""escribe atlas/_lista.json = [{"id","de","a","mp4"}] (tiempos absolutos) con las tomas que tienen mp4 en render/."""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(AQ, "tomas", "_lista.json"), encoding="utf-8"))
out = []
for n, (de, a) in sorted(L.items(), key=lambda x: x[1][0]):
    mp4 = os.path.join(AQ, "render", n + ".mp4")
    if os.path.exists(mp4) and os.path.getsize(mp4) > 5_000_000:
        out.append({"id": n, "de": de, "a": a, "mp4": f"videos/tes_tesoros_escondidos/atlas/render/{n}.mp4"})
json.dump(out, open(os.path.join(AQ, "_lista.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "tomas:", ", ".join(o["id"] for o in out))
