"""La misma cadena de nucleo/mezcla.py con poca memoria (26-dic: turno.py la mató a 8 y a 6,8 GB con el sistema casi lleno).
Cambia CÓMO se calcula, no el resultado: carga y sonoridad por trozos, float32 y limitador en el sitio.  `--prueba` compara con la original."""
import gc, math, os, sys
import numpy as np, psutil, soundfile as sf
from scipy.signal import lfilter
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(D)
sys.path[:0] = [D, os.path.join(D, "..", "..", "nucleo")]; sys.stdout.reconfigure(encoding="utf-8")
import mezcla as M, sinte
SR = M.SR


def cargar(ruta):
    if not os.path.isfile(ruta): return np.zeros((2, 1), np.float32)          # pista que no existe: silencio que se expande solo
    out = np.zeros((2, M.N), np.float32); i = 0
    with sf.SoundFile(ruta) as f:
        assert f.samplerate == SR, (ruta, f.samplerate)
        for b in f.blocks(SR * 20, dtype="float32", always_2d=True):
            n = min(len(b), M.N - i)
            if n <= 0: break
            b = np.nan_to_num(b[:n].T); out[:, i:i + n] = b; i += n           # mono → los dos canales
    return out


class Medidor:
    """pyloudnorm.integrated_loudness por trozos de 20 s con el estado de los filtros; mismos bloques de 400 ms cada 100 ms"""
    def integrated_loudness(self, d):
        d = d if d.ndim == 2 else d[:, None]; ns, ch = d.shape; h = SR // 10; F = list(M.pyln.Meter(SR)._filters.values())
        e = np.zeros((ch, ns // h + 1))
        for c in range(ch):
            z = [np.zeros(max(len(f.a), len(f.b)) - 1) for f in F]
            for i in range(0, ns, SR * 20):
                x = d[i:i + SR * 20, c].astype(np.float64)
                for k, f in enumerate(F): x, z[k] = lfilter(f.b, f.a, x, zi=z[k]); x = x * f.passband_gain
                s = np.add.reduceat(x * x, np.arange(0, len(x), h)); e[c, i // h:i // h + len(s)] = s
        nb = int(np.round((ns / SR - .4) / .1)) + 1; k = np.concatenate([np.zeros((ch, 1)), np.cumsum(e, 1)], 1)
        a = np.arange(nb); z = (k[:, np.minimum(a + 4, k.shape[1] - 1)] - k[:, np.minimum(a, k.shape[1] - 1)]) / (.4 * SR); p = z.sum(0)
        with np.errstate(divide="ignore"): l = -.691 + 10 * np.log10(p)
        if not (l >= -70).any(): return -math.inf
        g = -.691 + 10 * np.log10(p[l >= -70].mean()) - 10
        return float(-.691 + 10 * np.log10(p[(l > g) & (l > -70)].mean()))


def limitador(x, techo_db=-1.2, lookahead=0.005, liberacion=0.08):
    pico = np.maximum(np.abs(x[0]), np.abs(x[1])).astype(np.float64)
    g = sinte._ganancia_limitador(pico, 10 ** (techo_db / 20), int(lookahead * SR), math.exp(-1 / (liberacion * SR))); del pico
    g = g.astype(np.float32); x = x.astype(np.float32, copy=False); x *= g; del g; gc.collect()
    return x


def ducking(voz, profundidad_db, anticipo=0.06, ataque=0.03, liberacion=0.35):
    """curva_ducking de mezcla.py, en el sitio y en float32"""
    g = sinte.envolvente(voz, ataque, liberacion).astype(np.float32); gc.collect()
    g /= np.percentile(g[g > 1e-4], 90, overwrite_input=True) + 1e-9; g /= .25; np.clip(g, 0, 1, out=g)
    k = int(anticipo * SR); g[:-k] = g[k:].copy() if k else g; g[-k:] = 0
    g *= -profundidad_db / 20; np.power(10, g, out=g); gc.collect()
    return g


def f32(fn):
    def g(*a, **k):
        r = np.asarray(fn(*a, **k)).astype(np.float32, copy=False); gc.collect(); marca(fn.__name__); return r
    return g


def marca(n):
    m = psutil.Process().memory_info(); print(f"  [{n}] ahora {m.pagefile / 2**30:.1f} GB · máximo {m.peak_pagefile / 2**30:.1f} GB", flush=True)


if "--prueba" in sys.argv:
    x, _ = sf.read("audio/musica.wav", start=1500 * SR, stop=1640 * SR + 777, always_2d=True); y = x * 3
    print("LUFS original", M.pyln.Meter(SR).integrated_loudness(x), "por trozos", Medidor().integrated_loudness(x))
    print("limitador: diferencia máxima", np.abs(sinte.limitador(y.T, -1.6, .005, .1) - limitador(y.T.astype(np.float32), -1.6, .005, .1)).max())
    v = x[:, 0].astype(np.float32) * (np.sin(np.arange(len(x)) / SR) > 0)
    print("ducking: diferencia máxima", np.abs(M.curva_ducking(v, 11.0) - ducking(v, 11.0)).max())
    x0, _ = sf.read("audio/fx.wav", frames=SR * 60, always_2d=True); print("carga: diferencia", np.abs(x0.T - cargar("audio/fx.wav")[:, :SR * 60]).max())
    sys.exit()
M.cargar, M.meter, M.limitador, M.curva_ducking = cargar, Medidor(), limitador, ducking
for n in ("cargar", "pista_voz", "reverb", "compresor", "curva_ducking", "limitador"): setattr(M, n, f32(getattr(M, n)))
import inspect
src = inspect.getsource(M.main)
for viejo, nuevo in [("(a.astype(np.float32) for a in", "(a.astype(np.float32, copy=False) for a in"),      # ya son float32: sin duplicar las pistas
                     ("    voz = voz + fxv\n", "    voz += fxv; fxv = guia = None; gc.collect()\n"),
                     ("    amb = amb + fx  ", "    amb = fx if np.abs(amb).max() == 0 else amb + fx  "),
                     ("    mix = voz + musica + sfx + amb + golpes\n", "    mix = voz + musica; mix += sfx; mix += amb; mix += golpes; marca('suma')\n"),
                     ("    t = np.arange(N) / SR\n    mix *= np.clip((TOTAL - 0.05 - t) / 0.55, 0, 1)\n",
                      "    c0 = N - 2 * SR; mix[:, c0:] *= np.clip((TOTAL - 0.05 - np.arange(c0, N) / SR) / 0.55, 0, 1).astype(np.float32)\n")]:
    assert src.count(viejo) == 1, viejo
    src = src.replace(viejo, nuevo)
M.gc, M.marca = gc, marca
exec(compile(src.replace("    import gc\n", ""), "mezcla_main_ligera", "exec"), M.__dict__)
M.main()
print(f"memoria máxima {psutil.Process().memory_info().peak_pagefile / 2**30:.1f} GB")
