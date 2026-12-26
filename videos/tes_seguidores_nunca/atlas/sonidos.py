# -*- coding: utf-8 -*-
"""Sonidos ORIGINALES de Skyrim (Skyrim - Sounds.bsa del juego instalado, solo lectura) para las tomas Atlas → sfx/listo/<nombre>.wav (48 kHz, pico −3 dB)
+ sfx/picos.json (segundo del golpe de cada uno, para que caiga en su cuadro).   PYTHONUTF8=1 python sonidos.py"""
import json, os, subprocess, sys
import numpy as np
A = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(os.path.dirname(A)))
sys.path.insert(0, os.path.join(R, "nucleo", "atlas3d", "bethesda"))
from bsa import BSA
B = BSA("D:/SteamLibrary/steamapps/common/Skyrim Special Edition/Data/Skyrim - Sounds.bsa")
F = "sound/fx/"
# nombre: (patrón o ruta, desde, dur, fundido de salida)
Q = {
 "piedra_sube": (F + "drs/stonesecretslide/drs_stone_secretslide_open_02.wav", 0, 1.8, .7),
 "flauta": (F + "mus/bard/flute/mus_bardflute_06_springhouse.wav", 0, 6.5, .25),
 "monedas": (F + "itm/coinpouch/itm_coinpouch_down_01.wav", 0, 2, .1), "monedas_b": (F + "itm/coinpouch/itm_coinpouch_down_02.wav", 0, 2, .1), "oro": (F + "itm/gold/down/itm_gold_down_01.wav", 0, 2, .1),
 "ladrido": (F + "npc/dog/bark/npc_dog_bark_02.wav", 0, 1.2, .1), "gemido": (F + "npc/dog/idle/whine/npc_dog_idle_whine_05.wav", 0, 1.5, .2),
 "paso_a": (F + "fst/dirt/walk/r/fst_dirt_walk_05.wav", 0, 1, .05), "paso_b": (F + "fst/player/dirt/walk/r/fst_dirt_walk_player_04.wav", 0, 1, .05),
 "pico": (F + "npc/human/pickaxe/npc_human_pickaxe_01.wav", 0, 2, .3), "pico_b": (F + "npc/human/pickaxe/npc_human_pickaxe_03.wav", 0, 2, .3),
 "espada_cae": (F + "phy/blade2hand/phy_blade2hand_h_03.wav", 0, 2, .3), "espada_saca": (F + "dlc02/wpn/miraaksword/drawsheathe/wpn_blade_miraak_sword_draw_03.wav", 0, 2, .3),
 "cuerda": (F + "dlc01/amb/ropebridgecreak/amb_ropebridgecreak_02.wav", 0, 2.2, .5), "cuero": (F + "npc/human/leather scrape/npc_human_scrape_leather_01.wav", 0, 1.5, .3),
 "madera": (F + "phy/generic/wood/medium/h/phy_generic_wood_medium_h_02.wav", 0, 1.5, .2), "madera_b": (F + "phy/generic/wood/light/h/phy_generic_wood_light_h_04.wav", 0, 1.2, .2),
 "barrera": (F + "drs/drs_woodgatebackyard_open.wav", 0, 1.4, .4), "ventisca": (F + "mag/destruction/blizzard/mag_destruction_blizzard_2d_lpm.wav", 0, 4.0, 1.2),
 "hielo": (F + "mag/destruction/frostbitedragon/mag_destruction_forstbitedragon_explosion_01.wav", 0, 2.5, .6), "fuego_carga": (F + "mag/destruction/mag_destruction_fire_charge_300.wav", 0, 1.2, .4),
 "rayo_carga": (F + "mag/shock/mag_shock_charge.wav", 0, 1.2, .4), "fallo": (F + "itm/generic/ingredient/itm_generic_ingredient_fail.wav", 0, 1.5, .3),
 "huesos": (F + "npc/skeleton/death/npc_skeleton_death_02.wav", 0, 2.2, .5), "golpe": (F + "npc/kill/bodyfall/npc_kill_bodyfall_02.wav", 0, 1.5, .3),
 "marea": (F + "dlc02/qst/nchardakwater/qst_nchardak_water_rise_01_2d_lpm.wav", 0, 3.6, 1.0), "remo": (F + "dlc01/drs/drs_boatrow_arrive.wav", 0, 2.6, .8), "chapuzon": (F + "qst/qst_dbcoffin_splash_01.wav", 0, 2.0, .5),
 "latido": (F + "ui/health/heartbeat/ui_health_heartbeat_a_lp.wav", 0, 2.0, .3), "aviso": (F + "ui/ui_objective_new_01.wav", 0, 2.0, .3), "ojo": (F + "ui/skills/focus/ui_skills_focus_03.wav", 0, 1.2, .3),
 "tension": (F + "wpn/bow/wpn_bow_draw_01.wav", 0, 1.5, .2), "rastrillo": (F + "drs/portcullisgate/close/drs_portcullisgate_close_03.wav", 0, 1.6, .4),
}
os.makedirs(os.path.join(A, "sfx", "crudo"), exist_ok=True); os.makedirs(os.path.join(A, "sfx", "listo"), exist_ok=True); P = {}
for n, (r, d, dur, f) in Q.items():
    c = os.path.join(A, "sfx", "crudo", n + os.path.splitext(r)[1]); s = os.path.join(A, "sfx", "listo", n + ".wav")
    try: open(c, "wb").write(B.lee(r))
    except Exception as e: print("NO", n, repr(e)[:90]); continue
    x = subprocess.run([r"C:\ffmpeg\bin\ffmpeg.exe", "-v", "error", "-i", c, "-ss", str(d), "-t", str(dur), "-ac", "2", "-ar", "48000", "-f", "f32le", "-"], capture_output=True)
    a = np.frombuffer(x.stdout, np.float32).reshape(-1, 2).copy()
    if not len(a): print("VACÍO", n, x.stderr[-120:]); continue
    k = min(len(a), int(f * 48000)); a[-k:] *= np.linspace(1, 0, k)[:, None]; a *= .708 / max(1e-6, np.abs(a).max())
    env = np.convolve(np.abs(a).max(1), np.ones(480) / 480, "same"); P[n] = round(float(env.argmax()) / 48000, 3)
    subprocess.run([r"C:\ffmpeg\bin\ffmpeg.exe", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", s], input=a.tobytes(), check=True)
    print(f"{n:12s} {len(a) / 48000:5.2f} s  pico {P[n]:.2f}  rms {20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9):.0f} dB")
json.dump(P, open(os.path.join(A, "sfx", "picos.json"), "w"), indent=1)
