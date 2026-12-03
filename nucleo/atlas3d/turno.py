# -*- coding: utf-8 -*-
"""Turno de GPU compartido entre sesiones (regla de coordinación, 2-dic-2026): espera a que no corra ningún render del
kit (atlas3d/render.py), `fab.py … video/final/voz/todo/seleccionar` (y tts_select, 3-dic), montaje de un video (videos/<v>/montaje.py), reescalar ni
whisper de OTRA sesión, y entonces corre los comandos dados, uno tras otro. Nunca mata nada: solo espera.

  python nucleo/atlas3d/turno.py --yo <video> "<comando 1>" ["<comando 2>" ...]

--yo <video>: no cuenta como «ocupado» lo que lleve ese nombre en su línea de comandos (lo propio).
Cede el paso: exige 15 s seguidos de GPU libre, así otra sesión que ya esperaba (2 lecturas libres) arranca primero.
"""
import re
import subprocess
import sys
import time

PATRON = re.compile(r"atlas3d[\\/]render\.py|fab\.py\s+\S+\s+(video|final|voz|todo|seleccionar)\b|tts_select|reescalar\.py|_voz\.py|[\\/]voz\.py"
                    r"|whisper|videos[\\/][^\\/\s\"]+[\\/]montaje\.py|videos[\\/][^\\/\s\"]+[\\/]codigo[\\/]render\.py", re.I)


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
    for cmd in a:
        esperar(yo)
        print(">>", time.strftime("%H:%M:%S"), cmd, flush=True)
        r = subprocess.run(cmd, shell=True)
        if r.returncode:
            print("FALLÓ", r.returncode, cmd, flush=True)
            sys.exit(r.returncode)
    print("LISTO", time.strftime("%H:%M:%S"), flush=True)
