# -*- coding: utf-8 -*-
"""Clips reales (yt-dlp, 1080p máx.). Uso: python _clips.py [nombre…]  ·  CREDITO = rótulo «VIDEO: …» de cada clip.
Ids de datos.md § 5 (comprobados con yt-dlp -J el 19-dic-2026). Sección = '*inicio-fin' en segundos o None (entero)."""
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CL = {
    # vuelo 16 (21-dic-2026). Tramos en h264 cortados de v16 / v16rr: asc = 20 s, sep = 168 s, cap = 384 s, orb = 534 s de v16
    "v16": ("p4PIplDxSOo", None), "v16nyp": ("Q8Ss2gPLPtE", None), "v16rr": ("XnAk9L92S1k", None),
    "asc": ("p4PIplDxSOo", None), "sep": ("p4PIplDxSOo", None), "cap": ("p4PIplDxSOo", None), "orb": ("p4PIplDxSOo", None),
    "rr": ("XnAk9L92S1k", None),
    # regreso y captura de la S43 (22-dic). nav = Outer Space desde 72 s (T+22:31:01); pla/baj/cos/col = iD2bt7YtwTQ desde 170 / 744 / 1186 / 1494 s
    "nav": ("Fuq_gpaKVoI", None), "pla": ("iD2bt7YtwTQ", None), "baj": ("iD2bt7YtwTQ", None), "cos": ("iD2bt7YtwTQ", None), "col": ("iD2bt7YtwTQ", None),
    # capturas anteriores del propulsor
    "f5": ("hI9HQfCAw64", None),              # SpaceX «Starship's Fifth Flight Test» (captura B12 ~140 s)
    "f5v": ("b28zbsnk-48", "*190-470"),       # VideoFromSpace vuelo 5 (regreso 202, captura 444)
    "f5a": ("nVNIoQUcFI4", None),             # AP: captura del vuelo 5 (1:16)
    "f6": ("CMGiNKcVSek", None),              # SpaceX «Starship's Sixth Flight Test» (aborto, B13 al mar)
    "f7": ("Pn6e1O5bEyA", None),              # SpaceX «Starship's Seventh Flight Test» (captura B14)
    "f8": ("_YYGHhHmNtQ", "*395-480"),        # VideoFromSpace vuelo 8 (captura B15 ~308 s)
    # vuelo 15
    "b22": ("RHY66XujZ90", "*180-385"),       # VideoFromSpace vuelo 15: regreso del B22 y caída al golfo (368 s)
    "s42": ("KlA__XTH0ro", None),             # VideoFromSpace: captura de la S42 con cámaras a bordo y drones
    "s42n": ("fAGdYMJDqGk", "*90-300"),       # NASASpaceflight: S42 todos los ángulos (aborto B22 129, captura 240)
    # B23 y S43 en diciembre
    "b23": ("RUBg4NOvGo8", "*20-260"),        # NASASpaceflight: B23 en el Pad 2 (30) y encendido estático (121)
    "s43": ("90X_6UHmEdM", "*20-240"),        # NASASpaceflight: S43 a Massey's (30), 1 motor (190), 6 motores (219)
    # documental oficial
    "dp": ("ySV9CaDPTak", None),              # SpaceX «Starship - Don't Panic» (19-dic-2026)
}
_C = {"asc": "SPACEX", "sep": "SPACEX", "cap": "SPACEX", "orb": "SPACEX", "v16": "SPACEX", "v16nyp": "SPACEX / NEW YORK POST",
      "v16rr": "ROCKET RANCH / VIDEOFROMSPACE", "rr": "ROCKET RANCH / VIDEOFROMSPACE",
      "f5": "SPACEX", "f5a": "SPACEX / AP", "f5v": "SPACEX / VIDEOFROMSPACE", "f6": "SPACEX", "f7": "SPACEX", "f8": "SPACEX / VIDEOFROMSPACE", "b22": "SPACEX / VIDEOFROMSPACE",
      "s42n": "NASASPACEFLIGHT", "s42": "SPACEX / VIDEOFROMSPACE", "b23": "NASASPACEFLIGHT",
      "s43": "NASASPACEFLIGHT", "dp": "SPACEX"}
CREDITO = {k: _C.get(k, "SPACEX") for k in CL}

if __name__ == "__main__":
    os.makedirs(os.path.join(AQUI, "clips"), exist_ok=True)
    pedidos = sys.argv[1:] or list(CL)
    for nom in pedidos:
        vid, sec = CL[nom]
        dest = os.path.join(AQUI, "clips", nom + ".mp4")
        if os.path.exists(dest):
            continue
        cmd = ["yt-dlp", "-q", "--no-warnings", "-f", "bv*[height<=1080][ext=mp4]+ba[ext=m4a]/b[height<=1080]",
               "--merge-output-format", "mp4", "-o", dest, f"https://www.youtube.com/watch?v={vid}"]
        if sec:
            cmd[1:1] = ["--download-sections", sec, "--force-keyframes-at-cuts"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print(nom, "OK" if os.path.exists(dest) else "FALLÓ " + (r.stderr or "")[-200:], flush=True)
