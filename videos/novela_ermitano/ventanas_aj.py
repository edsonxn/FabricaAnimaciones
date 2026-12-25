# -*- coding: utf-8 -*-
"""Las ventanas de misión de «Siete costillas» (Ajolote, 25-dic). python ventanas_aj.py [ermitano espantapajaros nota] → mision/<n>.mov (alfa) · --clip: mision/<n>.mp4 de muestra, montada y con sonido · --dur 7.4 --clic 6.8 --viaje 2: otros tiempos (con UNA ventana)
Textos: `espantapajaros` = PAPEL del libreto (decisión de Edson, 25-dic); las otras dos, literales de misiones_oficiales.md."""
import os, re, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [A, A + "/../../nucleo"]
from mg_mision_juego import capa, video, sonidos
from libreto import PAPEL
def oficial(n):
    s = open(A + "/misiones_oficiales.md", encoding="utf8").read(); b = next(x for x in s.split("\n## ") if f"(n.º {n})" in x); g = lambda r: re.search(r, b).group(1).strip()
    o, *l = g(r"\*\*Objetivos:\*\* (.+)").split(" — "); return dict(fuente=g(r"Fuente: (\S+)"), titulo=g(r"· (.+?) \(n\.º"), texto=g(r"\*\*Descripción:\*\* (.+)"), objetivos=o, lista=l)
V = dict(ermitano=(dict(oficial(165), npc="Elaine Carevin", retrato=A + "/mision/cara_elaine.png"), dict(dur=8.0, acepta=7.2, aviso=0, viaje=2.4), "render/final.mp4", 26),
         espantapajaros=(dict(fuente="libreto.py, PAPEL", titulo=PAPEL[0], texto=PAPEL[1].replace("\n", " "), npc="Abercrombie", retrato=A + "/mision/cara_abercrombie.png"), dict(dur=8.4, acepta=6.4, duda=True, aviso=1.5), "render/choza3.mp4", 20),
         nota=(dict(oficial(160), npc="Abercrombie", retrato=A + "/mision/cara_abercrombie.png"), dict(dur=3.5, acepta=2.8, aviso=0), "render/choza5.mp4", 5))
if __name__ == "__main__":
    a = sys.argv[1:]
    for o, c in (("--dur", "dur"), ("--clic", "acepta"), ("--viaje", "viaje")):
        if o in a: i = a.index(o); v = float(a[i + 1]); del a[i:i + 2]; [V[x][1].__setitem__(c, v) for x in a if x in V]
    for n in [x for x in a if x in V] or V:
        M, k, f, t = V[n]; s = f"{A}/mision/{n}"
        if "--clip" not in a: capa(M, s + ".mov", **k); print(s + ".mov"); continue
        video(M, s + "_mudo.mp4", fondo=f"{A}/{f}", fondo_t=t, **k); S = sonidos(k["acepta"])
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", s + "_mudo.mp4", *sum((["-i", x] for _, x in S), []), "-filter_complex", "".join(f"[{i + 1}]adelay={int(q * 1000)}:all=1[s{i}];" for i, (q, _) in enumerate(S)) + "".join(f"[s{i}]" for i in range(len(S))) + f"amix={len(S)}:normalize=0,apad=whole_dur={k['dur']}[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(k["dur"]), s + ".mp4"], check=True); os.remove(s + "_mudo.mp4"); print(s + ".mp4")
