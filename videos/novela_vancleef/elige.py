"""Tomas + oido.json → audio/voz/<id>.wav + voz.json (duración, boca a 30 cps) + tiempos.json (inicio de cada línea y escena de la PARTE 1).
La semilla que Whisper entiende mejor; en empate, la de más entonación. PROV=1 = sin esperar a Whisper (tiempos provisionales). Adaptado del capítulo 1."""
import difflib, json, os, re, subprocess, sys, unicodedata
from concurrent.futures import ThreadPoolExecutor
import librosa, numpy as np, soundfile as sf
from scipy.ndimage import gaussian_filter1d
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A); from libreto import E, PARTE1
from voces import USA, CORO
REP = json.load(open(A + "/reparto.json", encoding="utf-8")) if os.path.exists(A + "/reparto.json") else {}   # {quien: {voz, ritmo, tono}, "_fuerza": {linea: semilla}}
O = json.load(open(A + "/oido.json", encoding="utf-8")); F = REP.get("_fuerza", {}); PROV = bool(os.environ.get("PROV")); SR = 48000; os.makedirs(A + "/audio/voz", exist_ok=True)
nor = lambda s: re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", re.sub(r"\[.*?\]", "", s).lower().replace("…", " ")).encode("ascii", "ignore").decode()).split()
pua = lambda a, b: difflib.SequenceMatcher(None, nor(a), nor(b)).ratio()
RG = json.load(open(A + "/rangos.json")) if os.path.exists(A + "/rangos.json") else {}      # lo llena rangos.py (4 procesos)
def rango(p):
    if os.path.basename(p) in RG: return RG[os.path.basename(p)]
    y, sr = librosa.load(p, sr=16000); f0, v, _ = librosa.pyin(y, fmin=60, fmax=480, sr=sr); f0 = f0[v]
    return float(np.subtract(*np.percentile(12 * np.log2(f0 / np.median(f0)), [95, 5]))) if len(f0) > 5 else 0.
def elige(lid, txt, voz):
    c = []
    for s in range(1, 10):
        k = f"{lid}_{voz}_{s}"; p = f"{A}/audio/casting/{k}.mp3"
        if not os.path.exists(p) or (k + ".mp3" not in O and not PROV): continue
        idi, oye = O.get(k + ".mp3", ["es", txt]); c.append((round(pua(txt, oye), 2) if idi in ("es", "gl", "pt") else 0, 0 if PROV else min(14, rango(p)), s, oye, idi, p))
    if not c: raise SystemExit(f"sin toma: {lid} {voz}")
    c.sort(key=lambda x: (x[0], x[1]), reverse=True); return next((x for x in c if x[2] == F.get(lid)), c[0])
def corta(p, r, sal):
    y, _ = librosa.load(p, sr=SR); y, _ = librosa.effects.trim(y, top_db=38); z = librosa.effects.split(y, top_db=36, frame_length=2048, hop_length=256); P = []
    for i, (a, b) in enumerate(z):                      # silencios internos: máximo .55 s
        P.append(y[max(0, a - 1200):min(len(y), b + 2400)])
        if i < len(z) - 1: P.append(np.zeros(int(max(0, min((z[i + 1][0] - b) / SR, .55) * SR - 3600))))
    t = sal[:-4] + "_.wav"; sf.write(t, np.concatenate(P), SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", t, "-af", f"rubberband=tempo={r.get('ritmo', 1)}:pitch={r.get('tono', 1)}:formant=shifted:pitchq=quality,highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,loudnorm=I=-18:TP=-2:LRA=9", "-ar", str(SR), "-ac", "1", sal], check=True); os.remove(t)
def linea(l):
    lid, q, txt = l[:3]; w = f"{A}/audio/voz/{lid}.wav"; ojo = ""
    if q == "todos":
        ys = []
        for i, (_, n) in enumerate(CORO):
            corta(elige(lid, txt, n)[5], {}, f"{A}/audio/voz/{lid}_c{i}.wav"); y, _ = sf.read(f"{A}/audio/voz/{lid}_c{i}.wav"); os.remove(f"{A}/audio/voz/{lid}_c{i}.wav"); ys.append(np.concatenate([np.zeros(int(.03 * i * SR)), y]))
        m = np.zeros(max(map(len, ys)))
        for y in ys: m[:len(y)] += y * .45
        sf.write(w, m / max(1, abs(m).max() / .8), SR)
    else:
        r = REP.get(q, {}); p = elige(lid, txt, r.get("voz", USA[q][0])); corta(p[5], r, w)
        if p[0] < .95: ojo = f"OJO {lid} {q} {p[0]} «{p[3]}» [{p[4]}] · va: {' '.join(nor(txt))}"
    y, _ = sf.read(w); n = int(np.ceil(len(y) / SR * 30)); e = np.array([np.sqrt(np.mean(y[int(i * SR / 30):int((i + 1) * SR / 30) + 1] ** 2) + 1e-12) for i in range(n)]); e /= np.percentile(e, 92)
    return lid, dict(dur=round(len(y) / SR, 3), boca=[round(float(x), 3) for x in np.clip(gaussian_filter1d(np.clip((e - .10) / .8, 0, 1) ** .75, .55), 0, 1)]), ojo
if __name__ == "__main__":
    L = [l for k in PARTE1 for l in E[k]["lineas"]]
    with ThreadPoolExecutor(6) as ex: R = list(ex.map(linea, L))
    V = {i: v for i, v, _ in R}; json.dump(V, open(A + "/voz.json", "w")); print("\n".join(o for *_, o in R if o))
    T, S, t = {}, {}, 0.
    for k in PARTE1:
        ini = t; t += E[k]["entra"]
        for l in E[k]["lineas"]: T[l[0]] = round(t, 2); t += V[l[0]]["dur"] + l[3]
        t = round((t + E[k]["sale"]) * 30) / 30; S[k] = [round(ini, 3), round(t, 3)]; print("%-10s %5.1f s" % (k, t - ini))
    json.dump(dict(provisional=PROV, voz=T, esc=S), open(A + "/tiempos.json", "w"), indent=0); print("total parte 1: %d:%02d sin título ni créditos" % (t // 60, t % 60))
