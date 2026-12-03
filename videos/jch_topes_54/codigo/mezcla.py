"""Mezcla propia del reel de los topes (copiada de jch_poda_arboles): voz + música (bajo la voz) + SFX amarrados a las palabras.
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
fin = lambda k: TI["frases"][k]["t1"]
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
base = np.full(N, -20.0)
base[(t > ini("ambulancia") - 0.3) & (t < ter("ambulancia"))] = -24.0   # sirena y monitor mandan
base[(t > ini("peticion") - 0.3) & (t < ter("peticion"))] = -22.0       # la pluma y las firmas se oyen
g_mus = db(base - 9.0 * habla)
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


# gancho: los topes brotan en el mapa (56 entre «hay» y «yo»; un pop cada 4)
tP0, tP1 = w("gancho_0", "hay") + 0.05, w("gancho_0", "yo") - 0.2
for k in range(0, 56, 4):
    sfx(f"pop_{k // 4 % 3 + 1}", tP0 + (tP1 - tP0) * k / 55 + 0.05, -24 - (k % 8) * 0.25)
sfx("pop_1", w("gancho_0", "conte") - 0.1, -19)
# serrucho: frenas, brincas (eje delantero en -40 a «brincas» - 0.12), aceleras
sfx("carretera", ini("serrucho") - 0.4, -30, fade_in=0.5, fade_out=0.8, dur=ter("serrucho") - ini("serrucho") + 0.9)
sfx("frenar", w("serrucho_0", "frenas") - 0.15, -16)
sfx("tope_1", w("serrucho_0", "brincas") - 0.14, -13)
sfx("acelerar", w("serrucho_0", "aceleras") - 0.1, -17, fade_out=0.4)
sfx("pop_2", w("serrucho_0", "cincuenta") - 0.05, -19)
# desgaste: frenada fuerte (balatas) y el golpe en cámara lenta en «golpea»
sfx("frenar", w("desgaste_0", "frenada") - 0.1, -15)
sfx("tope_2", w("desgaste_0", "golpea") - 0.05, -13)
sfx("metal", w("desgaste_0", "golpea") + 0.25, -14)
sfx("metal", w("desgaste_0", "desalinea") - 0.05, -19)
# gasolina: el carro brinca el tope de -175 en «seis»; la gota sale del escape; monedas en los pesos
sfx("tope_3", w("gasolina_0", "seis") - 0.17, -15)
sfx("gota", w("gasolina_0", "seis") + 0.35, -14)
sfx("gota", w("gasolina_0", "mililitros") + 0.1, -17)
sfx("monedas", w("gasolina_0", "siete") - 0.05, -16)
# tiempo: el reloj corre, luego el tráfico; los tambos y el sello de «tirados»
sfx("tictac", w("tiempo_0", "ocho") - 0.1, -19, fade_in=0.2, fade_out=0.4, dur=w("tiempo_0", "topes") - w("tiempo_0", "ocho") + 0.6)
sfx("carretera", w("tiempo_1", "pasan") - 0.5, -24, fade_in=0.6, fade_out=1.0, dur=ter("tiempo") - w("tiempo_1", "pasan") + 1.0)
for i in range(3):
    sfx(f"pop_{i + 1}", w("tiempo_1", "miles") + i * 0.25, -22)
sfx("sello_1", w("tiempo_1", "tirados") - 0.05, -15)
# ambulancia: mini ambulancia en el mapa (sirena lejos), luego en la carretera con el monitor
sfx("sirena", w("ambulancia_0", "trasladan") - 0.1, -27, fade_in=0.4, fade_out=0.8, dur=3.6)
sfx("sirena", fin("ambulancia_0") - 0.2, -21, fade_in=0.5, fade_out=1.0)
sfx("sirena", fin("ambulancia_0") + 4.6, -22, fade_in=0.3, fade_out=1.0, dur=ter("ambulancia") - fin("ambulancia_0") - 4.4)
sfx("monitor", w("ambulancia_1", "paciente") - 0.1, -21, fade_in=0.2, fade_out=0.6, dur=ter("ambulancia") - w("ambulancia_1", "paciente") + 0.3)
sfx("tope_1", w("ambulancia_1", "pierde") + 0.13, -16)
# ley: sellos de la norma, palomitas de la checklist; topes sin pintar y perfiles
sfx("sello_1", w("ley_0", "federal") + 0.05, -15)
sfx("sello_2", w("ley_0", "excepcionales") + 0.15, -15)
for i, p in enumerate(["estudio", "senales", "amarillo"]):
    sfx(f"pop_{i + 1}", w("ley_0", p) - 0.05, -18)
sfx("carretera", w("ley_0", "con") - 0.3, -30, fade_in=0.4, fade_out=0.8, dur=ter("ley") - w("ley_0", "con") + 0.6)
tP = w("ley_1", "pintados") - 0.25
sfx("pop_2", tP, -18); sfx("pop_3", tP + 0.35, -20)
tC, tU = w("ley_1", "cada") - 0.1, w("ley_1", "unos") - 0.1
for k in range(6):
    sfx(f"pop_{k % 3 + 1}", tC + (tU + 0.2 - tC) * (k + 0.5) / 6, -21)
# solución: niños cruzando, los topes que se hunden, cojines que salen, ambulancia que pasa
sfx("ninos", w("solucion_0", "ninos") + 0.3, -24, fade_in=0.6, fade_out=0.8)   # después de «niños»: tapaba «cruzan» (Whisper oía «crucen», 3-dic)
tH = w("solucion_1", "demas") - 0.1
for k in range(3):
    sfx("hundir", tH + k * 0.22 + 0.1, -16 - k)
tCj = w("solucion_1", "reductores")
for k in range(3):
    sfx(f"pop_{k + 1}", tCj + k * 0.2 + 0.1, -19)
sfx("sirena", fin("solucion_0") + 0.2, -23, fade_in=0.6, fade_out=1.0, dur=ter("solucion") - fin("solucion_0") + 0.2)
# petición: la hoja cae, la pluma escribe, las firmas se suman, el sello de «tienen que contestar»
sfx("pop_1", w("peticion_0", "propongo") - 0.05, -19)
tE, tE1 = w("peticion_0", "escrito") - 0.1, fin("peticion_0")
sfx("escribir", tE, -17, fade_in=0.05, fade_out=0.3, dur=min(4.0, tE1 - tE))
tF, tF1 = w("peticion_1", "firmas") - 0.3, w("peticion_1", "tienen") - 0.2
for k in range(12):
    sfx("firma", tF + (tF1 - tF) * k / 12, -19 - (k % 3))
sfx("sello_2", w("peticion_1", "tienen") + 0.1, -14)
# cierre: atardecer en el valle
sfx("pop_2", w("cierre_0", "si") - 0.05, -20)
sfx("atardecer", ini("cierre") - 0.5, -23, fade_in=0.8, fade_out=1.5)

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
