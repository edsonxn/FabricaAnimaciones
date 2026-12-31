# -*- coding: utf-8 -*-
"""timeline PROVISIONAL mientras no haya ../timeline.json: palabras reales de voz/palabras.json donde ya estén; lo demás a 2.35 palabras/s."""
import json, os, re, sys
V = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, V)
import guion as G
p_ = os.path.join(V, "voz", "palabras.json"); P = json.load(open(p_, encoding="utf-8")) if os.path.exists(p_) else {}
import glob, wave
def real(k):
    for f in sorted(glob.glob(os.path.join(V, "voz", "**", k + "*.wav"), recursive=True)):
        if "_v1" in f: continue
        try:
            with wave.open(f) as w: return w.getnframes() / w.getframerate()
        except Exception:
            import soundfile as sf; return sf.info(f).duration
t = 0; esc = []; HUECO = .35; est = 0
for e in G.ESCENAS:
    fr = []; t += e.get("pre", 1.0)
    for i, x in enumerate(e["frases"]):
        k = f"{e['id']}_{i}"; s = re.sub(r"\[[^\]]*\]", "", x if isinstance(x, str) else x[0]).strip(); ws = s.split(); p = P.get(k)
        if p and [w["w"] for w in p["words"]] == ws:
            d = p["dur"]; W = [dict(w=w["w"], s=round(t + w["s"], 3), e=round(t + w["e"], 3)) for w in p["words"]]
        else:
            est += 1; d = real(k) or len(ws) / 2.35; pe = [len(w) + 2 + (5 if w[-1] in ".?!:" else 2 if w[-1] == "," else 0) for w in ws]; q = sum(pe); a = t; W = []
            for w, z in zip(ws, pe):
                b = a + d * z / q; W.append(dict(w=w, s=round(a, 3), e=round(a + d * (len(w) + 2) / q, 3))); a = b
        fr.append(dict(key=k, texto=s, t0=round(t, 3), t1=round(t + d, 3), words=W)); t += d + HUECO
    esc.append(dict(id=e["id"], frases=fr)); t -= HUECO
json.dump(dict(escenas=esc, dur=t), open(os.path.join(V, "atlas", "_tl_prov.json"), "w", encoding="utf-8"), ensure_ascii=False)
print("total", round(t, 1), "estimadas", est)
for e in esc[:6]:
    for f in e["frases"]: print(f["key"], f["t0"], round(f["t1"] - f["t0"], 1), f["texto"][:60])
