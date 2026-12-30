"""Voces guía gratis de la escena 3 (Edge, una por personaje, sin acento mexicano), bajadas como cinta. python voz_guia3.py → audio/guia/{t1,c1,o1,v1,t2,v2,v3}.wav y dur.json. Las definitivas: voces.json"""
import asyncio, json, numpy as np, soundfile as sf, scipy.signal as S, edge_tts
R = 48000; O = "audio/guia/"; A, P, B, C = "es-US-AlonsoNeural", "es-US-PalomaNeural", "es-PE-AlexNeural", "es-CO-GonzaloNeural"   # frase, voz, ritmo, tono, cinta (menos = más grave), tope en segundos
L = dict(t1=("¿Es la fila del jabalí?", A, "+36%", "+6Hz", .80, 1.22), c1=("Sí. Va después del trol.", P, "+22%", "-8Hz", .97, 1.55), o1=("¡Siguiente!", C, "+6%", "+18Hz", .74, 1.0), v1=("Antes hacíamos fila dos días.", B, "+28%", "-10Hz", .84, 1.82), t2=("¿Y valía la pena?", A, "+14%", "+4Hz", .78, 1.2), v2=("No.", B, "-6%", "-12Hz", .82, .6), v3=("Eran buenos tiempos.", B, "+14%", "-10Hz", .84, 1.35))
async def di(k, a="+0%"): t, v, r, p, *_ = L[k]; await edge_tts.Communicate(t, v, rate=r, pitch=p).save(f"{O}_{k}.mp3")
async def todo(): await asyncio.gather(*[di(k) for k in L])
def aprieta(x, m=.12):
    "las pausas de adentro no pasan de m segundos"
    h = R // 100; q = [np.abs(x[i:i + h]).max() < .02 * np.abs(x).max() for i in range(0, len(x), h)]; o, c = [], 0
    for i, v in enumerate(q): c = c + 1 if v else 0; c <= m * 100 and o.append(x[i * h:(i + 1) * h])
    return np.concatenate(o)
asyncio.run(todo()); D = {}
for k, (*_, z, tope) in L.items():
    a, r = sf.read(f"{O}_{k}.mp3"); a = a if a.ndim == 1 else a.mean(1); a = S.resample_poly(a, round(R / z / 100), round(r / 100)); e = np.abs(a) > .015 * np.abs(a).max(); i, j = np.argmax(e), len(e) - np.argmax(e[::-1]); x = a[max(0, i - R // 100):j + R // 25].copy(); x = aprieta(x); n = R // 50; x[-n:] *= np.linspace(1, 0, n)
    s = lambda *f: S.sosfilt(S.butter(*f, fs=R, output="sos"), x); x = s(2, 60, "high"); x = x + .3 * s(2, 220, "low") + .3 * s(2, 2600, "high"); x /= np.abs(x).max(); x = np.tanh(1.5 * x) / np.tanh(1.5) * .9
    D[k] = round(len(x) / R, 2); sf.write(f"{O}{k}.wav", np.stack([x, x], 1), R, subtype="PCM_16"); print(k, D[k], "tope", tope, "" if D[k] <= tope else "LARGA")
json.dump(D, open(O + "dur.json", "w"))
