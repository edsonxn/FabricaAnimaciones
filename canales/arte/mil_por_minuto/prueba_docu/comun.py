# -*- coding: utf-8 -*-
"""Render común de los kits de prueba (demo3, demo4…): escenas en paralelo → xfade → video mudo; hoja de cuadros."""
import os
import subprocess
import sys
from multiprocessing import Pool

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "nucleo"))
import mg_docu as D  # noqa: E402


class Kit:
    def __init__(self, nombre, escenas, trans, dur=7.0, tx=.6):
        self.nombre, self.escenas, self.trans, self.dur, self.tx = nombre, escenas, trans, dur, tx
        self.carpeta = os.path.join(AQUI, "escenas_" + nombre)

    def cuadro(self, i, t):
        L = D.Lienzo()
        cam = self.escenas[i](L, t)
        return D.componer(L, t, **cam)

    def render(self, i):
        os.makedirs(self.carpeta, exist_ok=True)
        out = os.path.join(self.carpeta, f"escena_{i + 1}.mp4")
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{D.W}x{D.H}", "-r",
                              str(D.FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", out],
                             stdin=subprocess.PIPE)
        for f in range(int(self.dur * D.FPS)):
            p.stdin.write(self.cuadro(i, f / D.FPS))
        p.stdin.close()
        p.wait()
        return out

    def hoja(self, sel=None, tiempos=None):
        tiempos = tiempos or [self.dur * k for k in (.14, .34, .54, .74, .94)]
        idx = sel or range(len(self.escenas))
        filas = [[Image.frombytes("RGB", (D.W, D.H), self.cuadro(i, tt)).resize((384, 216)) for tt in tiempos] for i in idx]
        hh = Image.new("RGB", (384 * len(tiempos), 216 * len(filas)))
        for r, fila in enumerate(filas):
            for c, im in enumerate(fila):
                hh.paste(im, (c * 384, r * 216))
        out = os.path.join(AQUI, f"hoja_{self.nombre}.jpg")
        hh.save(out, quality=88)
        print(out)

    def unir(self):
        rutas = [os.path.join(self.carpeta, f"escena_{i + 1}.mp4") for i in range(len(self.escenas))]
        args, fc, prev = [], [], "[v0]"
        for i, r in enumerate(rutas):
            args += ["-i", r]
            fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={D.FPS},settb=AVTB[v{i}]")
        largo = self.dur
        for i in range(1, len(rutas)):
            fc.append(f"{prev}[v{i}]xfade=transition={self.trans[i - 1]}:duration={self.tx}:offset={largo - self.tx:.3f}[x{i}]")
            largo += self.dur - self.tx
            prev = f"[x{i}]"
        salida = os.path.join(AQUI, f"{self.nombre}_mudo.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *args, "-filter_complex", ";".join(fc), "-map", prev, "-c:v", "libx264",
                        "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", salida], check=True)
        return salida

    def inicios(self):
        return [i * (self.dur - self.tx) for i in range(len(self.escenas))]

    def main(self, argv):
        arg = argv[1] if len(argv) > 1 else ""
        if arg == "hoja":
            self.hoja([int(x) - 1 for x in argv[2].split(",")] if len(argv) > 2 else None)
        elif arg.isdigit():
            print(self.render(int(arg) - 1))
        elif arg == "unir":
            print(self.unir())
        else:
            with Pool(int(os.environ.get("PROCS", "8"))) as pool:
                pool.map(self.render, range(len(self.escenas)))
            print(self.unir())


def mezclar_audio(kit, ev, musica, salida, vol_mus=.32):
    """Música + SFX (ev = [(escena, segundo, sonido, volumen)]) sobre el video mudo del kit."""
    import numpy as np
    from audio import SFX, SR, W1, W2, W3, leer
    ini = kit.inicios()
    total = ini[-1] + kit.dur
    ev = list(ev) + [(i, -.35, [W1, W2, W3][i % 3], .55) for i in range(1, len(kit.escenas))]
    n = int((total + .5) * SR)
    mix = np.zeros((n, 2), np.float32)
    mus = leer(musica)[: n]
    env = np.ones(len(mus), np.float32)
    fi, fo = int(.8 * SR), int(2.5 * SR)
    env[:fi] = np.linspace(0, 1, fi)
    fin = min(len(mus), int(total * SR))
    env[fin - fo:fin] = np.linspace(1, 0, fo)
    env[fin:] = 0
    mix[: len(mus)] += mus * env[:, None] * vol_mus
    cache = {}
    for esc, t, son, vol in ev:
        if son not in cache:
            cache[son] = leer(f"{SFX}/{son}.mp3")
        s = cache[son]
        p = int((ini[esc] + t) * SR)
        if p < 0 or p >= n:
            continue
        m = min(len(s), n - p)
        mix[p:p + m] += s[:m] * vol
    pico = np.abs(mix).max()
    if pico > .95:
        mix *= .95 / pico
    raw = os.path.join(AQUI, f"_audio_{kit.nombre}.f32")
    mix.astype(np.float32).tofile(raw)
    out = os.path.join(AQUI, salida)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(AQUI, f"{kit.nombre}_mudo.mp4"), "-f", "f32le", "-ac", "2",
                    "-ar", str(SR), "-i", raw, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(raw)
    print(out, f"{total:.1f} s")
