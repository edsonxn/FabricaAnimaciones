# -*- coding: utf-8 -*-
"""Arma sfx/demo_*.mp3 con los sonidos ORIGINALES del juego para las `pausas` del guion y sfx/<mob>.mp3 de ambiente.
Cada pieza = [(archivo, velocidad, segundo de inicio)]; velocidad = asetrate (baja tono y ritmo como el motor del juego:
explosión = 0,70 y mecha del creeper = 0,50, ver investigacion.md). Pico a −3 dB. python -X utf8 sonidos_demo.py"""
import os, subprocess
import numpy as np, soundfile as sf
A = os.path.dirname(os.path.abspath(__file__)); K = os.path.join(A, "..", "_kit_atlas3d", "modelos_mc", "sounds"); SR = 48000
D = {
    "demo_phantom": [("mob/phantom/idle5.ogg", 1, 0), ("mob/phantom/idle3.ogg", 1, 1.05)],
    "demo_explosion": [("random/explode1.ogg", 1, 0)],
    "demo_explosion_lenta": [("random/explode1.ogg", .70, 0)],
    "demo_mecha": [("random/fuse.ogg", 1, 0)], "demo_mecha_lenta": [("random/fuse.ogg", .5, 0)],
    "demo_zombie": [("mob/zombie/say3.ogg", 1, 0)],
    "demo_aldeano": [("mob/villager/idle1.ogg", 1, 0), ("mob/villager/idle2.ogg", 1, .75)],
    "demo_loro": [("mob/parrot/idle6.ogg", 1, 0), ("mob/parrot/idle6.ogg", 1, .9)],
    "demo_ghast": [("mob/ghast/moan6.ogg", 1, 0)],
    "demo_ghast_afecto": [("mob/ghast/affectionate_scream.ogg", 1, 0), ("mob/ghast/affectionate_scream.ogg", 1, 1.15)],
    "demo_creaking": [("mob/creaking/creaking_step1.ogg", 1, 0), ("mob/creaking/creaking_step3.ogg", 1, .5), ("mob/creaking/creaking_step4.ogg", 1, 1.0),
                      ("mob/creaking/creaking_idle2.ogg", 1, 1.3)],
    "demo_warden": [("mob/warden/ambient_1.ogg", 1, 0), ("mob/warden/heartbeat_1.ogg", 1, .3), ("mob/warden/heartbeat_2.ogg", 1, 1.2), ("mob/warden/heartbeat_3.ogg", 1, 2.1)],
    "demo_ravager": [("mob/ravager/death1.ogg", 1, 0)],
    "demo_pillager": [("mob/pillager/death1.ogg", 1, 0)], "demo_pillager_lento": [("mob/pillager/death1.ogg", .70, 0)],
    "demo_aldeano_no": [("mob/villager/no3.ogg", 1, 0), ("mob/villager/no3.ogg", .65, .95)],
    "demo_ravager_respira": [("mob/ravager/idle5.ogg", 1, 0)],
    "demo_evoker": [("mob/evocation_illager/idle3.ogg", 1, 0)],
    "demo_enderman": [("mob/endermen/idle4.ogg", 1, 0), ("mob/endermen/idle3.ogg", 1, 1.0)],
    "strider_frio": [("mob/strider/retreat1.ogg", 1, 0)], "conejo": [("mob/rabbit/idle1.ogg", 1, 0), ("mob/rabbit/idle3.ogg", 1, .5)],
    "bunnymurder": [("mob/rabbit/bunnymurder.ogg", 1, 0)], "ajolote": [("mob/axolotl/idle3.ogg", 1, 0), ("mob/axolotl/idle1.ogg", 1, .8)],
    "golem": [("mob/irongolem/walk1.ogg", 1, 0), ("mob/irongolem/walk3.ogg", 1, .7)], "loro_come": [("mob/parrot/eat1.ogg", 1, 0), ("mob/parrot/death1.ogg", 1, .5)],
    "ender_portal": [("mob/endermen/portal.ogg", 1, 0)], "puerta": [("mob/zombie/wood1.ogg", 1, 0), ("mob/zombie/wood3.ogg", 1, .5), ("mob/zombie/woodbreak.ogg", 1, 1.0)],
}
def lee(rel, v):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(K, rel), "-ac", "2", "-af", f"aresample={SR},asetrate={int(SR * v)},aresample={SR}",
                        "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2)
for n, ps in D.items():
    xs = [(int(t * SR), lee(f, v)) for f, v, t in ps]
    out = np.zeros((max(a + len(x) for a, x in xs), 2), np.float32)
    for a, x in xs: out[a:a + len(x)] += x
    e = np.abs(out).max(1); fin = np.nonzero(e > .01 * e.max())[0][-1] + int(.05 * SR); out = out[:fin]
    out *= 10 ** (-3 / 20) / np.abs(out).max()
    w = os.path.join(A, "sfx", "_t.wav"); sf.write(w, out, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", w, "-b:a", "256k", os.path.join(A, "sfx", n + ".mp3")], check=True); os.remove(w); print(f"{n:22} {len(out) / SR:.2f} s")
