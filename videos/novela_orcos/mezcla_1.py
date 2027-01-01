# -*- coding: utf-8 -*-
"""Sonido de la escena 1: casi todo de los archivos del juego; el tema de WoW Classic suena de principio a fin y solo se calla para «Dos.» y un instante en cada rechazo. python mezcla_o.py → audio/mezcla1.wav; al final cuenta cuánto es del juego"""
import numpy as np, wave, os, scipy.ndimage as nd
from scipy.signal import butter, sosfilt, resample
import sys; sys.argv = sys.argv[:1] + ['-']; sys.path.insert(0, '../novela_comica_prueba'); from snd import lee; import toma1 as T_
R = 48000; DUR = T_.FIN; M = np.zeros((int(DUR * R) + R * 6, 2), np.float32); MU = np.zeros_like(M); VZ = np.zeros_like(M); FALTA = set(); q = lambda t: round(t * 30) / 30
def busca(f):
    for d in ("audio/juego/", "../novela_escolta/audio/juego/", "../novela_escolta/audio/sfx/", "../novela_comica_prueba/audio/juego/", "../novela_vancleef/audio/juego/"):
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
FIN = T_.FIN
def tecla(t, i):
    "una tecla suelta, cortada de la grabación de tecleo de la biblioteca"
    x = TK[i % len(TK)]; DJ.setdefault("fuera", []).append("tecla"); k = int(t * R); M[k:k + len(x)] += x * 10 ** ((-7 - (i * 7 % 3)) / 20)
def _teclas():
    x = lee("C:/FabricaPesados/sfx_biblioteca/robotaller_n64__teclas.mp3"); e = nd.uniform_filter1d(np.abs(x).max(1), 240); L = []; i = 0
    while i < len(x) - 9600 and len(L) < 8:
        if e[i] > .25 * e.max() and e[max(0, i - 1500):max(1, i - 500)].mean() < .4 * e[i]: j = max(0, i - 240); y = x[j:j + int(.09 * R)].copy(); y[-960:] *= np.linspace(1, 0, 960)[:, None]; L.append(y / max(1e-4, np.abs(y).max())); i += int(.11 * R)
        else: i += 120
    return L
TK = _teclas(); print("teclas distintas:", len(TK))

E1, E2, E3 = (e[0] for e in T_.ERR)
def tema(t0, t1, de, vel=1., db=(0, 0), entra=.03, muere=0., cojea=0.):
    """el tema del juego como en tornamesa: desde el segundo `de` del disco, a velocidad vel, de db[0] a db[1]; en t1 se desinfla en `muere` segundos; cojea = disco chueco"""
    n = int((t1 - t0) * R); m = int(muere * R); u = np.arange(n) / R; v = np.concatenate([vel * (1 + cojea * np.sin(2 * np.pi * .9 * u)), vel * (1 - .8 * np.linspace(0, 1, max(1, m)) ** 1.2)]); p = de * R + np.cumsum(v); x = DISCO; i = p.astype(int); g = (p - i)[:, None].astype(np.float32); y = x[i] * (1 - g) + x[i + 1] * g
    k = np.concatenate([np.linspace(*db, n), np.full(max(1, m), db[1])]); y = y * 10 ** (k / 20)[:, None]; e = np.ones(len(y)); a = max(1, int(entra * R)); e[:a] = np.linspace(0, 1, a); m and e.__setitem__(slice(-m, None), 1 - np.linspace(0, 1, m) ** 2.5); e[-960:] *= np.linspace(1, 0, 960); a = int(t0 * R); y = (y * e[:, None]).astype(np.float32)[:len(MU) - a]; MU[a:a + len(y)] += y; return de + (p[n - 1] / R - de)
MUS_DB, MA, MDE = 0.0, "mus_tema", 0.0                                                    # tema principal del juego; MDE = desde dónde (se elige midiendo)
if os.path.exists("exp/mus_de.txt"): MDE = float(open("exp/mus_de.txt").read())
DISCO = lee(busca(MA)); DISCO = DISCO / np.abs(DISCO).max() * 10 ** (MUS_DB / 20)
C2 = T_.VOZ["g3"]; K1 = T_.CLON[1][2]
tema(0, E1, MDE - T_.CAE, entra=.05, muere=.5)                                 # gloria: el golpe del tema cae con el orco
tema(E1 + .8, E2, MDE + 14, .84, (3.5, 3.5), .25, .5, .006)                      # vuelve, agüitado
tema(E2 + .8, E3, MDE + 14, .70, (3, 3), .25, .5, .012)                  # más agüitado
tema(E3 + .8, C2 - 1.0, MDE + 14, .57, (2.5, -2.5), .25, .7, .02)             # ya no puede con su alma… y se calla para «Dos.»
tema(T_.CAE2 - .62, T_.CAEB3, MDE - .62, entra=.3, muere=.5)                    # Thralltres: la misma gloria
tema(K1 - .32, T_.TODOS, MDE - .32, 1., (-3, 2.5), .1, .85)                     # llueven orcos: crece… y se desinfla con todos
# 0-3 la gloria
pon(.02, "ui_boton", -6); pon(T_.CAE - .30, "zum_g", -5, vel=.9); pon(T_.CAE, "caida_a", -2, pico=0); pon(T_.CAE, "esp_piedra_crit", -7, pico=0, vel=.7); pon(T_.CAE + .02, "punio_crit", -6, vel=.6)
pon(C[1] - .06, "zum_c", -10); voz("g1", 4.5); pon(T_.VOZ["g1"] + T_.VDUR["g1"] - .62, "zum_m", -10)
for i, g in enumerate(T_.GIROS): pon(g - .05, "zum_m", -6, vel=1.05 + .08 * i); pon(g + .05, f"o_ataque{i + 1}", -7, dur=.45, sale=.12); pon(g + .06, "v_paso_d", -6, vel=.7)
voz("g2", 4.5); g = T_.VOZ["g2"] + T_.LEY; pon(g - .12, "zum_g", -6); pon(g + .02, "punio_crit", -12, vel=.8)
# tecleo (lo único de fuera) y los tres rechazos
TECLA = "TECLA"
for i, (t, x) in enumerate(T_.TEC): tecla(t, i)
[pon(t, "ui_error", -4, pico=-1) for t in (E1, E2, E3)]; [pon(t, "zum_c", -9) for t in (E1, E2, E3)]; [pon(t + .01, "ui_falla", -8) for t in (E1, E2, E3)]
# la pose se cae
a, b = T_.CAEB; pon(a, "zum_g", -8, vel=1.2); pon(a + .10, "caida_b", -6, vel=1.15); pon(a + .1, "v_paso_d", -4, vel=.6)
pon(b, "zum_g", -8, vel=1.1); pon(b + .10, "caida_b", -5, vel=1.0); pon(b + .24, "o_suspiro", -4, vel=1.0, dur=.8, sale=.2)
pon(T_.DOBLA, "zum_g", -9, vel=.8); pon(T_.DOBLA + .08, "caida_c", -4, vel=.85); pon(T_.DOBLA + .1, "punio_crit", -13, vel=.6); pon(T_.DOBLA + .16, "o_suspiro", -3, vel=.82, dur=.75, sale=.2)
# Thralldos, creado, y el silencio
pon(T_.ACEPTA, "ui_boton", -2); pon(T_.CREADO[0], "ui_crea", -1, pico=-1)
pon(0, "amb_paramos_d", 0, pico=-29, dur=C[12]); pon(C[12] - .05, "amb_paramos_d", 0, pico=-20, de=3, dur=FIN - C[12] + .1, entra=.5); voz("g3", 4)
# el segundo orco: la misma gloria, la misma música… y el mismo final
k = T_.CAE2; pon(k - .30, "zum_g", -5, vel=.9); pon(k, "caida_a", -2, pico=0); pon(k, "esp_piedra_crit", -7, pico=0, vel=.7); pon(k + .02, "punio_crit", -6, vel=.6); voz("g5", 5.5); voz("g4", 6)
k = T_.CAEB3; pon(k, "zum_g", -8, vel=1.2); pon(k + .10, "caida_b", -5, vel=1.15)
for i, (x, z, k, n) in enumerate(T_.CLON[1:]): p = max(-.7, min(.7, x / 6)); pon(k - .2, "zum_g", -9, vel=1 + .06 * i, pan=p); pon(k, ("caida_a", "caida_b", "caida_c")[i % 3], -4, pico=0, vel=.92 + .06 * i, pan=p); pon(k + .02, "punio_crit", -9, vel=.7 + .05 * i, pan=p); pon(k + .06, f"o_ataque{i % 3 + 1}", -9, dur=.4, sale=.12, vel=.92 + .06 * i, pan=p)
k = T_.TODOS; pon(k, "zum_g", -5, vel=.85); pon(k + .1, "caida_c", -2, pico=0, vel=.7); pon(k + .1, "punio_crit", -6, vel=.5); [pon(k + .28 + .04 * i, "o_suspiro", -7, vel=.8 + .09 * i, dur=.8, sale=.2, pan=(-.6, -.2, .2, .6)[i]) for i in range(4)]
# ---------- final
e = nd.maximum_filter1d(np.abs(VZ).max(1), 9600); du = nd.uniform_filter1d(np.where(e > .02, 10 ** (-5 / 20), 1.), 7200)       # un solo agache, y nada más bajo la voz: 5 dB
MU *= du[:, None].astype(np.float32); M += MU + VZ
M = M[:int(DUR * R)]; k = int(.35 * R); M[-k:] *= np.linspace(1, 0, k)[:, None]
lim = 10 ** (-1.5 / 20); e = nd.maximum_filter1d(np.abs(M).max(1), 480); red = np.minimum(1, lim / np.maximum(e, 1e-6)); red = nd.uniform_filter1d(nd.minimum_filter1d(red, 480), 480); M = np.clip(M * red[:, None], -lim, lim); MU = MU[:len(M)] * red[:, None]; VZ = VZ[:len(M)] * red[:, None]
w = wave.open(f"audio/{os.environ.get('PISTA', '')}mezcla1.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((M * 32767).astype("<i2").tobytes()); w.close()
m = np.sqrt((M[:len(M) // 4800 * 4800].reshape(-1, 4800, 2) ** 2).mean((1, 2)) + 1e-9); print("reducción máx %.1f dB" % (20 * np.log10(red.min()))); print("FALTAN:", sorted(FALTA))
for i in range(0, len(m), 20): print(f"{i/10:4.0f}s", " ".join(f"{20*np.log10(v):4.0f}" for v in m[i:i + 20]))

n = {k: len(v) for k, v in DJ.items()}; print("golpes de sonido:", n, "→ del juego %.0f %%" % (100 * n.get("juego", 0) / sum(n.values())), "| de fuera:", sorted(set(DJ.get("fuera", []))))

db = lambda x, a, b: 20 * np.log10(np.sqrt((x[int(a * R):int(b * R)] ** 2).mean()) + 1e-6)
print("segundo | música sola | mezcla | diferencia"); [print(f"{i:3d}s {db(MU, i, i + 1):6.1f} {db(M, i, i + 1):6.1f} {db(MU, i, i + 1) - db(M, i, i + 1):6.1f}") for i in range(int(DUR))]
for k in ("g1", "g2", "g3", "g5", "g4"): a = T_.VOZ[k]; b = a + T_.VDUR[k]; print("voz", k, f"{db(VZ, a, b):.1f} · música debajo {db(MU, a, b):.1f} · voz por encima de todo lo demás {db(VZ, a, b) - db(M - VZ, a, b):.1f}")
