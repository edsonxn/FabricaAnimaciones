# -*- coding: utf-8 -*-
"""Espera su TURNO de GPU y corre los comandos dados, uno tras otro (regla de coordinación entre sesiones, 2-dic):
no arranca mientras corra otro render del kit (atlas3d/render.py), un `fab.py … video/final/voz/todo`, un montaje de
OTRO video (videos/<otro>/montaje.py), reescalar o whisper. Nunca mata nada: solo espera.
  python videos/_atlas_tamriel/_turno.py "<comando 1>" ["<comando 2>" ...]
"""
import re
import subprocess
import sys
import time

PATRON = re.compile(r"atlas3d[\\/]render\.py|fab\.py\s+\S+\s+(video|final|voz|todo)\b|reescalar\.py|_voz\.py|[\\/]voz\.py|whisper"
                    r"|videos[\\/][^\\/\s\"]+[\\/]montaje\.py", re.I)


def ocupado():
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | ForEach-Object { $_.CommandLine }"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    return [l.strip() for l in out.splitlines()
            if PATRON.search(l) and "_turno.py" not in l and "_atlas_tamriel" not in l]


def esperar():
    libres = 0
    while libres < 2:
        o = ocupado()
        if o:
            libres = 0
            print("  espero GPU:", o[0][:140], flush=True)
            time.sleep(10)
        else:
            libres += 1
            time.sleep(3)


if __name__ == "__main__":
    for cmd in sys.argv[1:]:
        esperar()
        print(">>", time.strftime("%H:%M:%S"), cmd, flush=True)
        r = subprocess.run(cmd, shell=True)
        if r.returncode:
            print("FALLÓ", r.returncode, cmd, flush=True)
            sys.exit(r.returncode)
    print("LISTO", time.strftime("%H:%M:%S"), flush=True)
