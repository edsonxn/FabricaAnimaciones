# -*- coding: utf-8 -*-
"""Sonido 8-bit de la muestra C, SINTETIZADO por código (30-nov-2026): efectos chiptune (onda cuadrada, triángulo y
ruido tipo consola) y una cumbia chiptune original (Am-G-F-E, bajo en triángulo, güiro de ruido, acordeón cuadrado a
contratiempo). Escribe sfx/c_*.wav. uso: python sonido_c.py"""
import os
import wave

import numpy as np

SR = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "sfx")
rng = np.random.default_rng(3)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def N(nombre):  # 'A4', 'C#5'
    nn = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    s = 1 if "#" in nombre else 0
    return 12 * (int(nombre[-1]) + 1) + nn[nombre[0]] + s


def tt(d):
    return np.arange(int(d * SR)) / SR


def cuadrada(f, d, duty=0.5):
    t = tt(d)
    fase = np.cumsum(np.broadcast_to(f, t.shape) / SR) if np.ndim(f) else t * f
    return np.where((fase % 1) < duty, 1.0, -1.0)


def triangulo(f, d):
    t = tt(d)
    fase = np.cumsum(np.broadcast_to(f, t.shape) / SR) if np.ndim(f) else t * f
    return 2 * np.abs(2 * (fase % 1) - 1) - 1


def ruido(d, tasa=8000):
    n = int(d * SR)
    paso = max(1, SR // tasa)
    v = rng.uniform(-1, 1, n // paso + 2)
    return np.repeat(v, paso)[:n]


def env(n, a=0.004, dec=6.0, d=None):
    t = np.arange(n) / SR
    e = np.exp(-t * dec)
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def guardar(nombre, x, gan=0.5):
    x = np.clip(x * gan, -1, 1)
    y = (x * 32000).astype(np.int16)
    with wave.open(os.path.join(OUT, nombre + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())


def notas(seq, onda=cuadrada, duty=0.5, dec=5.0):
    partes = []
    for m, d in seq:
        if m is None:
            partes.append(np.zeros(int(d * SR))); continue
        x = onda(hz(m), d, duty) if onda is cuadrada else onda(hz(m), d)
        partes.append(x * env(len(x), dec=dec))
    return np.concatenate(partes)


def efectos():
    # moneda / migaja
    guardar("c_moneda", notas([(N("B5"), 0.06), (N("E6"), 0.32)], duty=0.5, dec=7))
    # salto: barrido hacia arriba
    d = 0.2; f = np.linspace(280, 900, int(d * SR)); x = cuadrada(f, d, 0.25)
    guardar("c_salto", x * env(len(x), dec=9))
    # boing del toldo: barrido con vibrato
    d = 0.6; t = tt(d); f = 180 + 520 * (1 - np.exp(-t * 6)) + 60 * np.sin(2 * np.pi * 14 * t); x = cuadrada(f, d, 0.5)
    guardar("c_boing", x * env(len(x), dec=4))
    # papita (power-up): arpegio doble
    seq = [(N(n), 0.045) for n in ["C5", "E5", "G5", "C6", "E5", "G5", "C6", "E6"]]
    guardar("c_power", notas(seq, duty=0.25, dec=3))
    # tortilla +500: fanfarria
    seq = [(N("G5"), 0.08), (N("C6"), 0.08), (N("E6"), 0.08), (N("G6"), 0.32), (None, 0.04), (N("E6"), 0.08), (N("G6"), 0.45)]
    guardar("c_bonus", notas(seq, duty=0.5, dec=3))
    # agáchate: barrido hacia abajo
    d = 0.16; f = np.linspace(700, 220, int(d * SR)); x = cuadrada(f, d, 0.5)
    guardar("c_agacha", x * env(len(x), dec=8))
    # +100 al pasar: dos notitas
    guardar("c_cien", notas([(N("E6"), 0.06), (N("A6"), 0.18)], duty=0.25, dec=8))
    # picotazo: clic de ruido
    x = ruido(0.05, 16000); guardar("c_pico", x * env(len(x), dec=60), 0.4)
    # PLAF: golpe grave + ruido
    d = 0.45; t = tt(d); golpe = np.sin(2 * np.pi * np.cumsum(np.linspace(140, 45, len(t))) / SR) * np.exp(-t * 9)
    x = golpe * 1.2 + ruido(d, 6000) * np.exp(-t * 14) * 0.8
    guardar("c_plaf", x, 0.7)
    # motor del coche que arranca
    d = 1.6; t = tt(d); f = 55 + 70 * np.clip(t / 1.2, 0, 1); x = cuadrada(f, d, 0.3) * (0.7 + 0.3 * np.sin(2 * np.pi * 18 * t))
    x *= np.minimum(1, t / 0.05) * np.exp(-np.maximum(0, t - 1.0) * 3)
    guardar("c_motor", x, 0.32)
    # inicio de nivel
    seq = [(N("C5"), 0.1), (N("E5"), 0.1), (N("G5"), 0.1), (N("C6"), 0.1), (None, 0.06), (N("G5"), 0.1), (N("C6"), 0.4)]
    guardar("c_inicio", notas(seq, duty=0.5, dec=3))
    # nivel superado (jingle de victoria, melodía + bajo)
    mel = [("E5", .12), ("G5", .12), ("C6", .12), ("E6", .24), ("D6", .12), ("C6", .12), ("D6", .12), ("E6", .12), ("G6", .5)]
    bajo = [("C3", .36), ("G3", .36), ("C3", .36), ("C4", .5)]
    a = notas([(N(n), d) for n, d in mel], duty=0.5, dec=2.5)
    b = np.concatenate([triangulo(hz(N(n)), d) * env(int(d * SR), dec=2) for n, d in bajo])
    m = np.zeros(max(len(a), len(b))); m[:len(a)] += a * 0.6; m[:len(b)] += b * 0.8
    guardar("c_victoria", m, 0.6)
    # -500: wah wah wah waaah
    partes = []
    for n, d in [("G4", .28), ("F#4", .28), ("F4", .28), ("E4", .9)]:
        t = tt(d); f = hz(N(n)) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t) * (t > 0.1)); x = cuadrada(f, d, 0.5)
        e = np.minimum(1, t / 0.02) * (np.exp(-np.maximum(0, t - d + 0.08) * 30)); partes.append(x * e)
    guardar("c_pierde", np.concatenate(partes), 0.38)


def musica(dur=10.2, bpm=100):
    """Cumbia chiptune original: Am – G – F – E, una barra por acorde."""
    ocho = 60 / bpm / 2
    n = int(dur * SR); mix = np.zeros(n)

    def poner(x, t0, g):
        i = int(t0 * SR); j = min(n, i + len(x))
        if i < n: mix[i:j] += x[:j - i] * g

    acordes = [("A2", ["A4", "C5", "E5"]), ("G2", ["G4", "B4", "D5"]), ("F2", ["F4", "A4", "C5"]), ("E2", ["E4", "G#4", "B4"])]
    melodia = [[("E5", 1), ("A5", 1), ("C6", 1), ("A5", 1), ("E5", 2), ("D5", 1), ("C5", 1)],
               [("D5", 1), ("G5", 1), ("B5", 1), ("G5", 1), ("D5", 2), ("C5", 1), ("B4", 1)],
               [("C5", 1), ("F5", 1), ("A5", 1), ("F5", 1), ("C6", 2), ("A5", 1), ("F5", 1)],
               [("E5", 2), ("G#5", 2), ("B5", 2), ("E5", 2)]]
    barra = 8 * ocho
    for k in range(int(dur / barra) + 1):
        t0 = k * barra
        raiz, ac = acordes[k % 4]
        r = N(raiz)
        # bajo de cumbia: raíz (1), quinta (3) con anticipación en el «y» del 2
        for o, m, d in [(0, r, 1.6), (3, r + 7, 0.9), (4, r + 7, 1.6), (7, r, 0.9)]:
            x = triangulo(hz(m), d * ocho); poner(x * env(len(x), dec=4), t0 + o * ocho, 0.55)
        # acordeón a contratiempo (en cada «y»)
        for o in [1, 3, 5, 7]:
            for nn in ac:
                x = cuadrada(hz(N(nn)), 0.6 * ocho, 0.25); poner(x * env(len(x), dec=10), t0 + o * ocho, 0.06)
        # güiro: largo-corto-corto
        for o, d in [(0, 0.9), (1, 0.4), (1.5, 0.4), (2, 0.9), (3, 0.4), (3.5, 0.4), (4, 0.9), (5, 0.4), (5.5, 0.4), (6, 0.9), (7, 0.4), (7.5, 0.4)]:
            x = ruido(d * ocho, 12000); e = np.sin(np.linspace(0, np.pi, len(x))) * (0.6 + 0.4 * (np.arange(len(x)) % 400 < 200))
            poner(x * e, t0 + o * ocho, 0.1)
        # caja en 2 y 4
        for o in [2, 6]:
            x = ruido(0.12, 9000); poner(x * env(len(x), dec=25), t0 + o * ocho, 0.22)
        # melodía (entra en la segunda vuelta… no: desde la primera, es corto)
        tm = t0
        for nn, d in melodia[k % 4]:
            x = cuadrada(hz(N(nn)), d * ocho * 0.92, 0.5); poner(x * env(len(x), dec=3.5), tm, 0.17); tm += d * ocho
    f = np.minimum(1, np.arange(n) / (0.05 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.3 * SR))
    guardar("c_musica", mix * f, 0.9)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    efectos()
    musica()
    print("ok", sorted(x for x in os.listdir(OUT) if x.startswith("c_")))
