# -*- coding: utf-8 -*-
"""Con el modo turbo puesto, el render de la fila va primero (30-dic-2026).
Medido: con el procesador al 100 % por scripts sueltos de las sesiones, un render del Atlas bajó de 2,6 a 1,5 cuadros por segundo.
Lo llama `maquina._paso_dentro()` en cada vuelta: lo que lanzan las sesiones FUERA de turno.py (python, ffmpeg y navegadores de prueba) pasa a
prioridad baja, así usa solo lo que el render deja libre. Nunca toca lo de la fila, el panel ni programas del usuario, y no detiene nada.
Se apaga con el turbo; lo ya bajado se queda así hasta que termina (son trabajos cortos)."""
import os
import re

import psutil

COLA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "datos", "maquina", "cola")
SUELTOS = {"python", "ffmpeg", "ffprobe", "node", "msedge", "chrome-headless-shell", "magick"}
BAJA, NORMAL, ALTA = psutil.BELOW_NORMAL_PRIORITY_CLASS, psutil.NORMAL_PRIORITY_CLASS, psutil.ABOVE_NORMAL_PRIORITY_CLASS
_visto = {}                                              # pid -> creado: ya decidido


def turnos():
    try:
        return {int(m.group(1)) for m in (re.match(r"turno_(\d+)\.json$", x) for x in os.listdir(COLA)) if m}
    except OSError:
        return set()


def suelto(pid, padre, base, tur):
    """¿Lo lanzó una sesión de Claude por fuera de la fila?"""
    x, claude, tope = pid, False, pid
    for _ in range(25):
        if x is None:
            break
        if x in tur:
            return False
        claude = claude or base[x] == "claude"
        tope, x = x, padre(x)
    return claude or base[tope] in ("bash", "python")    # Git Bash a veces deja al hijo sin padre


def paso(snap, padre, base, cpu_de):
    tur = turnos() & set(snap)
    for pid in [p for p, c in _visto.items() if p not in snap or snap[p][4] != c]:
        _visto.pop(pid)
    if not tur:
        return 0
    n = 0
    for pid in tur - set(_visto):                        # un turno nacido de un script ya bajado heredaría la prioridad baja: se corrige
        try:
            p = psutil.Process(pid)
            for q in [p] + p.children(recursive=True) if int(p.nice()) == BAJA else []:
                q.nice(NORMAL)
            _visto[pid] = snap[pid][4]
        except (psutil.Error, OSError):
            pass
    for pid, s in snap.items():                          # solo lo que de verdad gasta: el que espera no estorba y puede lanzar un turno
        if base[pid] not in SUELTOS or pid in _visto or cpu_de(pid) < 1.5 or not suelto(pid, padre, base, tur):
            continue
        try:
            p = psutil.Process(pid)
            if int(p.nice()) in (NORMAL, ALTA):
                p.nice(BAJA)
                n += 1
            _visto[pid] = s[4]
        except (psutil.Error, OSError):
            pass
    return n
