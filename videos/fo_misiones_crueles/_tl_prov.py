# -*- coding: utf-8 -*-
"""Timeline PROVISIONAL para validar los clips antes de que exista timeline.json: python _tl_prov.py → _tl_prov.json
Duración real de voz/cands/*.wav (sin silencios de los bordes); las palabras se reparten por número de letras."""
import glob, json, os, re, runpy, wave
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G = runpy.run_path("guion.py"); t = 0.3; ES = []; faltan = []
for e in G["ESCENAS"]:
    fr = []
    for i, tx in enumerate(e["frases"]):
        tx = re.sub(r"\[[^\]]*\]\s*", "", tx); c = sorted(glob.glob(f"voz/cands/{e['id']}_{i}_s*.wav"))
        if c:
            w = wave.open(c[-1]); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, w.getnchannels())[:, 0].astype(float)
            r = w.getframerate(); on = np.where(np.abs(a) > 400)[0]; d = (on[-1] - on[0]) / r if len(on) else len(a) / r
        else: d = len(tx) / 15.5; faltan.append(f"{e['id']}_{i}")
        W = tx.split(); pes = [len(x) + 1 + (5 if x[-1] in ".?!:" else 2 if x[-1] == "," else 0) for x in W]; s = sum(pes); x0 = t; ws = []
        for x, p in zip(W, pes):
            ws.append(dict(w=x, s=round(x0, 2), e=round(x0 + p / s * d, 2))); x0 += p / s * d
        fr.append(dict(texto=tx, t0=round(t, 2), t1=round(t + d, 2), words=ws)); t += d + .35
    ES.append(dict(id=e["id"], frases=fr)); t += .4
json.dump(dict(escenas=ES, total=round(t + 1, 2)), open("_tl_prov.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(f"{t:.0f} s, {sum(len(e['frases']) for e in ES)} frases, sin wav: {faltan}")
for e in ES: print(e["id"], " ".join(f"{f['t1'] - f['t0']:.1f}" for f in e["frases"]))
