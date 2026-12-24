"""voz_por_toma.md: qué dice la voz en cada segundo LOCAL de cada toma (para el revisor aparte)"""
import json, os
A = os.path.dirname(os.path.abspath(__file__)); T = json.load(open(A + "/../timeline.json", encoding="utf8"))
L = json.load(open(A + "/tomas/_lista.json", encoding="utf8")); V = json.load(open(A + "/tomas/_ventanas.json", encoding="utf8")); fr = []
def busca(o):
    if isinstance(o, dict): fr.append(o) if "words" in o else [busca(v) for v in o.values()]
    elif isinstance(o, list): [busca(v) for v in o]
busca(T); s = "# Voz por toma (segundos locales de la toma)\n"
for n, (g0, g1) in L.items():
    s += f"\n## {n} · global {g0:.1f}-{g1:.1f} s\n"
    for a, b, *_ in V.get(n, []): s += f"(de {a-g0:.1f} a {b-g0:.1f} s se verá un CLIP REAL del juego encima: lo de la toma en ese hueco no cuenta)\n"
    w = [x for f in fr for x in f["words"] if g0 <= x["s"] < g1]
    for i in range(0, len(w), 7): s += f"- {w[i]['s']-g0:.1f} s: {' '.join(x['w'] for x in w[i:i+7])}\n"
open(A + "/rev/voz_por_toma.md", "w", encoding="utf8").write(s); print(len(s))
