# -*- coding: utf-8 -*-
"""Sonido de la escena 3: casi todo de los archivos del juego; la voz es GUÍA (local). python mezcla_o.py → audio/mezcla3.wav; al final cuenta cuánto es del juego"""
import numpy as np, json, wave, os, scipy.ndimage as nd
from scipy.signal import butter, sosfilt, resample
import sys; sys.argv = sys.argv[:1] + ['-']; sys.path.insert(0, '../novela_comica_prueba'); from snd import lee; import toma3 as T_
R = 48000; DUR = T_.FIN; M = np.zeros((int(DUR * R) + R * 6, 2), np.float32); MU = np.zeros_like(M); VZ = np.zeros_like(M); FALTA = set(); q = lambda t: round(t * 30) / 30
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
def pon(t, f, db=0, de=0, dur=None, vel=1, baja=None, alta=None, eco=0, sale=.02, entra=.004, cae=None, pan=0, pico=None, B=None):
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
def musica(t0, t1, f, db=-9, de=0, seco=True, entra=.02): pon(t0, f, db, de=de, dur=t1 - t0, sale=.012 if seco else 1.2, entra=entra, pico=-2, B=MU)
C = T_.COR; DJ = {}
_pon = pon
def pon(t, f, *a, **k):
    p = busca(f); DJ.setdefault("juego" if p and "/juego/" in p else "fuera", []).append(f); return _pon(t, f, *a, **k)
def pasos(t0, t1, cada=.15, db=-9, vel=1.2): [pon(t, f"v_paso_{'abcd'[i % 4]}", db, vel=vel) for i, t in enumerate(np.arange(t0, t1, cada))]
def voz(k, db=0):
    p = f"audio/{os.environ.get('PISTA', '')}guia/{k}.wav"
    if not os.path.isfile(p): FALTA.add(k); return
    x = lee(p); x = filtra(x, 90, "high"); x = x * 10 ** (db / 20) * .11 / max(1e-4, np.sqrt((x ** 2).mean())); i = int(T_.VOZ[k] * R); VZ[i:i + len(x)] += x
MDE = json.load(open("exp/mus3.json")) if os.path.exists("exp/mus3.json") else dict(f="mus_seca3", de=.2)     # la pieza pareja: las otras dos se caen a los 13 s
DISCO = lee(busca(MDE["f"])); DISCO = DISCO / max(1e-4, np.abs(DISCO).max()); _k = int(MDE["de"] * R); DISCO *= 10 ** (-17 / 20) / max(1e-4, np.sqrt((DISCO[_k:_k + 12 * R] ** 2).mean()))   # todo el tramo a −17 dB: se oye
DISCO = np.concatenate([DISCO, DISCO[_k:]]) if len(DISCO) < _k + 40 * R else DISCO; W = MDE["de"]
tema(0, C[7] + .3, W, 1., (0, 1.5), .05, .55)                                    # Durotar mientras la fila crece… y se desinfla cuando el jabalí los ve
tema(T_.PUM + .3, T_.VOZ["v2"] - .75, W + 11, 1., (0, 0), .25, .5)              # la fila avanza: vuelve; se calla para que Viejosabio lo piense
tema(T_.VOZ["v3"] + .55, T_.BRINCA2 - .3, W + 44, .92, (-5, -3), .4, .05)         # «eran buenos tiempos»: vuelve bajita y un pelo lenta
tema(T_.BRINCA2 - .25, T_.FIN - .7, W + 21, 1., (1, 2), .15, .7)                 # otro jabalí, nivel 2, y se desinfla con las cuarenta cabezas
pon(0, "amb1", -17, dur=20); pon(19.9, "amb1", -17, de=1, dur=T_.FIN - 19.9)
# 0-1 el vuelo sobre la fila
pon(.05, "zum_g", -5, vel=.7); pon(.35, "zum_m", -10, vel=.6); [pon(.22 + .31 * i, "v_clanc_chico", -15, vel=1 + .1 * (i % 3), pan=(-1) ** i * .4) for i in range(5)]; pon(.55, "o_risa", -15, vel=1.1); pon(1.2, "t_risa", -17); pon(C[1] - .1, "zum_c", -6); [pon(C[1] + .12 * i, f"v_paso_{'abcd'[i % 4]}", -13, vel=1.3) for i in range(9)]; pon(C[2] - .12, "zum_c", -5)
# 2 el derrape
pasos(C[2], T_.FRENA - .15, .13, -6, 1.35); pon(T_.FRENA - .2, "patina1", -9, dur=.5); pon(T_.FRENA, "o_ataque3", -8, dur=.4, vel=1.1); pon(T_.FRENA + .02, "v_clanc_metal", -10); voz("t1")
# 3 el sorbo
pon(T_.SORBO + .02, "bebe", -2, dur=1.0); pon(T_.SORBO + .74, "v_clanc_chico", -12, vel=.8); voz("c1")
# 4 el trol
pon(T_.SALUDA + .02, "t_hola1", -4, dur=1.0, sale=.1); pon(T_.SALUDA, "zum_m", -9)
# 5 tiembla
[pon(C[5] + .1 + .13 * i, "esp_piedra", -20 + 1.4 * i, vel=.55 + .03 * i, baja=900) for i in range(8)]; pon(C[5], "j_aggro2", -16, vel=.6, baja=500, dur=1.2)
# 6 plop
pon(T_.BRINCA, "mazon_piedra", -4, vel=.7); pon(T_.BRINCA + .02, "j_aggro1", -2, dur=.9); pon(T_.BRINCA + .30, "v_paso_d", -5, vel=.7); pon(T_.BRINCA, "cboing", -10, vel=1.1)
# 7-9 la mirada
pon(C[7] + .42, "zum_m", -7, vel=1.2); pon(C[7] + .66, "j_herida3", -13, vel=1.35); [pon(C[8] + .035 * i, "v_clanc_chico", -11 - .25 * i, vel=.8 + .035 * i, pan=(-1) ** i * .5) for i in range(1, 26)]; pon(C[8], "zum_c", -8); pon(C[9] + .15, "amb1", -3, de=6, dur=1.0, entra=.2, sale=.2, alta=300); pon(T_.GLUP, "bebe", -4, de=.05, dur=.3, vel=.7)
# 10 a escarbar
[pon(C[10] + .1 + .09 * i, f"v_paso_{'abcd'[i % 4]}", -9, vel=1.8) for i in range(12)]; pon(C[10] + .1, "j_herida1", -7, vel=1.4); pon(C[10] + .6, "j_herida2", -7, vel=1.5)
# 11 pum
pon(C[11], "o_ataque1", -4, dur=.5, vel=1.05); pon(T_.PUM - .14, "zum_g", -5); pon(T_.PUM, "mazon_crit", 0, pico=0, vel=.8); pon(T_.PUM, "maza_crit", -2, pico=0); pon(T_.PUM + .02, "mazon_piedra", -6, vel=.6); pon(T_.PUM + .05, "j_muere", -7, vel=1.2, dur=1.3, sale=.4)
# 12-13 siguiente
voz("o1", 2); pon(T_.VOZ["o1"], "v_clanc_metal", -11); [pon(T_.PASA + .008 * i, f"v_paso_{'abcd'[i % 4]}", -4 - i, vel=.62 + .05 * i, pan=(-1) ** i * .3) for i in range(6)]; pon(T_.PASA, "esp_piedra", -8, vel=.5, baja=1200); pon(T_.PASA + .03, "v_clanc_metal", -13, vel=.8)
# 14-16 la plática
pon(C[14] + .42, "o_suspiro", -5, vel=.88); voz("v1"); pon(T_.VOZ["t2"] - .14, "zum_c", -15); voz("t2"); voz("v2"); voz("v3")
# 17-18 otro jabalí, y el rayo
pon(T_.BRINCA2, "mazon_piedra", -4, vel=.75); pon(T_.BRINCA2 + .02, "j_aggro3", -3, dur=.7); pon(T_.BRINCA2, "cboing", -11, vel=1.2); pasos(C[18], T_.CHOCA, .06, -8, 1.9); pon(C[18] - .08, "zum_g", -2, vel=.9); pon(T_.CHOCA, "maza_crit", 0, pico=0, vel=1.1); pon(T_.CHOCA, "punio_crit", -4); pon(T_.CHOCA + .04, "j_crit", -4, vel=1.35, dur=.8, sale=.3)
# 19 nivel 2
pon(T_.NIVEL, "nivel2", 0); pon(T_.NIVEL + .1, "t_viva", -6, dur=1.3, sale=.2)
# 20 cuarenta cabezas
pon(C[20] + .16, "zum_g", -5); pasos(C[20] + .16, C[20] + 1.2, .07, -9, 1.9); [pon(C[20] + .2 + .06 * i, "v_clanc_chico", -20, vel=.8 + .04 * i) for i in range(12)]; pon(C[20] + 1.5, "o_suspiro", -9, vel=.8)
# ---------- final
e = nd.maximum_filter1d(np.abs(VZ).max(1), 9600); du = nd.uniform_filter1d(np.where(e > .02, 10 ** (-8 / 20), 1.), 7200)       # la música baja 8 dB bajo la voz y los efectos 4
MU *= du[:, None].astype(np.float32); M *= np.sqrt(du)[:, None].astype(np.float32); M += MU + VZ
M = M[:int(DUR * R)]; k = int(.35 * R); M[-k:] *= np.linspace(1, 0, k)[:, None]
lim = 10 ** (-1.5 / 20); e = nd.maximum_filter1d(np.abs(M).max(1), 480); red = np.minimum(1, lim / np.maximum(e, 1e-6)); red = nd.uniform_filter1d(nd.minimum_filter1d(red, 480), 480); M = np.clip(M * red[:, None], -lim, lim); MU = MU[:len(M)] * red[:, None]; VZ = VZ[:len(M)] * red[:, None]
w = wave.open(f"audio/{os.environ.get('PISTA', '')}mezcla3.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((M * 32767).astype("<i2").tobytes()); w.close()
m = np.sqrt((M[:len(M) // 4800 * 4800].reshape(-1, 4800, 2) ** 2).mean((1, 2)) + 1e-9); print("reducción máx %.1f dB" % (20 * np.log10(red.min()))); print("FALTAN:", sorted(FALTA))
for i in range(0, len(m), 20): print(f"{i/10:4.0f}s", " ".join(f"{20*np.log10(v):4.0f}" for v in m[i:i + 20]))

n = {k: len(v) for k, v in DJ.items()}; print("golpes de sonido:", n, "→ del juego %.0f %%" % (100 * n.get("juego", 0) / sum(n.values())), "| de fuera:", sorted(set(DJ.get("fuera", []))))

db = lambda x, a, b: 20 * np.log10(np.sqrt((x[int(a * R):int(b * R)] ** 2).mean()) + 1e-6)
print("segundo | música sola | mezcla | diferencia"); [print(f"{i:3d}s {db(MU, i, i + 1):6.1f} {db(M, i, i + 1):6.1f} {db(MU, i, i + 1) - db(M, i, i + 1):6.1f}") for i in range(int(DUR))]
for k in ("t1", "c1", "o1", "v1", "t2", "v2", "v3"): a = T_.VOZ[k]; b = a + T_.DV[k]; print("voz", k, f"{db(VZ, a, b):.1f} · música debajo {db(MU, a, b):.1f} · voz por encima de todo lo demás {db(VZ, a, b) - db(M - VZ, a, b):.1f}")
