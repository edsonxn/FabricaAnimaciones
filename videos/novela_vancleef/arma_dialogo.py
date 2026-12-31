"""Pláticas grabadas juntas (dialogo.py) → audio/voz/<id>.wav + voz.json + tiempos.json. Sustituye a elige.py en la parte 1.
python arma_dialogo.py [--publica] → deja todo en audio/voz_n, _voz_n.json y _tiempos_n.json; con --publica pasa a ser lo vigente · toma de cada escena: FIJA (lo que aprobó Edson) o la que mejor se entiende (audio/dialogo/oido.json).
Se corta por palabra (oido_d.py → _w.json), en el punto más callado entre la última de uno y la primera del otro. Pausa: la de la plática; si en el libreto hay acción (nota o pausa ≥ 1 s), la del libreto."""
import difflib, json, os, re, shutil, subprocess, sys, unicodedata
import numpy as np, soundfile as sf
from scipy.ndimage import gaussian_filter1d
A = os.path.dirname(os.path.abspath(__file__)); os.chdir(A); sys.path.insert(0, A); from libreto import E
PARTE1 = [e for e in E if any(f.startswith(e + "_") and f.endswith("_w.json") for f in os.listdir("audio/dialogo"))]; assert PARTE1 == list(E)[:len(PARTE1)], "faltan escenas en medio"      # el capítulo hasta donde haya voces
SR = 48000; FIJA = dict(obra="obra_viva_3", sopa="sopa_1"); CORO = {"b5"}; D = "audio/dialogo/"; os.makedirs("audio/voz_n", exist_ok=True)
J = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", re.sub(r"\[.*?\]", "", s).lower()).encode("ascii", "ignore").decode()); NU = {"1": "uno", "2": "dos", "3": "tres", "40": "cuarenta", "41": "cuarentayuno", "60": "sesenta", "95": "noventaycinco", "96": "noventayseis", "97": "noventaysiete", "98": "noventayocho", "99": "noventaynueve", "100": "cien"}
def reparte(k, L):      # (parecido medio, en qué palabra empieza cada línea): el reparto de palabras que más se parece al libreto
    w = json.load(open(f"{D}{k}_w.json", encoding="utf-8")); P = [NU.get(J(x[0]), J(x[0])) for x in w]; N = len(P); best = {0: (0., [])}
    for l in L:
        o = J(l[2]); sig = {}
        for i, (v, h) in best.items():
            for j in range(i, min(N, i + 2 * len(l[2].split()) + 6) + 1):
                q = v + (j > i) * difflib.SequenceMatcher(None, o, "".join(P[i:j]), autojunk=False).ratio()
                if j not in sig or q > sig[j][0]: sig[j] = (q, h + [i])
        best = sig
    return best[N][0] / len(L), best[N][1], w
CORTE = {}
def toma(e):
    for k in [FIJA[e]] if e in FIJA else [f[:-7] for f in os.listdir(D) if f.startswith(e + "_") and f.endswith("_w.json")]: CORTE[k] = reparte(k, E[e]["lineas"])
    return max((k for k in CORTE if k.startswith(e + "_")), key=lambda k: CORTE[k][0])
nota = lambda k: CORTE[k][0]
def boca(y):
    n = int(np.ceil(len(y) / SR * 30)); e = np.array([np.sqrt(np.mean(y[int(i * SR / 30):int((i + 1) * SR / 30) + 1] ** 2) + 1e-12) for i in range(n)]); e /= np.percentile(e, 92)
    return [round(float(x), 3) for x in np.clip(gaussian_filter1d(np.clip((e - .10) / .8, 0, 1) ** .75, .55), 0, 1)]
def borde(r):      # (primera, última) muestra con voz
    q = np.flatnonzero(r > max(.004, .03 * r.max())); return max(0, q[0] - 1200), min(len(r), q[-1] + 2400)
V, T, S, t, V0 = {}, {}, {}, 0., json.load(open("_voz_porturnos.json"))
for e in PARTE1:
    k = toma(e); w = f"{D}{k}_m.wav"; seg = json.load(open(f"{D}{k}.json")); L = E[e]["lineas"]; assert [s["id"] for s in seg] == [l[0] for l in L], e
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{D}{k}.mp3", "-af", "highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,loudnorm=I=-18:TP=-2:LRA=9", "-ar", str(SR), "-ac", "1", w], check=True)
    y, _ = sf.read(w); r = np.sqrt(np.convolve(y ** 2, np.ones(960) / 960, "same")); c = [0]; ruido = []
    _, H, pal = CORTE[k]
    H = H + [len(pal)]; W = [(pal[a][1], pal[b - 1][2]) if b > a else None for a, b in zip(H, H[1:])]
    for n, x in enumerate(W):      # línea que el oído no captó (un «No.» suelto): lo que suena entre sus vecinas
        if x is None:
            u, v = W[n - 1][1], next((z[0] for z in W[n + 1:] if z), len(y) / SR); u = min(u, v - .3); g = r[int(u * SR):int(v * SR)]; q = np.flatnonzero(g > .35 * g.max()); W[n] = (u + q[0] / SR, u + q[-1] / SR); print("   sin oír:", L[n][0], "entre %.2f y %.2f → %.2f-%.2f" % (u, v, *W[n]))
    for n in range(1, len(L)):
        u, v = sorted((W[n - 1][1], W[n][0])); v = max(v, (pal[H[n]][2] if H[n + 1] > H[n] else v) - .18); i, j = max(c[-1] + 2400, int((u - .08) * SR)), min(len(y) - 1, int((v + .08) * SR)); x = i + int(np.argmin(r[i:j])); c.append(x)
        if r[x] > .02: ruido.append(L[n][0])      # sin silencio entre las dos voces
    c.append(len(y)); B = [borde(r[a:b]) for a, b in zip(c, c[1:])]; ini = t; t += E[e]["entra"]; pausas = []
    for n, l in enumerate(L):
        z = y[c[n]:c[n + 1]]; a, b = B[n]; T[l[0]] = round(t, 3)
        if l[0] in CORO:
            V[l[0]] = V0[l[0]]; d = V0[l[0]]["dur"]
            shutil.copy(f"audio/voz_porturnos/{l[0]}.wav", f"audio/voz_n/{l[0]}.wav")
        else:
            x = z[a:b]; x = x * np.clip(.13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)), .6, 1.7); x = x * min(1, .85 / np.abs(x).max()); d = len(x) / SR; V[l[0]] = dict(dur=round(d, 3), boca=boca(x))
            sf.write(f"audio/voz_n/{l[0]}.wav", x, SR)
        t += d
        if n == len(L) - 1: t += l[3]; continue
        h = l[3] if len(l) > 4 or l[3] >= 1 else min((len(z) - b + B[n + 1][0]) / SR, .6); pausas.append(round(h, 2)); t += h
    t = round((t + E[e]["sale"]) * 30) / 30; S[e] = [round(ini, 3), round(t, 3)]; print(f"{e:10} {k:12} {t - ini:5.1f} s · oído {nota(k):.2f} · encimadas {ruido} · pausas {pausas}")
json.dump(V, open("_voz_n.json", "w")); json.dump(dict(provisional=False, voz=T, esc=S), open("_tiempos_n.json", "w"), indent=0)
print("total %d:%04.1f (antes %.1f s)" % (t // 60, t % 60, json.load(open("_tiempos_porturnos.json"))["esc"]["escolta"][1]))
if "--publica" in sys.argv:
    for i in V: shutil.copy(f"audio/voz_n/{i}.wav", f"audio/voz/{i}.wav")
    shutil.copy("_voz_n.json", "voz.json"); shutil.copy("_tiempos_n.json", "tiempos.json"); print("vigente")
