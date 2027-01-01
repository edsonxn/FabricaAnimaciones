"""Rehace solo set/o_hoja.glb: el envés lleva el «!» amarillo del juego para que no salga en blanco. Correr desde videos/novela_orcos."""
import os, sys
__file__ = os.path.abspath("utileria_o.py"); fin = open("utileria_o.py", encoding="utf-8").read()
exec(compile(fin.split("\nS = Set()")[0], "u", "exec")); i = fin.index("def degrada"); exec(compile(fin[i:fin.index("\nS = Set()", i)], "d", "exec"))
a = fin.index("# hoja de la misión"); b = fin.index('sal(S, "hoja")') + len('sal(S, "hoja")'); t = fin[a:b]
m = 'S.malla(*pagina(1)'; assert t.count(m) == 1
t = t.replace(m, 'd2 = ImageDraw.Draw(P_); [d2.polygon([(256 - w, 110 - o), (256 + w, 110 - o), (256 + w * .5, 400 + o), (256 - w * .5, 400 + o)], fill=f) for w, o, f in ((74, 16, (70, 34, 8)), (54, 0, (255, 206, 30)))]; [d2.ellipse([256 - r, 490 - r, 256 + r, 490 + r], fill=f) for r, f in ((70, (70, 34, 8)), (52, (255, 206, 30)))]; ' + m)
exec(compile(t, "h", "exec"))
