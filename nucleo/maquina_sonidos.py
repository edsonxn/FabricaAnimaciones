"""Sonidos de la Máquina (4-dic-2026, pedido del usuario: «efectos de sonido satisfactorios cada que inicie o termine un
trabajo en la CPU o en la GPU, con diferentes sonidos, para saber por el oído cuánto se trabaja y cuánto se ha terminado»).

Se sintetizan aquí (numpy, sin archivos de fuera) y se tocan por las bocinas de la PC desde el monitor del panel, en un
hilo aparte y en fila (uno tras otro, nunca encimados):
  inicio_cpu  dos golpes de marimba hacia arriba         inicio_gpu  barrido grave y cálido que sube + campanita
  fin_cpu     campanas do-mi-sol                          fin_gpu     arpegio la mayor con destello agudo
  todo_listo  arpegio lento de séptima mayor (ya no queda nada trabajando)
El tono dice cuánto hay: el inicio sube un tono por cada trabajo que ya corre; el fin baja según cuántos quedan.

Prueba:  python nucleo/maquina_sonidos.py            (toca todos)
"""
import collections
import json
import os
import threading
import time
import wave

import numpy as np

SR = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
DIR = os.path.join(AQUI, "datos", "maquina", "sonidos")
AJUSTES = os.path.join(AQUI, "datos", "maquina", "sonidos.json")
REGISTRO = os.path.join(AQUI, "datos", "maquina", "sonidos.log")      # qué sonó y cuándo
PICO = 0.32                                              # volumen: suave, por debajo de la voz del Profeta


def _env(n, ataque=0.004, caida=1.0):
    t = np.arange(n) / SR
    e = np.exp(-t / max(0.02, caida / 4.6))              # cae ~40 dB en `caida` s
    a = int(ataque * SR)
    if a > 0:
        e[:a] *= np.linspace(0, 1, a)
    return e


def _campana(f, dur=1.2, amp=1.0):
    """Campana suave: parciales casi armónicos que se apagan antes cuanto más agudos."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for k, (m, a) in enumerate(((1, 1.0), (2.0, 0.42), (3.01, 0.2), (4.17, 0.09), (5.43, 0.04))):
        y += a * np.sin(2 * np.pi * f * m * t) * _env(n, 0.003, dur / (1 + 0.6 * k))
    return amp * y


def _marimba(f, dur=0.45, amp=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) * _env(n, 0.002, dur) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * _env(n, 0.001, dur * 0.25)
    return amp * y


def _barrido(f0, f1, dur=0.38, amp=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** np.clip(t / (dur * 0.6), 0, 1)
    fase = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(fase) + 0.3 * np.sin(2 * fase) + 0.12 * np.sin(3 * fase)
    e = np.minimum(1, t / 0.06) * np.exp(-np.maximum(0, t - dur * 0.45) / (dur * 0.25))
    return amp * y * e


def _mezclar(partes, cola=0.6):
    fin = max(int(t * SR) + len(y) for t, y in partes) + int(cola * SR)
    out = np.zeros(fin)
    for t, y in partes:
        i = int(t * SR)
        out[i:i + len(y)] += y
    sal = out.copy()                                     # un poco de sala: ecos cortos que se apagan
    for d, g in ((0.043, 0.28), (0.071, 0.2), (0.113, 0.14), (0.167, 0.09), (0.241, 0.05)):
        k = int(d * SR)
        sal[k:] += g * out[:-k]
    sal *= PICO / max(1e-9, np.abs(sal).max())
    return sal


def _st(semis):
    return 2 ** (semis / 12)


def sintetizar(nombre, nivel=0):
    """nivel: inicio = trabajos que ya corrían (sube 2 semitonos c/u, tope 5); fin = los que quedan (baja)."""
    s = _st(2 * min(5, nivel)) if nombre.startswith("inicio") else _st(-min(5, nivel))
    if nombre == "inicio_cpu":
        return _mezclar([(0, _marimba(784 * s, 0.4)), (0.085, _marimba(1175 * s, 0.5, 0.9))], 0.3)
    if nombre == "inicio_gpu":
        return _mezclar([(0, _barrido(196 * s, 392 * s, 0.42, 0.9)), (0.05, _barrido(294 * s, 587 * s, 0.4, 0.45)),
                         (0.3, _campana(784 * s, 0.7, 0.55))], 0.4)
    if nombre == "fin_cpu":
        return _mezclar([(0, _campana(1047 * s, 1.1, 0.8)), (0.075, _campana(1319 * s, 1.1, 0.75)),
                         (0.15, _campana(1568 * s, 1.3, 0.85))], 0.5)
    if nombre == "fin_gpu":
        return _mezclar([(0, _campana(880 * s, 1.4, 0.75)), (0.07, _campana(1109 * s, 1.4, 0.7)),
                         (0.14, _campana(1319 * s, 1.4, 0.7)), (0.21, _campana(1760 * s, 1.6, 0.8)),
                         (0.34, _campana(3520 * s, 0.6, 0.22)), (0.4, _campana(4186 * s, 0.5, 0.15))], 0.6)
    if nombre == "todo_listo":
        notas = (523, 659, 784, 988, 1047)
        partes = [(0.13 * i, _campana(f, 2.0, 0.7)) for i, f in enumerate(notas)]
        partes.append((0, 0.25 * _barrido(131, 131, 1.6, 1.0)))       # colchón grave
        return _mezclar(partes, 0.8)
    raise ValueError(nombre)


def archivo(nombre, nivel=0):
    os.makedirs(DIR, exist_ok=True)
    ruta = os.path.join(DIR, f"{nombre}_{nivel}.wav")
    if not os.path.exists(ruta):
        y = (sintetizar(nombre, nivel) * 32767).astype("<i2")
        with wave.open(ruta + ".tmp", "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(y.tobytes())
        os.replace(ruta + ".tmp", ruta)
    return ruta


def ajustes():
    try:
        with open(AJUSTES, encoding="utf-8") as f:
            return dict({"on": True}, **json.load(f))
    except (OSError, ValueError):
        return {"on": True}


def guardar_ajustes(**kw):
    a = ajustes()
    a.update(kw)
    os.makedirs(os.path.dirname(AJUSTES), exist_ok=True)
    with open(AJUSTES, "w", encoding="utf-8") as f:
        json.dump(a, f)
    return a


class Reproductor:
    """Fila de sonidos en su propio hilo: uno tras otro; si se juntan muchos, se quedan los últimos."""

    def __init__(self):
        self.cola = collections.deque(maxlen=4)
        self.ev = threading.Event()
        self.hilo = threading.Thread(target=self._correr, daemon=True, name="maquina-sonidos")
        self.hilo.start()

    def tocar(self, nombre, nivel=0):
        if self.cola and self.cola[-1] == (nombre, nivel):
            return
        self.cola.append((nombre, nivel))
        self.ev.set()

    def _correr(self):
        import winsound
        while True:
            self.ev.wait()
            self.ev.clear()
            while self.cola:
                nombre, nivel = self.cola.popleft()
                try:
                    winsound.PlaySound(archivo(nombre, nivel), winsound.SND_FILENAME | winsound.SND_NODEFAULT)
                    with open(REGISTRO, "a", encoding="utf-8") as f:
                        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {nombre} {nivel}\n")
                except Exception:                        # noqa: BLE001  (sin bocinas o archivo raro: en silencio)
                    pass
                time.sleep(0.12)


if __name__ == "__main__":
    import winsound
    for nm, nv in (("inicio_cpu", 0), ("inicio_cpu", 2), ("inicio_gpu", 0), ("fin_cpu", 1), ("fin_gpu", 0), ("todo_listo", 0)):
        print(nm, nv)
        winsound.PlaySound(archivo(nm, nv), winsound.SND_FILENAME)
        time.sleep(0.35)
