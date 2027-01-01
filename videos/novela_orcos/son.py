# -*- coding: utf-8 -*-
"""Mesa de sonido de las escenas (sale de mezcla_o.py). En suena<N>.py: import son; from son import *; abre(S, "mus_seca3", .2); pon(…); voz(plano); tema(…); cierra()"""
import numpy as np, json, wave, os, sys, scipy.ndimage as nd
from scipy.signal import butter, sosfilt, resample
sys.path.insert(0, '../novela_comica_prueba'); from snd import lee
IDI = os.environ.get("PISTA", "")      # PISTA=en/ → la misma mesa con las voces en inglés (audio/en/)
R = 48000; FALTA = set(); q = lambda t: round(t * 30) / 30; DJ = {}
def abre(S_, disco="mus_seca3", de=.2, nivel=-17):
    "S_ = la escena (escenas.Escena_); disco = pieza del juego, pareja desde el segundo de"
    global S, C, DUR, M, MU, VZ; S = S_; C = S.C; DUR = S.FIN; M = np.zeros((int(DUR * R) + R * 6, 2), np.float32); MU = np.zeros_like(M); VZ = np.zeros_like(M); pone(disco, de, nivel); return C
def pone(disco, de=0, nivel=-17):
    "cambia el disco del tornamesa (tema() lee de aquí)"
    global DISCO; x = lee(busca(disco)); x = x / max(1e-4, np.abs(x).max()); k = int(de * R); x = x * 10 ** (nivel / 20) / max(1e-4, np.sqrt((x[k:k + 12 * R] ** 2).mean())); DISCO = np.concatenate([x, x[k:]])
def busca(f):
    for d in ("audio/juego/", "../novela_escolta/audio/juego/", "../novela_escolta/audio/sfx/", "../novela_comica_prueba/audio/juego/"):
        for e in ("", ".ogg", ".mp3", ".wav"):
            if os.path.isfile(d + f + e): return d + f + e
    FALTA.add(f)
_c = {}
def trae(f):
    if f not in _c: p = busca(f); _c[f] = lee(p) if p else np.zeros((480, 2), np.float32)
    return _c[f].copy()
def filtra(x, f, tipo="low", o=4): return sosfilt(butter(o, f, tipo, fs=R, output="sos"), x, axis=0).astype(np.float32)
def _pon(t, f, db=0, de=0, dur=None, vel=1, baja=None, alta=None, eco=0, sale=.02, entra=.004, cae=None, pan=0, pico=None, B=None):
    """pico = nivel en dB al que se iguala el pico de la pieza (antes de db); la pieza entra en t"""
    x = trae(f)[int(de * R):]; x = x[:int(dur * R)] if dur else x
    if len(x) < 64: return
    if vel != 1: x = resample(x, max(8, int(len(x) / vel))).astype(np.float32)
    if baja: x = filtra(x, baja)
    if alta: x = filtra(x, alta, "high")
    if pico is not None: x = x * 10 ** (pico / 20) / max(1e-4, np.abs(x).max())
    n = len(x); e = np.ones(n, np.float32); a, b = max(1, int(entra * R)), max(1, min(n, int(sale * R))); e[:a] = np.linspace(0, 1, a)[:n]; e[-b:] *= np.linspace(1, 0, b)
    if cae: e *= np.linspace(1, 0, n) ** cae
    x = x * e[:, None] * 10 ** (db / 20); x[:, 0] *= min(1, 1 - pan); x[:, 1] *= min(1, 1 + pan)
    if eco:
        y = np.concatenate([x, np.zeros((int(1.6 * R), 2), np.float32)]); z = y.copy()
        for d, g in ((.043, .5), (.071, .42), (.113, .36), (.17, .3), (.26, .24), (.39, .18), (.57, .12), (.83, .08), (1.2, .05)): k = int(d * R); z[k:] += filtra(y[:-k], 3600)[:, ::-1] * g * eco
        x = z
    T = M if B is None else B; i = int(max(0, t) * R); T[i:i + len(x)] += x[:max(0, len(T) - i)]
def tema(t0, t1, de, vel=1., db=(0, 0), entra=.03, muere=0., cojea=0.):
    """el tema del juego como en tornamesa: desde el segundo `de` del disco, a velocidad vel, de db[0] a db[1]; en t1 se desinfla en `muere` segundos; cojea = disco chueco"""
    n = int((t1 - t0) * R); m = int(muere * R); u = np.arange(n) / R; v = np.concatenate([vel * (1 + cojea * np.sin(2 * np.pi * .9 * u)), vel * (1 - .8 * np.linspace(0, 1, max(1, m)) ** 1.2)]); p = de * R + np.cumsum(v); x = DISCO; i = p.astype(int); g = (p - i)[:, None].astype(np.float32); y = x[i] * (1 - g) + x[i + 1] * g
    k = np.concatenate([np.linspace(*db, n), np.full(max(1, m), db[1])]); y = y * 10 ** (k / 20)[:, None]; e = np.ones(len(y)); a = max(1, int(entra * R)); e[:a] = np.linspace(0, 1, a); m and e.__setitem__(slice(-m, None), 1 - np.linspace(0, 1, m) ** 2.5); e[-960:] *= np.linspace(1, 0, 960); a = int(t0 * R); y = (y * e[:, None]).astype(np.float32)[:len(MU) - a]; MU[a:a + len(y)] += y; return de + (p[n - 1] / R - de)
def pon(t, f, *a, **k):
    p = busca(f); DJ.setdefault("juego" if p and "/juego/" in p else "fuera", []).append(f); return _pon(t, f, *a, **k)
def ambiente(f="amb1", db=-17, t0=0, t1=None, largo=20):
    t, i = t0, 0; t1 = DUR if t1 is None else t1
    while t < t1 - .05: d = min(largo, t1 - t); pon(t, f, db, de=i % 3, dur=d + .1, entra=.1, sale=.12); t += largo; i += 1
def pasos(t0, t1, cada=.15, db=-9, vel=1.2): [pon(t, f"v_paso_{'abcd'[i % 4]}", db, vel=vel) for i, t in enumerate(np.arange(t0, t1, cada))]
def voz(p, db=0, clave=None, t=None, eco=0):
    "la voz elegida del plano p, siempre al mismo nivel"
    f = f"audio/{IDI}lineas/{clave or S.K[p]}.wav"
    if not os.path.isfile(f): FALTA.add(f); return
    x = filtra(lee(f), 90, "high"); x = x * 10 ** (db / 20) * .11 / max(1e-4, np.sqrt((x ** 2).mean())); i = int((S.V[p] if t is None else t) * R); VZ[i:i + len(x)] += x
def cierra(sal=None, cola=.35):
    global M, MU, VZ; e = nd.maximum_filter1d(np.abs(VZ).max(1), 9600); du = nd.uniform_filter1d(np.where(e > .02, 10 ** (-8 / 20), 1.), 7200)      # la música baja 8 dB bajo la voz y los efectos 4
    MU *= du[:, None].astype(np.float32); M *= np.sqrt(du)[:, None].astype(np.float32); M += MU + VZ; M = M[:int(DUR * R)]; k = int(cola * R)
    if k: M[-k:] *= np.linspace(1, 0, k)[:, None]
    lim = 10 ** (-1.5 / 20); e = nd.maximum_filter1d(np.abs(M).max(1), 480); red = np.minimum(1, lim / np.maximum(e, 1e-6)); red = nd.uniform_filter1d(nd.minimum_filter1d(red, 480), 480); M = np.clip(M * red[:, None], -lim, lim); MU = MU[:len(M)] * red[:, None]; VZ = VZ[:len(M)] * red[:, None]
    w = wave.open(sal or f"audio/{IDI}mezcla{S.n}.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((M * 32767).astype("<i2").tobytes()); w.close(); db = lambda x, a, b: 20 * np.log10(np.sqrt((x[int(a * R):int(b * R)] ** 2).mean()) + 1e-6)
    n = {k: len(v) for k, v in DJ.items()}; print("reducción máx %.1f dB · FALTAN %s · del juego %.0f %% · de fuera %s" % (20 * np.log10(red.min()), sorted(FALTA), 100 * n.get("juego", 0) / max(1, sum(n.values())), sorted(set(DJ.get("fuera", [])))))
    print("mezcla por segundo:", " ".join(f"{db(M, i, i + 1):.0f}" for i in range(int(DUR)))); print("música por segundo:", " ".join(f"{db(MU, i, i + 1):.0f}" for i in range(int(DUR))))
    for p in S.V: a, b = S.V[p], S.V[p] + S.D[p]; print(f"voz {p}: {db(VZ, a, b):.1f} · música {db(MU, a, b):.1f} · por encima de todo lo demás {db(VZ, a, b) - db(M - VZ, a, b):.1f}  «{S.pl[p]}»")
