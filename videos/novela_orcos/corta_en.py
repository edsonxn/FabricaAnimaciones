"""Corta por frase la pista en inglés → audio/en/lineas/*.wav y audio/en/guia/*.wav, a la medida del español. python corta_en.py"""
import json, re, difflib, subprocess, unicodedata; import numpy as np, soundfile as sf, scipy.signal as S; from voz_en import D, V
SR = 48000; h = SR // 100; O = json.load(open("audio/en/oido.json", encoding="utf-8")); J = json.load(open("audio/lineas/dur.json", encoding="utf-8")); J.update(json.load(open("audio/lineas/dur_resto.json", encoding="utf-8")))
G1 = json.load(open("audio/guia/dur1.json")); G3 = json.load(open("audio/guia/dur.json")); ES = {**{k: v["dur"] for k, v in J.items()}, **{k: G1[k] for k in ("g1", "g2", "g3", "g4")}, **{k: G3[k] for k in ("t1", "v1", "t2", "v2", "v3", "c1", "o1")}}
NUM = {"1": "one", "2": "two", "3": "three", "okay": "ok"}; N = lambda s: [NUM.get(x, x) for x in re.findall(r"[a-z0-9']+", re.sub(r"\[[^\]]*\]", "", s).lower().replace("’", "'"))]
def lee(f): a, r = sf.read(f); a = a if a.ndim == 1 else a.mean(1); return S.resample_poly(a, 160, 147) if r == 44100 else a
def db(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def limpia(a, piso=34):
    "sin silencio en las orillas; las pausas de adentro, máximo .16 s"
    k = len(a) // h; r = np.array([db(a[i * h:i * h + h]) for i in range(k)]); on = r > r.max() - piso; i, j = np.argmax(on), k - np.argmax(on[::-1]); o = []; c = 0
    for q in range(max(0, i - 3), min(k, j + 8)):
        c = 0 if on[q] or q >= j else c + 1
        if c <= 16: o.append(a[q * h:q * h + h])
    a = np.concatenate(o).copy(); a[:h] *= np.linspace(0, 1, h); a[-3 * h:] *= np.linspace(1, 0, 3 * h); return a
def nivela(a): r = np.array([db(a[i:i + h]) for i in range(0, len(a) - h, h)]); z = r[r > r.max() - 22]; a = a * 10 ** ((-20 - 10 * np.log10(np.mean(10 ** (z / 10)))) / 20); return a * min(1, .89 / np.abs(a).max())
def aprisa(a, k):
    if k <= 1.01: return a
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"rubberband=tempo={k:.3f}:formant=preserved", "-f", "f32le", "-"], input=a.astype("<f4").tobytes(), capture_output=True); return np.frombuffer(r.stdout, "<f4").astype(float)
C = {}     # frase → [(parecido, audio, de dónde, oído)]
for e in D:
    for s in (33, 12):
        b = f"e{e}_{s}"; a = lee(f"audio/en/{b}.mp3"); Z = json.load(open(f"audio/en/{b}.json"))["voice_segments"]
        for i, (k, _, t) in enumerate(D[e]):
            if e == "8": i = (0, 1, 2, 4, 5, 6, 8)[i]      # esa toma se grabó con las dos frases del grito dentro
            g = [z for z in Z if z["dialogue_input_index"] == i]; x, y = g[0]["start_time_seconds"], g[-1]["end_time_seconds"]; w = [q[0] for q in O[b] if x - .12 <= (q[1] + q[2]) / 2 <= y + .12]; C.setdefault(k, []).append((difflib.SequenceMatcher(None, N(t), N(" ".join(w))).ratio(), a[int(x * SR):int(y * SR)], b, " ".join(w), t))
for r, (_, L) in V.items():
    for n in (1, 2, 3):
        b = f"{r}_{n}"; a = lee(f"audio/en/{b}.mp3"); W = O[b]; X = [(z, i) for i, t in enumerate(L) for z in N(t)]; Y = [(z, j) for j, q in enumerate(W) for z in N(q[0])]; M = {}
        for m in difflib.SequenceMatcher(None, [x[0] for x in X], [y[0] for y in Y], autojunk=False).get_matching_blocks():
            for q in range(m.size): M.setdefault(X[m.a + q][1], []).append(Y[m.b + q][1])
        d = np.array([db(a[i * h:i * h + h]) for i in range(len(a) // h)]); s = np.convolve(d, np.ones(15) / 15, "same")
        for i, t in enumerate(L):
            if i not in M: continue
            A = max([max(M[q]) for q in M if q < i], default=None); B = min([min(M[q]) for q in M if q > i], default=None); u0 = int(W[A][2] * 100) - 5 if A is not None else 0; u1 = int(W[min(M[i])][1] * 100) + 5; v0 = int(W[max(M[i])][2] * 100) - 5; v1 = int(W[B][1] * 100) + 5 if B is not None else len(d)
            c0 = u0 + int(np.argmin(s[u0:max(u1, u0 + 3)])) if A is not None else 0; c1 = v0 + int(np.argmin(s[v0:max(v1, v0 + 3)])) if B is not None else len(d); w = [q[0] for q in W if c0 / 100 <= (q[1] + q[2]) / 2 <= c1 / 100]
            C.setdefault(f"{r}_{i + 1}", []).append((difflib.SequenceMatcher(None, N(t), N(" ".join(w))).ratio(), a[c0 * h:c1 * h], b, " ".join(w), t))
C["8_29"] = [(1.0, lee("audio/en/e8b_33.mp3")[int(2.66 * SR):int(3.56 * SR)], "e8b_33", "Horde!", "…Horde!")]      # el segundo grito
ELIGE = json.load(open("audio/en/elige.json")) if __import__("os").path.exists("audio/en/elige.json") else {}     # {frase o papel: toma}
U = {}; rol = lambda k: k.rsplit("_", 1)[0]; TOMA = {}
for r in V: TOMA[r] = ELIGE.get(r) or max((f"{r}_{n}" for n in (1, 2, 3)), key=lambda b: sum(c[0] for i in range(len(V[r][1])) for c in C.get(f"{r}_{i + 1}", []) if c[2] == b))
for k in [k for e in D for k, *_ in D[e]] + [f"{r}_{i + 1}" for r in V for i in range(len(V[r][1]))]:
    L = C.get(k, []); es = ES.get(k, 1.3); r = rol(k)
    if r in V: L = [c for c in L if c[2] == (ELIGE.get(k) or TOMA[r])] or L
    elif k in ELIGE: L = [c for c in L if c[2] == ELIGE[k]]
    if not L: print(k, "SIN TOMA"); continue
    q = sorted(((-c[0], abs(len(limpia(c[1])) / SR - es), i) for i, c in enumerate(L)))[0]; c = L[q[2]]; a = limpia(c[1]); tope = es * 1.08 + .12; f = min(1.16, max(1, len(a) / SR / tope)); a = nivela(aprisa(a, f)); U[k] = dict(de=c[2], dur=round(len(a) / SR, 2), es=es, parecido=round(c[0], 2), prisa=round(f, 2), texto=re.sub(r"\[[^\]]*\]\s*", "", c[4]), oido=c[3]); sf.write(f"audio/en/lineas/{k}.wav", a, SR)
json.dump(U, open("audio/en/dur.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(TOMA)
for k, u in U.items(): print(k, u["de"], u["dur"], "es", u["es"], "x", u["prisa"], "" if u["parecido"] > .99 else f"?? {u['parecido']}", u["oido"], "" if u["dur"] <= u["es"] * 1.08 + .17 else "LARGA")
import shutil
for a, b in [(k, k) for k in ("g1", "g2", "g3", "g4", "t1", "v1", "t2", "v2", "v3")] + [("g1", "g5"), ("curita_1", "c1"), ("fila_1", "o1")]: x, _ = sf.read(f"audio/en/lineas/{a}.wav"); sf.write(f"audio/en/guia/{b}.wav", np.stack([x, x], 1), SR, subtype="PCM_16")
