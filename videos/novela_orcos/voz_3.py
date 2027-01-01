# -*- coding: utf-8 -*-
"""Voces definitivas de la escena 3. Thralldos y Viejosabio platican en UNA sola toma (modo diálogo, cuenta 4); Curita y el orco de la fila se cortan de su muestra (oye_resto.py).
python voz_3.py graba <semilla…> → audio/eleven/d3_<s>.mp3 y .json · python voz_3.py corta <semilla> → audio/guia/{t1,c1,o1,v1,t2,v2,v3}.wav y dur.json"""
import base64, json, os, sys, requests, concurrent.futures as cf
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "C:/FabricaAnimaciones/nucleo"); os.chdir("C:/FabricaAnimaciones"); import tts_eleven as E; os.chdir(A)
W = json.load(open("voces.json", encoding="utf-8")); R_, V_ = W["roko"]["voice_id"], W["viejo"]["voice_id"]
D = [("t1", R_, "[out of breath, eager] ¿Es la fila del jabalí?"), ("v1", V_, "[nostalgic sigh] Antes hacíamos fila dos días."), ("t2", R_, "[curious] ¿Y valía la pena?"), ("v2", V_, "[thinks for a moment, deadpan] No."), ("v3", V_, "[warm, nostalgic] Eran buenos tiempos.")]
def graba(s):
    r = requests.post(f"{E.URL}/text-to-dialogue/with-timestamps?output_format=mp3_44100_128", headers={"xi-api-key": dict(E.cuentas())[4]}, timeout=170, json=dict(model_id="eleven_v4", language_code="es", seed=s, inputs=[dict(text=t, voice_id=v) for _, v, t in D]))
    if r.status_code != 200: return s, r.status_code, r.text[:300]
    j = r.json(); open(f"audio/eleven/d3_{s}.mp3", "wb").write(base64.b64decode(j.pop("audio_base64"))); json.dump(j, open(f"audio/eleven/d3_{s}.json", "w")); return s, r.headers.get("character-cost"), [(x["dialogue_input_index"], round(x["start_time_seconds"], 2), round(x["end_time_seconds"], 2)) for x in j.get("voice_segments", [])]
if __name__ == "__main__" and sys.argv[1] == "graba":
    with cf.ThreadPoolExecutor(3) as ex: [print(*x, flush=True) for x in ex.map(graba, map(int, sys.argv[2:]))]
import numpy as np, soundfile as sf, scipy.signal as S, subprocess
R = 48000; TOPE = dict(t1=1.22, c1=1.62, o1=1.05, v1=2.45, t2=1.38, v2=.6, v3=1.55)     # segundos que da cada plano
FUENTE = dict(c1=("audio/diseno/curita_1.mp3", 0, 2.1), o1=("audio/diseno/fila_2.mp3", 2.6, 3.7))
CORTE = {'33': dict(t1=(.70, 1.98), v1=(3.48, 6.06), t2=(6.45, 7.80), v2=(8.28, 8.86), v3=(9.76, 11.33))}     # sin el jadeo ni el suspiro: esos son sonidos del juego
def carga(f): a, r = sf.read(f); a = a if a.ndim == 1 else a.mean(1); return S.resample_poly(a, 160, 147) if r == 44100 else a
def recorta(x, m=.09):
    "sin aire al inicio ni al final; las pausas de adentro, máximo m"
    h = R // 100; n = len(x) // h; e = np.array([np.sqrt((x[i * h:(i + 1) * h] ** 2).mean()) for i in range(n)]); v = e > .035 * e.max(); i, j = np.argmax(v), n - np.argmax(v[::-1]); o, c = [], 0
    for q in range(max(0, i - 1), min(n, j + 4)): c = 0 if v[q] else c + 1; c <= m * 100 and o.append(x[q * h:(q + 1) * h])
    return np.concatenate(o)
def aprisa(x, k):
    if k <= 1.005: return x
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-af", f"atempo={k:.4f}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True); return np.frombuffer(r.stdout, np.float32).astype(float)
def trozos(s):
    a = carga(f"audio/eleven/d3_{s}.mp3")
    if s in CORTE: return {k: recorta(a[int(u * R):int(v * R)]) for k, (u, v) in CORTE[s].items()}
    g = json.load(open(f"audio/eleven/d3_{s}.json"))["voice_segments"]; return {D[v["dialogue_input_index"]][0]: recorta(a[int(v["start_time_seconds"] * R):int(v["end_time_seconds"] * R)]) for v in g}
if __name__ == "__main__" and sys.argv[1] == "mide": [print(s, {k: (round(len(x) / R, 2), TOPE[k]) for k, x in trozos(s).items()}) for s in sys.argv[2:]]; print({k: round(len(recorta(carga(f)[int(a * R):int(b * R)])) / R, 2) for k, (f, a, b) in FUENTE.items()})
if __name__ == "__main__" and sys.argv[1] == "corta":
    X = trozos(sys.argv[2]); X.update({k: recorta(carga(f)[int(a * R):int(b * R)]) for k, (f, a, b) in FUENTE.items()}); U = {}
    os.makedirs("audio/guia/_edge3", exist_ok=True); [os.path.exists(f"audio/guia/_edge3/{k}.wav") or os.replace(f"audio/guia/{k}.wav", f"audio/guia/_edge3/{k}.wav") for k in TOPE if os.path.exists(f"audio/guia/{k}.wav")]
    for k, x in X.items():
        v = max(1, len(x) / R / TOPE[k]); x = aprisa(x, v); n = R // 100; x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-3 * n:] *= np.linspace(1, 0, 3 * n); x = x / np.abs(x).max() * .9; U[k] = round(len(x) / R, 2); sf.write(f"audio/guia/{k}.wav", np.stack([x, x], 1), R, subtype="PCM_16"); print(k, U[k], "acelerada ×%.2f" % v, "" if v < 1.16 else "← MUCHO")
    json.dump(U, open("audio/guia/dur.json", "w"))
