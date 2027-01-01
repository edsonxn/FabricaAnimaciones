"""Corta por línea los papeles de Tomasgarcia, Curita, Miomio, Sinsueño y la fila → audio/lineas/<rol>_<n>.wav y dur_resto.json (corte en el punto más callado entre palabras)"""
import json, re; import numpy as np, soundfile as sf, scipy.signal as S; T = open("voz_resto.py", encoding="utf-8").read(); V = eval("{" + T.split("V = {", 1)[1].split("\n}\n" if "\n}\n" in T else "\ndef haz", 1)[0].rstrip().rstrip("}") + "}")
TOMA = dict(tomas=1, curita=1, mio=1, sinsu=1, fila=2); SR = 48000; n = SR // 100; U = {}
N = lambda s: re.findall(r"\w+", re.sub(r"\[[^\]]*\]", "", s))
for r, t in TOMA.items():
    a, sr = sf.read(f"audio/diseno/{r}_{t}.mp3"); a = a if a.ndim == 1 else a.mean(1); a = S.resample_poly(a, 160, 147) if sr == 44100 else a
    W = json.load(open(f"audio/diseno/oido_{r}.json", encoding="utf-8"))[str(t)]["w"]; L = V[r][1]; assert len(W) == sum(len(N(x)) for x in L), (r, len(W), sum(len(N(x)) for x in L))
    d = np.array([20 * np.log10(np.sqrt(np.mean(a[i * n:i * n + n] ** 2)) + 1e-9) for i in range(len(a) // n)]); s = np.convolve(d, np.ones(9) / 9, "same"); c = [0]; k = 0
    for x in L[:-1]:
        k += len(N(x)); u, v = int((W[k - 1][1] + W[k - 1][2]) * 50), int(W[k][2] * 100) - 8; c.append(u + int(np.argmin(s[u:max(v, u + 5)])))
    if r == "fila": c[1] = 150 + int(np.argmin(s[150:330]))   # la transcripción puso mal el primer «Siguiente»
    c.append(len(d)); k = 0
    for i, x in enumerate(L):
        q = d[c[i]:c[i + 1]]; on = np.where(q > q.max() - 36)[0]; y = a[(c[i] + max(0, on[0] - 4)) * n:(c[i] + min(len(q), on[-1] + 9)) * n].copy(); vz = q[q > q.max() - 22]; y *= 10 ** ((-20 - 10 * np.log10(np.mean(10 ** (vz / 10)))) / 20); y *= min(1, .89 / np.abs(y).max()); y[:n] *= np.linspace(0, 1, n); y[-3 * n:] *= np.linspace(1, 0, 3 * n)
        m = len(N(x)); sf.write(f"audio/lineas/{r}_{i + 1}.wav", y, SR); U[f"{r}_{i + 1}"] = dict(dur=round(len(y) / SR, 2), texto=x, corte=round(c[i] / 100, 2), hueco_dB=round(float(s[c[i]] - q.max()), 0)); print(r, i + 1, U[f"{r}_{i + 1}"], " ".join(w[0] for w in W[k:k + m])); k += m
json.dump(U, open("audio/lineas/dur_resto.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
