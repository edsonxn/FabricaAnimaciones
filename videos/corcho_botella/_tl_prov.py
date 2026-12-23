"""Línea de tiempo PROVISIONAL (duraciones reales de los wav + palabras repartidas por letras) para pintar mientras la voz espera la GPU.
La buena la escribe `fab.py corcho_botella tiempo`; esta nunca se usa para renderizar."""
import json, re, wave, guion
import numpy as np
t = 0.0; E = []
for e in guion.ESCENAS:
    t0 = t; t += e.get("pre", 0.3) + 0.25; F = []
    for i, f in enumerate(e["frases"]):
        w = wave.open(f"voz/cands/{e['id']}_{i}_s1.wav"); d = w.getnframes() / w.getframerate()
        toks = re.findall(r"\[short pause\]|[^\s]+", f); pes = [9 if x[0] == "[" else len(x) + 2 + 5 * (x[-1] in ".:?,") for x in toks]
        esc = (d - 0.15) / sum(pes); q = t; ws = []
        for x, p in zip(toks, pes):
            if x[0] != "[": ws.append(dict(w=x, s=round(q, 3), e=round(q + (len(x) + 2) * esc, 3)))
            q += p * esc
        F.append(dict(key=f"{e['id']}_{i}", texto=re.sub(r"\[.*?\] ?", "", f), t0=round(t, 3), t1=round(t + d, 3), words=ws)); t += d + guion.GAP
    t += e.get("post", 0.35)
    E.append(dict(id=e["id"], pre=0.3, t0=round(t0, 3), t1=round(t, 3), compases=0, frases=F, fin_voz=F[-1]["t1"], beats=0))
json.dump(dict(bpm=88, beat=60 / 88, unidad=4, total=round(t, 3), titulo=guion.TITULO, estilo="documental", escenas=E, transiciones=[["continua", .3]] * 7, provisional=True), open("timeline.json", "w", encoding="utf-8"), ensure_ascii=False)
for e in E: print(e["id"], e["t0"], e["t1"], [f["t0"] for f in e["frases"]])
