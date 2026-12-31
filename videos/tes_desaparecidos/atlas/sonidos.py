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
# nombre → (ruta, desde, dur, fundido) ; con {1..n} salen variantes nombre_1, nombre_2…
def V(n, ruta, k, dur=1.6, fun=.2, de=0): return {f"{n}_{i}": (F + ruta % i, de, dur, fun) for i in k}
D = F + "npc/dwarvensphere/"; T = F + "npc/dwarvencenturion/"; W_ = F + "npc/wisp/"
Q = {
 "piedra_sube": (F + "drs/stonesecretslide/drs_stone_secretslide_open_02.wav", 0, 1.7, .8), "piedra_baja": (F + "drs/stonesecretslide/drs_stone_secretslide_close_01.wav", 0, 1.6, .7),
 "ataud": (F + "dlc02/obj/sarcophagus/obj_dlc2_sarcophagus_open_01.wav", 0, 2.4, .7), "tapa": (F + "dlc02/obj/sarcophagus/obj_dlc2_sarcophagus_close_01.wav", 0, 2.0, .5),
 **V("tajo", "wpn/swing/blade/medium/fx_swing_blade_medium_0%d.wav", (1, 2, 3, 4)), **V("carne", "wpn/impact/blade/flesh/wpn_impact_blade_flesh_0%d.wav", (1, 2, 3)), **V("draugrcarne", "wpn/impact/blade/fleshdraugr/wpn_impact_blade_fleshdraugr_0%d.wav", (1, 2, 3)),
 **V("metal", "wpn/impact/blade/metal/wpn_impact_blade_metal_0%d.wav", (1, 2)), **V("armadura", "wpn/impact/blade/armor/wpn_hit_blade_0%d.wav", (1, 2, 3, 4)),
 **V("piso", "fst/player/stonesolid/run/l/fst_player_stonesolid_run_0%d.wav", (1, 2, 3), 1, .05), **V("nieve", "fst/player/snow/run/l/fst_player_snow_run_0%d.wav", (1, 2, 3), 1, .05), **V("pisado", "fst/player/stonesolid/run/armorheavy/l/fst_player_stonesolid_run_armorheavy_0%d.wav", (1, 2, 3), 1, .05),
 **V("nievelenta", "fst/player/snow/walk/l/fst_player_snow_walk_0%d.wav", (1, 2, 3), 1, .05),
 **V("arco", "wpn/bow/fire/wpn_bow_fire_0%d.wav", (1, 2)), "tensa": (F + "wpn/bow/pull/wpn_bow_pull_01_lpm.wav", 0, 1.1, .2), **V("flecha", "wpn/impact/arrow/flesh/wpn_impact_arrow_flesh_0%d.wav", (1, 2, 3)), **V("flecharebota", "wpn/impact/arrow/bounce/wpn_impact_arrow_bounce_0%d.wav", (1, 2, 3)),
 "fuego_va": (F + "mag/flames/impact/mag_flames_impact_01.wav", 0, 1.6, .4), "fuego_da": (F + "mag/destruction/fireball/explosion/mag_destruction_fireball_explosion_01.wav", 0, 2.0, .7),
 "hielo_va": (F + "mag/icicle/fire/mag_icicle_fire.wav", 0, 1.6, .4), "hielo_da": (F + "mag/icicle/impact/mag_icicle_impact.wav", 0, 1.8, .4), "hielo_rompe": (F + "mag/icicle/impactbreak/mag_icicle_impactbreak.wav", 0, 1.8, .4),
 **V("rayo", "mag/shock/ff/mag_shock_ff_fire_0%d.wav", (1, 2), 1.6, .4), **V("rayo_da", "mag/shock/impact/mag_shock_impact_0%d.wav", (1, 2), 1.5, .4),
 "acido_va": (F + "npc/spiderfrostbite/spit/projectile/npc_spiderfrostbite_spit_projectile_01.wav", 0, 1.4, .3), "acido_da": (F + "npc/spiderfrostbite/spit/impact/npc_spiderfrostbite_spit_impact_01.wav", 0, 1.8, .4), "veneno": (F + "itm/itm_poisonuse_01.wav", 0, 1.5, .3),
 "explota": (F + "npc/atronachflame/deathexplosion/npc_atronachflame_deathexplosion2d.wav", 0, 3.0, 1.0), "atronach_muere": (F + "npc/atronachflame/death/npc_atronachflame_death_01.wav", 0, 2.0, .4), **V("atronach_duele", "npc/atronachflame/injured/npc_atronachflame_injured_0%d.wav", (1, 2)), "atronach_pelea": (F + "npc/atronachflame/attack/a/npc_atronachflame_attack_a_01.wav", 0, 1.8, .4),
 "draugr_despierta": (F + "npc/draugr/aware/npc_draugr_aware_01.wav", 0, 2.4, .5), "draugr_sale": (F + "npc/draugr/combatidle/npc_draugr_combatidle_1hmtaunta_01.wav", 0, 2.2, .5), **V("draugr_duele", "npc/draugr/injured/npc_draugr_injured_0%d.wav", (1, 2)),
 "madre_sale": (W_ + "npc_wisp_ambush_2d.wav", 0, 3.0, .8), "madre_ataca": (W_ + "attack/npc_wisp_attack_01.wav", 0, 2.0, .5), "luz_muere_1": (W_ + "npc_wisp_death_01.wav", 0, 2.0, .6), "luz_muere_2": (W_ + "npc_wisp_death_02.wav", 0, 2.0, .6), "luz_duele": (W_ + "npc_wisp_injured_01.wav", 0, 1.5, .4), "copia": (W_ + "npc_wisp_injured_02.wav", 0, 1.5, .4),
 "cascarudo_avisa": (F + "npc/charus/npc_chaurus_warningcall_01.wav", 0, 2.0, .5), "cascarudo_ataca": (F + "npc/charus/attack/npc_chaurus_attack_01.wav", 0, 1.6, .3), **V("cascarudo_duele", "npc/charus/injured/npc_chaurus_injured_0%d.wav", (1, 2)), "pinzas": (F + "npc/charus/mandibles/npc_chaurus_mandibles_01.wav", 0, 1.6, .3),
 "esfera_abre": (D + "open/npc_dwarvensphere_open_01.wav", 0, 2.2, .4), "esfera_burla": (D + "npc_dwarvensphere_taunt_01.wav", 0, 2.4, .5), "esfera_ataca": (D + "attack/npc_dwarvensphere_attacka_01.wav", 0, 1.6, .3), **V("esfera_duele", "npc/dwarvensphere/injured/npc_dwarvensphere_injured_0%d.wav", (1, 2, 3)), "esfera_rueda": (D + "npc_dwarvensphere_movement_lpm.wav", 0, 1.8, .6), "esfera_cae": (D + "stagger/npc_dwarvensphere_staggerheavy.wav", 0, 2.0, .4),
 "gato_ruge": (F + "npc/sabrecat/attack/npc_sabrecat_attack_01.wav", 0, 1.8, .3), "gato_ataca": (F + "npc/sabrecat/attack/npc_sabrecat_attackright2_01.wav", 0, 1.6, .3), **V("gato_duele", "npc/sabrecat/injured/npc_sabrecat_injured_0%d.wav", (1, 2)), **V("gato_paso", "npc/sabrecat/foot/walk/front/npc_sabrecat_foot_walk_front_0%d.wav", (1, 2, 3, 4), 1, .05),
 **V("spriggan_ataca", "npc/spriggan/attack/npc_spriggan_attack_a_0%d.wav", (1, 2)), **V("spriggan_duele", "npc/spriggan/injured/npc_spriggan_injured_0%d.wav", (1, 2, 3)), "spriggan_cura": (F + "npc/spriggan/npc_spriggan_conscious_lp.wav", 0, 3.4, 1.0),
 **V("falmer_ataca", "npc/falmer/attack/npc_falmer_attack_0%d.wav", (1, 2)), "falmer_avisa": (F + "npc/falmer/aggrowarning/npc_falmer_aggrowarning_01.wav", 0, 2.0, .4), "falmer_escucha": (F + "npc/falmer/npc_falmer_idle_detection_01.wav", 0, 2.4, .5), "falmer_duele": (F + "npc/falmer/injured/npc_falmer_injured_01.wav", 0, 1.5, .3),
 "centurion_inhala": (T + "npc_dwarvencenturion_attackbreath_in.wav", 0, 1.6, .3), "centurion_vapor": (T + "npc_dwarvencenturion_attackbreath_out.wav", 0, 3.0, .8), "vapor": (F + "mag/dwarvensteam/mag_dwarvensteam_fire_lpm.wav", 0, 3.0, .8), "centurion_tajo": (T + "attack/chop/npc_dwarvencenturion_attack_chop_01.wav", 0, 1.8, .4), "centurion_corte": (T + "attack/slash/npc_dwarvencenturion_attack_slash_01.wav", 0, 1.8, .4), "centurion_busca": (T + "npc_dwarvencenturion_fullscan.wav", 0, 3.0, .8), **V("centurion_duele", "npc/dwarvencenturion/injured/npc_dwarvencenturtion_injured_0%d.wav", (1, 2, 3)), **V("centurion_paso", "npc/dwarvencenturion/walk/l/npc_dwarvencenturion_foot_0%d.wav", (1, 2), 1.2, .2),
 "trol_ruge": (F + "npc/troll/npc_troll_idlecombat_roar.wav", 0, 2.6, .6), "dragon_ruge": (F + "npc/dragon/flightroar/npc_dragon_flightroar_01.wav", 0, 3.6, 1.0), "dragon_lejos": (F + "npc/dragon/flightroar/distant/npc_dragon_flightroar_distant_01.wav", 0, 4.0, 1.2), **V("dragon_pasa", "npc/dragon/flyby/npc_dragon_flyby_0%d.wav", (1, 2, 3), 2.8, .8), "dragon_pisa": (F + "npc/dragon/foot/walk/l/npc_dragon_foot_walk_01.wav", 0, 1.4, .3),
 **V("brillo", "ui/skills/glow/ui_skills_glow_0%d.wav", (1, 2, 3, 4), 1.6, .4), "ojo": (F + "ui/skills/focus/ui_skills_focus_03.wav", 0, 1.2, .3), "aviso": (F + "ui/ui_objective_new_01.wav", 0, 2.0, .4),
 "chapuzon": (F + "qst/qst_dbcoffin_splash_01.wav", 0, 1.8, .5), "marea": (F + "dlc02/qst/nchardakwater/qst_nchardak_water_rise_01_2d_lpm.wav", 0, 2.6, 1.0), "golpe": (F + "npc/kill/bodyfall/npc_kill_bodyfall_02.wav", 0, 1.5, .3), "ventisca": (F + "mag/destruction/blizzard/mag_destruction_blizzard_2d_lpm.wav", 0, 3.0, 1.2),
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
