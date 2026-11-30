# -*- coding: utf-8 -*-
"""Clip de cada beat (medios/scene-NNN.mp4) cortado de las fuentes locales. En este video el FX `video` de efectos.py cubre los
video entero sin huecos, así que estos clips solo sirven para el Montaje del panel y el chequeo: van a 640x360, sin audio, para no gastar
disco (C: anda corto). python videos/lol_chovy_solo/medios_locales.py [--rehacer]"""
import json
import os
import subprocess
import sys

D = os.path.dirname(os.path.abspath(__file__))
FF = r"C:\ffmpeg\bin\ffmpeg.exe"
PROBE = r"C:\ffmpeg\bin\ffprobe.exe"
P = os.path.join(D, "medios", "_fuente")


def dur(r):
    s = subprocess.run([PROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", r], capture_output=True, text=True)
    return float(s.stdout.strip() or 0)


def main():
    """el clip de cada beat sale del FX `video` de efectos.py que lo cubre (misma fuente, mismo segundo)"""
    rehacer = "--rehacer" in sys.argv
    sys.path[:0] = [D, os.path.join(D, "..", "..", "nucleo")]
    import efectos
    beats = json.load(open(os.path.join(D, "beats.json"), encoding="utf-8"))
    vids = [f for f in efectos.FX if f.get("tipo") == "video"]
    hechos, faltan = 0, []
    for b in beats:
        mid = (b["t0"] + b["t1"]) / 2
        f = next((f for f in vids if f["de"] <= mid < f["a"]), None)
        out = os.path.join(D, "medios", b["id"] + ".mp4")
        if f is None or not os.path.exists(f["ruta"]):      # beat sobre fondo animado (sin VOD): el escenario, solo para el Montaje
            f = dict(ruta=os.path.join(D, "medios", "_fuente", "f_30650.mp4"), desde=0.0, de=b["t0"], vel=1)
            faltan.append(b["id"])
        if os.path.exists(out) and not rehacer:
            continue
        L = b["t1"] - b["t0"] + .4
        s0 = max(0.0, f["desde"] + max(0.0, f.get("vel", 1) or 0) * (b["t0"] - f["de"]))
        subprocess.run([FF, "-y", "-loglevel", "error", "-ss", f"{s0:.2f}", "-i", f["ruta"], "-t", f"{L:.2f}", "-an", "-vf",
                        "scale=640:360,fps=30,tpad=stop_mode=clone:stop_duration=30", "-t", f"{L:.2f}",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", "-pix_fmt", "yuv420p", out], check=True)
        hechos += 1
    print(f"{hechos} clips cortados · sin fuente: {' '.join(faltan) or '—'}")


if __name__ == "__main__":
    main()
