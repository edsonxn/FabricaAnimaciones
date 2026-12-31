# -*- coding: utf-8 -*-
"""Arma sfx/demo_*.mp3 con los sonidos ORIGINALES del juego (assets del launcher instalado) para las `pausas` del guion.
Cada pieza = [(archivo, velocidad, segundo, volumen)]. Pico a −3 dB. python -X utf8 sonidos_demo.py"""
import os, json, subprocess
import numpy as np, soundfile as sf
A = os.path.dirname(os.path.abspath(__file__)); SR = 48000
B = os.path.expandvars(r"%APPDATA%/.minecraft/assets")
O = json.load(open(B + "/indexes/27.json"))["objects"]
nota = lambda n: 2 ** ((n - 12) / 12)                      # el tono de un note block (0-24), como en el motor del juego
W, S = "mob/warden/", "block/sculk_shrieker/"
come = [(f"random/eat{1 + i % 3}.ogg", v, .19 * i, 1) for i, v in enumerate((1, 1.08, .95, 1.05, .98, 1.1, .97))]
D = {
    "demo_comer": come + [("random/burp.ogg", 1, 1.42, .5)],
    "demo_grito": [(S + "shriek2.ogg", 1, 0, 1)],
    "demo_sale": [(W + "emerge.ogg", 1, 0, 1), (W + "heartbeat_1.ogg", 1, .5, 1.2), (W + "heartbeat_2.ogg", 1, 1.5, 1.2)],
    "demo_puerta": [("block/sculk_sensor/sculk_clicking1.ogg", 1, 0, .8), ("tile/piston/in.ogg", 1, .7, 1), ("tile/piston/in.ogg", .97, .74, 1)],
    "demo_comer_abre": come[:5] + [("block/sculk_sensor/sculk_clicking2.ogg", 1, .75, .8), ("tile/piston/in.ogg", 1, 1.3, 1), ("tile/piston/in.ogg", .97, 1.34, 1)],
    "demo_timbre": [("random/click.ogg", .8, 0, .5), ("note/icechime.ogg", nota(0), .12, 1), ("note/icechime.ogg", nota(0), .85, 1)],
    "demo_warden": [(W + "ambient_4.ogg", 1, 0, 1), (W + "heartbeat_1.ogg", 1, .3, 1), (W + "heartbeat_3.ogg", 1, 1.4, 1), (W + "heartbeat_4.ogg", 1, 2.4, 1)],
    "demo_final": [(W + "sniff_1.ogg", 1, 0, 1), (W + "step_1.ogg", 1, 1.6, 1), (W + "step_3.ogg", 1, 2.2, 1.2)],
    "ocho_notas": [("note/icechime.ogg", nota(n), .24 * i, 1) for i, n in enumerate((6, 8, 10, 11, 13, 15, 17, 18))],
    "portal_abre": [("block/end_portal/endportal.ogg", 1, 0, 1)], "cofre": [("random/chestopen.ogg", 1, 0, 1)],
    "piston": [("tile/piston/out.ogg", 1, 0, 1)], "sensor": [("block/sculk_sensor/sculk_clicking3.ogg", 1, 0, 1)],
    "pasos_lana": [(f"step/cloth{i + 1}.ogg", 1, .42 * i, 1) for i in range(4)],
}


def lee(rel, v):
    h = O["minecraft/sounds/" + rel]["hash"]
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{B}/objects/{h[:2]}/{h}", "-ac", "2", "-af", f"aresample={SR},asetrate={int(SR * v)},aresample={SR}",
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2)


for n, ps in D.items():
    xs = [(int(t * SR), lee(f, v) * g) for f, v, t, g in ps]
    out = np.zeros((max(a + len(x) for a, x in xs), 2), np.float32)
    for a, x in xs: out[a:a + len(x)] += x
    e = np.abs(out).max(1); fin = np.nonzero(e > .01 * e.max())[0][-1] + int(.05 * SR); out = out[:fin]
    out *= 10 ** (-3 / 20) / np.abs(out).max()
    w = os.path.join(A, "sfx", "_t.wav"); sf.write(w, out, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-b:a", "256k", os.path.join(A, "sfx", n + ".mp3")], check=True); os.remove(w)
    print(f"{n:18} {len(out) / SR:.2f} s")
