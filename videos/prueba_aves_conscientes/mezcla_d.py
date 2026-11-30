# -*- coding: utf-8 -*-
"""Mezcla de la muestra D «La parvada» (óleo). Todo reutilizado: biblioteca + sfx de la muestra A; nada de API.
La parvada se arma encimando el mismo aleteo de palomas varias veces con otra velocidad."""
import os
import subprocess
from comun import mezclar, SAL

S = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")
f = lambda n: os.path.join(S, n + ".mp3")
MUS = r"E:\FabricaAnimaciones\musica_biblioteca\ballena_estomago__lyria_tramo1.mp3"
PAL, ALETEO = "got_joffrey__palomas.mp3", "wow_estofado_poniente__aleteo.mp3"
rate = lambda r: f"asetrate=48000*{r},aresample=48000"

mudo = os.path.join(SAL, "c_d_parvada_mudo.mp4")
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mudo],
                           capture_output=True, text=True).stdout)
# la música respira: baja al frenar (5.0-6.3) y casi calla en la mirada seca a cámara (10.7-11.6)
vol = "volume='if(between(t,5.0,6.2),0.3,if(between(t,10.65,11.7),0.12,1))':eval=frame"
pistas = [
    (f("tarde"), 0, -12, f"afade=t=in:d=0.6,afade=t=out:st={dur - 0.8}:d=0.8"),
    (MUS, 0, -15, f"{vol},afade=t=in:d=1.0,afade=t=out:st={dur - 1.0}:d=1.0"),
    # la parvada da vueltas (lejos → dentro)
    (PAL, 0.0, -16, rate(0.92)), (PAL, 1.6, -15, rate(1.05)), (PAL, 2.9, -7, rate(0.97)),
    (PAL, 3.6, -6, rate(1.08)), (ALETEO, 3.4, -9, ""), (PAL, 4.4, -7, rate(0.9)), (ALETEO, 4.7, -10, rate(1.1)),
    # frena: la parvada se le va de largo
    (PAL, 5.0, -10, rate(0.95) + ",afade=t=out:st=0.6:d=1.2"),
    (f("pupila"), 5.08, -7, ""),
    (f("coo_2"), 6.15, -6, ""),
    # planeo y aterrizaje
    (ALETEO, 7.65, -8, ""),
    (f("aterriza"), 8.2, -5, ""),
    (f("coo_feliz"), 8.6, -5, ""),
    (f("campana"), 8.75, -11, ""),
    # ¡llegan todas!
    (f("parvada_llega"), 9.0, -3, ""),
    (PAL, 9.3, -4, rate(1.0)), (PAL, 9.9, -5, rate(0.93)), (ALETEO, 10.0, -6, ""),
    (f("aterriza"), 10.3, -3, ""), (f("aterriza"), 10.46, -4, rate(0.9)),
    (f("coo_1"), 10.55, -5, rate(0.88)),
    (f("tic_ojo"), 12.1, -5, ""),
    # coro de arrullos satisfechos
    (f("coo_1"), 12.3, -11, rate(1.05)), (f("coo_2"), 12.5, -12, rate(0.95)), (f("coo_feliz"), 12.75, -12, rate(1.1)),
    (f("campana"), 12.9, -13, ""),
]
mezclar(mudo, os.path.join(SAL, "c_d_parvada.mp4"), pistas, dur)
print("ok", dur)
