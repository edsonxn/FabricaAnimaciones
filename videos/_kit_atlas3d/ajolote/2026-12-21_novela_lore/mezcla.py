# -*- coding: utf-8 -*-
"""Mezcla de «Los verdaderos amos»: diálogos, música y efectos del propio juego (audio/juego, sacados con wow.export). → audio/mezcla.wav
La música va ≥ 15 dB debajo de cada línea (se mide y se imprime)."""
import json, os, numpy as np, librosa, soundfile as sf
from scipy.ndimage import uniform_filter1d
from scipy.signal import fftconvolve, butter, sosfilt
A = os.path.dirname(os.path.abspath(__file__)); SR = 48000; T = json.load(open(A + "/tiempos.json")); V = json.load(open(A + "/voz.json"))
DUR = T["fin"]["noche"] + 1.6; N = int(DUR * SR); rng = np.random.default_rng(3); cache = {}
def lee(n):
    if n not in cache:
        p = next(p for p in (f"{A}/audio/juego/{n}.ogg", f"{A}/audio/juego/{n}.mp3", f"{A}/audio/voz/{n}.wav") if os.path.exists(p)); cache[n] = librosa.load(p, sr=SR, mono=False)[0]
        if cache[n].ndim == 1: cache[n] = np.stack([cache[n]] * 2)
    return cache[n]
db = lambda x: 10 ** (x / 20)
def pon(bus, n, t, g=0., pan=0., desde=0., dur=None, ent=.004, sal=.03, tono=1., grave=None):
    y = lee(n)[:, int(desde * SR):]; y = y[:, :int(dur * SR)] if dur else y
    if tono != 1: y = np.stack([np.interp(np.arange(0, y.shape[1], tono), np.arange(y.shape[1]), c) for c in y])
    if grave: y = sosfilt(butter(2, grave, "low", fs=SR, output="sos"), y)
    y = y.copy(); a, b = int(ent * SR), int(sal * SR); a, b = min(a, y.shape[1] // 2), min(b, y.shape[1] // 2); y[:, :a] *= np.linspace(0, 1, a); y[:, -b:] *= np.linspace(1, 0, b) ** 1.5
    y *= db(g) * np.array([[min(1, 1 - pan)], [min(1, 1 + pan)]]); i = int(t * SR); j = min(N, i + y.shape[1]); 
    if i < 0: y = y[:, -i:]; i = 0
    bus[:, i:j] += y[:, :j - i]
def sala(y, seg, mojado):                                             # reverberación de piedra: cola de ruido que se apaga
    n = int(seg * SR); h = rng.normal(size=(2, n)) * np.exp(-6.9 * np.arange(n) / n); h = sosfilt(butter(2, [250, 5200], "band", fs=SR, output="sos"), h); h /= np.sqrt((h ** 2).sum(1, keepdims=True))
    return y + mojado * np.stack([fftconvolve(y[c], h[c])[:N] for c in (0, 1)])
F = T["fin"]; voz, vozS, mus, amb, sfx, sfxS = (np.zeros((2, N)) for _ in range(6))
for l, t in T["voz"].items():
    y = lee(l); r = np.sqrt(np.mean(y[np.abs(y) > .02] ** 2)); pon(voz if l == "o1" else vozS, l, t, 20 * np.log10(.135 / r), pan={"b1": -.08, "b2": -.08, "p1": .1}.get(l, 0))
# música: batalla → ascuas → fanfarria de Ventormenta → sombra
pon(mus, "mus_bat3", 0, -6, dur=5.2, sal=1.6); pon(mus, "mus_noche1", 3.9, -5, desde=5, dur=5.0, ent=1.2, sal=.7)
pon(mus, "mus_intro", F["villa"] - .12, -4, dur=F["trono"] - F["villa"] + .5, ent=.02, sal=1.1); pon(mus, "mus_noche1", F["trono"] - .3, -1, desde=20.6, dur=8.0, ent=.6, sal=2.2)
# ambientes
pon(amb, "amb_noche", 0, -15, dur=F["villa"], ent=.2, sal=.15); [pon(amb, "amb_fuego", i * 2.8, -20, ent=.1, sal=.2) for i in range(3)]
pon(amb, "amb_ciudad", F["villa"], -9, dur=F["entrada"] - F["villa"] + .1, ent=.05, sal=.15); pon(amb, "amb_ciudad", F["entrada"], -26, desde=5, dur=F["trono"] - F["entrada"], sal=.3, grave=900)
# combate
S = lambda n, t, g=-9, **k: pon(sfx, n, t, g, **k)
S("hum_at2", .35, -13); S("sw3", .55, -12); S("choque1", .69, -11); S("sw2", 1.38, -12); S("choque4", 1.42, -12)
S("orco_at1", 2.02, -7, tono=.92); S("sw1", 2.10, -9); S("choque2", 2.31, -6); S("hum_at1", 2.92, -8); S("sw2", 3.28, -8); S("carne", 3.41, -5); S("choque3", 3.38, -11); S("orco_crit", 3.46, -7, tono=.92); S("tierra3", 4.42, -5); S("tierra1", 4.48, -8, tono=.8)
# pasos
for i, t in enumerate(np.arange(F["villa"] + .1, F["entrada"], .5)): S(f"paso{i % 4 + 1}", t, -10)
for i, t in enumerate((16.5, 16.95, 17.4)): pon(sfxS, f"paso{i % 3 + 1}", t, -15, tono=1.12)
# la sombra
pon(sfxS, "ala1", 25.35, -13, tono=.82); pon(sfxS, "ala2", 26.35, -12, tono=.8); pon(sfxS, "drag_aggro", 26.85, -9, tono=.86); pon(sfxS, "ala3", 27.35, -9, tono=.8)
i = int((F["trono"] - .25) * SR); y = rng.normal(size=(2, int(.25 * SR))); sfxS[:, i:i + y.shape[1]] += sosfilt(butter(2, 500, "low", fs=SR, output="sos"), y) * np.linspace(0, 1, y.shape[1]) ** 3 * .10
voces = voz + sala(vozS, 1.5, .16); efectos = sfx + sala(sfxS, 2.4, .5)
# la música y el ambiente se agachan con la voz
e = np.abs(voz + vozS).max(0); w = int(.03 * SR); e = uniform_filter1d(e, w); on = (e > .012).astype(float); k = int(.35 * SR); on = np.clip(uniform_filter1d(on, k) * 2.2, 0, 1)
R = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); baja = np.zeros(N)
for l, t in T["voz"].items():                                         # cada línea baja la música lo que haga falta para quedar 17 dB debajo
    a, b = int(t * SR), int((t + V[l]["dur"]) * SR); q, u = max(0, a - int(.28 * SR)), min(N, b + int(.28 * SR)); baja[q:u] = np.minimum(baja[q:u], min(0, R(voces[:, a:b]) - 17.5 - R(mus[:, a:b])))
mus *= db(uniform_filter1d(baja, int(.5 * SR))); amb *= db(-5 * on)
mezcla = voces + mus + amb + efectos; fin = int((F["noche"] + .05) * SR); mezcla[:, fin:] *= np.linspace(1, 0, N - fin) ** 1.2
mezcla = np.tanh(mezcla * 1.25) / 1.12
sf.write(A + "/audio/mezcla.wav", (mezcla * .94).T, SR)
for l, t in T["voz"].items():
    a, b = int(t * SR), int((t + V[l]["dur"]) * SR); print(l, f"voz {R(voces[:, a:b]):.1f} dB · música {R(mus[:, a:b]):.1f} · diferencia {R(voces[:, a:b]) - R(mus[:, a:b]):.1f} · resto {R((amb + efectos)[:, a:b]):.1f}")
