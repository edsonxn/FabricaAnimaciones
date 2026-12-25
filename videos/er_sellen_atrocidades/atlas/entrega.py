# -*- coding: utf-8 -*-
"""Escribe atlas/ENTREGA.md: mp4 final, t0-t1 absolutos en el video y huecos exactos de clip real. Lee solo lo que existe en disco."""
import json, os, subprocess
A = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(f"{A}/tomas/_lista.json")); V = json.load(open(f"{A}/tomas/_ventanas.json", encoding="utf-8"))
E = ["# Entrega del Atlas (Gavilán → Tlacuache) · er_sellen_atrocidades", "",
     "Tiempos ABSOLUTOS del video (s), con el `timeline.json` real (1208,25 s). Un hueco = la toma sigue debajo; encima va el clip real de ese tramo exacto.", "",
     "| Toma | mp4 con HUD | t0 | t1 | dura (medida) | huecos de clip real |", "|---|---|---|---|---|---|"]
tot = tap = 0; falta = []
for n, (a, b) in L.items():
    p = f"{A}/final/{n}.mp4"; d = None
    if os.path.exists(p): d = float(subprocess.run([r"C:\ffmpeg\bin\ffprobe.exe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout or 0)
    else: falta.append(n)
    tot += b - a; tap += sum(y - x for x, y, _ in V.get(n, []))
    E.append(f"| {n} | {'`atlas/final/' + n + '.mp4`' if d else 'PENDIENTE'} | {a:.3f} | {b:.3f} | {f'{d:.2f}' if d else '—'} | " + ("<br>".join(f"{x:.2f}–{y:.2f} · {q}" for x, y, q in V.get(n, [])) or "ninguno") + " |")
E += ["", f"Total {tot:.1f} s = {tot / 1208.25:.1%} del video; tapados por clips {tap:.1f} s; a la vista {tot - tap:.1f} s = {(tot - tap) / 1208.25:.1%} (piso 20 %: 241,7 s).", "",
      "- **T3c_catalejo es NUEVA** (no estaba en tu reparto): ocupa p5b_0 desde 178,94 y p5b_1 completa. Entró para llegar al piso de 3D a la vista sin rellenar otras tomas; su hueco es para el clip de Thops contando la acusación.",
      "- Sonidos de cada toma: `atlas/render/<toma>_sfx.json` (los escribe `atlas/sfx_tomas.py`)."]
if falta: E += ["", "**Pendientes de render:** " + ", ".join(falta)]
open(f"{A}/ENTREGA.md", "w", encoding="utf-8").write("\n".join(E) + "\n"); print("\n".join(E))
