# -*- coding: utf-8 -*-
"""Pistas de música y efectos de una pieza del curso. 27-dic-2026, Ajolote.

  python nucleo/curso2d/suena.py <video> [--seco]     → audio/musica.wav y audio/sfx.wav (luego: python fab.py <video> mezcla)

Lee videos/<video>/sonidos.py, que define:
  MUSICA = dict(id="<id de la biblioteca>", desde=12.0, entra=.4, sale=1.6)      (o archivo="ruta")
  GEN = {"rasga": ("Prompt en inglés para ElevenLabs", segundos, variantes), …}   lo que falte se genera y queda en sfx/
  BIB = {"viento": "<id de sfx_biblioteca>"}                                      efectos ya pagados
  def eventos(P, T0, T1, total): return [(t, "rasga", dB[, dict(vel=1, dur=None, pan=0, desde=0, entra=.004, sale=.05)]), …]
P(clave, palabra, n=1) = segundo en que empieza esa palabra (las mismas anclas que escena.js). def huecos(P, T0, T1, total): return [(a, b, dB)]   (opcional: la música baja ahí)
Pico de cada efecto normalizado a 0 dB.
"""
import glob, json, os, subprocess, sys, unicodedata, re
import numpy as np, soundfile as sf
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); SR = 48000
FF = r"C:\ffmpeg\bin\ffmpeg.exe"; sys.stdout.reconfigure(encoding="utf-8")
v, seco = sys.argv[1], "--seco" in sys.argv
car = os.path.join(RAIZ, "videos", v); os.chdir(car); sys.path.insert(0, car); sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import sonidos as S
TL = json.load(open("timeline.json", encoding="utf-8")); FR = {f["key"]: f for e in TL["escenas"] for f in e["frases"]}; TOT = TL["total"]
norm = lambda s: re.sub("[^a-z0-9]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower()) if not unicodedata.combining(c)))

def P(clave, palabra, n=1, fin=False):
    k = 0
    for w in FR[clave]["words"]:
        if norm(w["w"]).startswith(norm(palabra)):
            k += 1
            if k == n: return w["e" if fin else "s"]
    raise SystemExit(f"«{palabra}» ({n}) no está en {clave}")

def lee(ruta, vel=1.0):
    r = subprocess.run([FF, "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "2", "-ar", str(int(SR / vel)), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()

def fuentes():
    os.makedirs("sfx", exist_ok=True); gasto = 0
    for n, (prompt, seg, var) in getattr(S, "GEN", {}).items():
        for i in range(1, var + 1):
            r = f"sfx/{n}_{i}.mp3"
            if os.path.exists(r): continue
            print("  generar", r, seg, "s"); 
            if seco: continue
            import types; sys.modules.setdefault("config", types.SimpleNamespace(VOZ=dict(motor="elevenlabs", voice_id="x", modelo="eleven_v4_turbo", por_cuenta={4: "x"})))
            import tts_eleven as E
            q = E.post("sound-generation", timeout=180, json=dict(text=prompt, duration_seconds=max(.5, seg), prompt_influence=.5))
            if q.status_code != 200: raise SystemExit(f"ElevenLabs {q.status_code}: {q.text[:300]}")
            open(r, "wb").write(q.content); gasto += int(q.headers.get("character-cost") or 0)
    if gasto: print("créditos de efectos:", gasto)

fuentes()
N = int(TOT * SR) + 1; mus = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32)
ev = S.eventos(P, lambda c: FR[c]["t0"], lambda c: FR[c]["t1"], TOT); cta, mem = {}, {}
if "--cuenta" in sys.argv: print(f"{len(ev)} efectos"); sys.exit()
for e in sorted(ev, key=lambda e: e[0]):
    t, n, db = e[:3]; o = e[3] if len(e) > 3 else {}
    rutas = [rf"C:\FabricaPesados\sfx_biblioteca\{S.BIB[n]}.mp3"] if n in getattr(S, "BIB", {}) else sorted(glob.glob(f"sfx/{n}_*.mp3") + glob.glob(f"sfx/{n}.*"))
    if not rutas:
        if seco: continue
        raise SystemExit(f"no hay archivo para «{n}»")
    r = rutas[cta.get(n, 0) % len(rutas)]; cta[n] = cta.get(n, 0) + 1; k = (r, o.get("vel", 1))
    if k not in mem:
        x = lee(*k); m = np.abs(x).max(axis=1); i0 = int(np.argmax(m > m.max() * .06)); mem[k] = x[max(0, i0 - 96):] / (m.max() + 1e-9)   # quita el silencio de entrada: cae exacto en su palabra
    x = mem[k][int(o.get("desde", 0) * SR):].copy()
    if o.get("dur"): x = x[:int(o["dur"] * SR)]
    a, b = int(o.get("entra", .004) * SR), int(o.get("sale", .05) * SR); a, b = min(a, len(x)), min(b, len(x))
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    p = o.get("pan", 0); x *= 10 ** (db / 20) * np.array([min(1, 1 - p), min(1, 1 + p)], np.float32); i = int(t * SR)
    if i < 0: x, i = x[-i:], 0
    x = x[:max(0, N - i)]; fx[i:i + len(x)] += x
M = S.MUSICA; x = lee(M.get("archivo") or rf"C:\FabricaPesados\musica_biblioteca\{M['id']}.mp3")[int(M.get("desde", 0) * SR):][:N]
if len(x) < N - SR: print(f"OJO: la música acaba en {len(x) / SR:.1f} s y la pieza dura {TOT:.1f}")
mus[:len(x)] = x; a, b = int(M.get("entra", .3) * SR), int(M.get("sale", 1.6) * SR); mus[:a] *= np.linspace(0, 1, a)[:, None]; mus[-b:] *= np.linspace(1, 0, b)[:, None] ** 1.5
for h0, h1, db in (S.huecos(P, lambda c: FR[c]["t0"], lambda c: FR[c]["t1"], TOT) if hasattr(S, "huecos") else []):   # tramos donde la música baja (suena otro video)
    t = np.arange(N) / SR; k = np.clip(np.minimum((t - h0) / .18, (h1 - t) / .25), 0, 1); mus *= (10 ** (db * k / 20))[:, None].astype(np.float32)
os.makedirs("audio", exist_ok=True); sf.write("audio/musica.wav", mus, SR, subtype="FLOAT"); sf.write("audio/sfx.wav", fx, SR, subtype="FLOAT")
print(f"{len(ev)} efectos ({len(cta)} distintos), {TOT:.1f} s")
