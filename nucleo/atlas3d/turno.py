# -*- coding: utf-8 -*-
"""Turno de GPU compartido entre sesiones (regla de coordinación, 2-dic-2026): espera a que no corra ningún render del
kit (atlas3d/render.py), `fab.py … video/final/voz/todo/seleccionar` (y tts_select, 3-dic), montaje de un video (videos/<v>/montaje.py), reescalar ni
whisper de OTRA sesión, y entonces corre los comandos dados, uno tras otro. Nunca mata nada: solo espera.

  python nucleo/atlas3d/turno.py --yo <video> "<comando 1>" ["<comando 2>" ...]

--yo <video>: no cuenta como «ocupado» lo que lleve ese nombre en su línea de comandos (lo propio).
Cede el paso: exige 15 s seguidos de GPU libre, así otra sesión que ya esperaba (2 lecturas libres) arranca primero.
Cola visible (3-dic-2026): anota su estado en nucleo/datos/maquina/cola/turno_<pid>.json (qué comando corre, cuáles
esperan y a quién) para la pestaña «⚡ Máquina» del panel (nucleo/maquina.py); lo borra al terminar. Solo escribe ahí.
"""
import json
import os
import re
import subprocess
import sys
import time

PATRON = re.compile(r"atlas3d[\\/]render\.py|fab\.py\s+\S+\s+(video|final|voz|todo|seleccionar)\b|tts_select|reescalar\.py|_voz\.py|[\\/]voz\.py"
                    r"|whisper|videos[\\/][^\\/\s\"]+[\\/]montaje\.py|videos[\\/][^\\/\s\"]+[\\/]codigo[\\/]render\.py", re.I)
COLA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "datos", "maquina", "cola")
_ESTADO = os.path.join(COLA, f"turno_{os.getpid()}.json")


def anotar(**k):
    """Guarda el estado del turno para el panel. Un fallo aquí nunca detiene el turno."""
    anotar.d.update(k)
    try:
        os.makedirs(COLA, exist_ok=True)
        with open(_ESTADO + ".tmp", "w", encoding="utf-8") as f:
            json.dump(anotar.d, f, ensure_ascii=False)
        os.replace(_ESTADO + ".tmp", _ESTADO)
    except OSError:
        pass


anotar.d = {}


def ocupado(yo):
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ForEach-Object { $_.CommandLine }"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    return [l.strip() for l in out.splitlines()
            if PATRON.search(l) and "turno.py" not in l and not (yo and yo in l)]


def esperar(yo):
    libres = 0
    while libres < 5:
        o = ocupado(yo)
        if o:
            if libres or not esperar.dicho:
                print("  espero GPU:", o[0][:140], flush=True)
                esperar.dicho = True
            if anotar.d.get("espera_a") != o[0][:300]:
                anotar(espera_a=o[0][:300])
            libres = 0
            time.sleep(10)
        else:
            libres += 1
            time.sleep(3)


esperar.dicho = False

if __name__ == "__main__":
    a = sys.argv[1:]
    yo = ""
    if a[:1] == ["--yo"]:
        yo, a = a[1], a[2:]
    anotar(pid=os.getpid(), yo=yo, comandos=a, inicio=time.time(), hechos=[])
    try:
        for i, cmd in enumerate(a):
            anotar(actual=i, estado="esperando", desde_espera=time.time(), espera_a="")
            esperar(yo)
            t0 = time.time()
            anotar(estado="corriendo", desde=t0, espero_s=round(t0 - anotar.d["desde_espera"], 1))
            print(">>", time.strftime("%H:%M:%S"), cmd, flush=True)
            r = subprocess.run(cmd, shell=True)
            anotar(hechos=anotar.d["hechos"] + [dict(i=i, ini=t0, fin=time.time(), rc=r.returncode)])
            if r.returncode:
                print("FALLÓ", r.returncode, cmd, flush=True)
                sys.exit(r.returncode)
        print("LISTO", time.strftime("%H:%M:%S"), flush=True)
    finally:
        try:
            os.remove(_ESTADO)
        except OSError:
            pass
