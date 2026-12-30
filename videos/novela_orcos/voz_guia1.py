"""Voz guía de Thralldos (gratis): voz neuronal de Edge por pedazos, dicha más rápido y luego bajada como cinta (tono y garganta juntos: sin rastro de robot).
python voz_guia1.py [voz] [carpeta] → g1-g5.wav y dur1.json («ley» = cuándo entra «será leyenda»). La definitiva es NLM Thralldos de ElevenLabs (voces.json), cuando Edson diga."""
import asyncio, sys, os, json, numpy as np, soundfile as sf, scipy.signal as S, edge_tts
V = sys.argv[1] if len(sys.argv) > 1 else "es-US-AlonsoNeural"; OUT = sys.argv[2] if len(sys.argv) > 2 else "audio/guia"; os.makedirs(OUT, exist_ok=True); R = 48000; Z = .77
L = {"g1": [("¡Soy un guerrero…", "+14%", "-4Hz", .05), ("de la Horda!", "+0%", "+16Hz", 0)], "g2": [("¡Y mi nombre…", "+12%", "+0Hz", .08), ("será leyenda!", "-2%", "+22Hz", 0)], "g3": [("Dos.", "+0%", "-12Hz", 0)], "g4": [("Tres.", "+0%", "-14Hz", 0)]}
async def di(t, r, p, f): await edge_tts.Communicate(t, V, rate=r, pitch=p).save(f)
async def todo(): await asyncio.gather(*[di(t, r, p, f"{OUT}/_{k}_{i}.mp3") for k, q in L.items() for i, (t, r, p, _) in enumerate(q)])
asyncio.run(todo()); D = {}
def recorta(a): e = np.abs(a) > .015 * np.abs(a).max(); i, j = np.argmax(e), len(e) - np.argmax(e[::-1]); a = a[max(0, i - R // 100):j + R // 25].copy(); n = R // 50; a[-n:] *= np.linspace(1, 0, n); return a
for k, q in L.items():
    o = []
    for i, (*_, pausa) in enumerate(q):
        a, r = sf.read(f"{OUT}/_{k}_{i}.mp3"); a = a if a.ndim == 1 else a.mean(1); a = recorta(S.resample_poly(a, round(R / Z / 100), round(r / 100))); i and D.update({"ley" if k == "g2" else "hor": round(sum(map(len, o)) / R, 2)}); o += [a / np.abs(a).max(), np.zeros(int(pausa * R))]
    x = np.concatenate(o); s = lambda *f: S.sosfilt(S.butter(*f, fs=R, output="sos"), x); x = s(2, 60, "high"); x = x + .45 * s(2, 220, "low") + .35 * s(2, 2600, "high"); x /= np.abs(x).max(); x = np.tanh(1.7 * x) / np.tanh(1.7) * .9   # pecho, dientes y tantita saturación
    [sf.write(f"{OUT}/{n}.wav", np.stack([x, x], 1), R, subtype="PCM_16") for n in ((k, "g5") if k == "g1" else (k,))]; D[k] = round(len(x) / R, 2)
json.dump(D, open(f"{OUT}/dur1.json", "w")); print(V, D)
