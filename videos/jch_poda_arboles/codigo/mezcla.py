"""Mezcla propia del reel: voz + música (bajo la voz) + SFX amarrados a las palabras.
python codigo/mezcla.py  → audio/mezcla.wav (48 kHz estéreo)"""
import json, subprocess, unicodedata
from pathlib import Path
import numpy as np

V = Path(__file__).resolve().parent.parent
SR = 48000
TI = json.loads((V / "codigo/tiempos.json").read_text(encoding="utf-8"))
DUR = TI["dur"]
N = int(DUR * SR) + SR


def leer(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def media(x, k):
    c = np.cumsum(np.concatenate([[0.0], x]))
    y = (c[k:] - c[:-k]) / k
    return np.pad(y, (k // 2, len(x) - len(y) - k // 2), mode="edge")


def norm(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


def w(k, pal, n=0):
    c = 0
    for p, s, e in TI["frases"][k]["palabras"]:
        if norm(p) == norm(pal):
            if c == n:
                return s
            c += 1
    raise KeyError((k, pal))


ES = TI["escenas"]
ini = lambda k: ES[k][0]
ter = lambda k: ES[k][1]
db = lambda d: 10 ** (d / 20)

voz = leer(V / "audio/voz_reel.wav")
mus = leer(V / "audio/musica.wav")
out = np.zeros((N, 2), np.float32)
out[:len(voz)] += voz[:N]

# --- envolvente de la voz (para el ducking)
env = np.abs(voz).max(1)
k = int(0.25 * SR)
env = media(env, k)
habla = np.clip(env / 0.02, 0, 1)
habla = np.pad(habla, (0, max(0, N - len(habla))))[:N]
# suavizar subidas/bajadas
k2 = int(0.35 * SR)
habla = media(habla, k2)

t = np.arange(N) / SR
base = np.full(N, -19.0)
# tramo duro (desmoche/herida): la música baja
base[(t > ini("desmoche") - 0.3) & (t < ter("herida"))] = -26.0
base[(t > ini("rebrote")) & (t < ter("hambre"))] = -23.0
base[(t > ini("bien") - 0.3) & (t < ter("bien"))] = -25.0  # «la poda» se perdía bajo la música (Whisper: «pora»)
g_mus = db(base - 9.0 * habla)
# entrada y salida
g_mus *= np.clip(t / 0.6, 0, 1) * np.clip((DUR + 1.2 - t) / 2.0, 0, 1)
m = np.zeros((N, 2), np.float32)
m[:min(N, len(mus))] = mus[:N]
out += m * g_mus[:, None].astype(np.float32)

# --- SFX
cache = {}


def sfx(nombre, t0, gdb, fade_in=0.0, fade_out=0.15, dur=None):
    if nombre not in cache:
        cache[nombre] = leer(V / "sfx" / f"{nombre}.mp3")
    s = cache[nombre].copy()
    if dur:
        s = s[:int(dur * SR)]
    n = len(s)
    if fade_in:
        s[:int(fade_in * SR)] *= np.linspace(0, 1, int(fade_in * SR))[:, None]
    fo = min(n, int(fade_out * SR))
    if fo:
        s[n - fo:] *= np.linspace(1, 0, fo)[:, None]
    i = int(t0 * SR)
    j = min(N, i + n)
    out[i:j] += s[:j - i] * db(gdb)


# gancho: el valle y la calle pelona
sfx("calle", w("gancho_0", "arboles") - 0.6, -24, fade_in=0.8, fade_out=1.0, dur=ini("majagua") - w("gancho_0", "arboles") + 0.8)
sfx("pop_1", 0.3, -18)
sfx("rebobinar", ini("majagua") - 0.05, -14)
sfx("atardecer", ini("majagua") + 0.6, -27, fade_in=1.0, fade_out=1.2, dur=7.0)
# desmoche: motosierra y ramas en cada corte (dejan / sin / una / sola)
cortes = [w("desmoche_0", "dejan"), w("desmoche_0", "sin"), w("desmoche_0", "una"), w("desmoche_0", "sola")]
sfx("motosierra_1", cortes[0] - 0.55, -17, fade_in=0.1)
sfx("motosierra_2", cortes[2] - 0.5, -18, fade_in=0.1)
for i, c in enumerate(cortes):
    sfx(f"crujido_{i % 2 + 1}", c - 0.05, -16)
    sfx(f"cae_rama_{i % 2 + 1}", c + 0.35, -17 - i)
# herida: hongos que brotan
sfx("hongos", w("herida_1", "hongos"), -16)
# rebrote: brotes en cámara rápida, viento y el chupón que se troncha
sfx("brotar", ini("rebrote"), -20, fade_in=0.2)
sfx("viento", w("rebrote_1", "el") - 0.3, -19, fade_in=0.4, fade_out=0.6)
sfx("chasquido", w("rebrote_1", "peligroso") + 0.1, -14)
# hambre: los años pasan
sfx("tictac", w("hambre_1", "ano") - 0.05, -21, fade_in=0.2, fade_out=0.4, dur=w("hambre_1", "anos") - w("hambre_1", "ano") + 0.4)
# cables: zumbido cuando la voz dice que sí tocan los cables
sfx("zumbido", w("cables_0", "tocan") - 0.3, -22, fade_in=0.3, fade_out=0.6)
# sombra: calor y chicharras cuando se quita el árbol
sfx("chicharras", w("sombra_0", "donde") - 0.1, -24, fade_in=0.6, fade_out=1.0, dur=w("sombra_0", "nota") - w("sombra_0", "donde") + 1.0)
# ley: sellos y monedas
sfx("sello_1", w("ley_0", "excesiva") - 0.05, -15)
sfx("sello_2", w("ley_1", "permiso") + 0.15, -15)
sfx("sello_1", w("ley_1", "dictamen") + 0.2, -15)
sfx("monedas", w("ley_1", "multa") + 0.05, -19)
for i in range(3):
    sfx(f"pop_{i + 1}", w("ley_1", "cada") + i * 0.2, -20)
sfx("sello_2", w("ley_1", "tambien") - 0.1, -14)
# bien: podar mal (motosierra breve) y el podador con su serrucho
sfx("motosierra_2", w("bien_0", "estoy", 1) - 0.1, -24, fade_in=0.1, fade_out=0.4, dur=1.4)
for j in range(3):
    sfx("serrucho", w("bien_0", "quitar") + 0.35 + j * 0.45 - 0.5, -21 - j, dur=0.9)
# cierre: atardecer en el pueblo
sfx("atardecer", ini("cierre") - 0.5, -24, fade_in=0.8, fade_out=1.5)

# --- limitador simple
pico = np.abs(out).max()
lim = db(-1.0)
if pico > lim:
    out *= lim / pico
out = out[:int((DUR + 0.3) * SR)]
pcm = (np.clip(out, -1, 1) * 32767).astype("<i2")
import wave
with wave.open(str(V / "audio/mezcla.wav"), "wb") as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
print(f"audio/mezcla.wav  {len(out) / SR:.2f} s  pico antes {20 * np.log10(pico):.1f} dBFS")
