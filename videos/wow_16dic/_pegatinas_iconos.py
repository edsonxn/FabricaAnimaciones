# -*- coding: utf-8 -*-
"""pegatinas/o_<slug>.png (320x320) de los íconos reales del juego: ícono large de Wowhead (56 px) → Real-ESRGAN ×4 → 320.
Corre en la GPU: dentro de turno.py.   python _pegatinas_iconos.py"""
import os, sys
import cv2
sys.path.insert(0, os.path.join("..", "..", "nucleo")); sys.path.insert(0, os.path.join("..", "..", "nucleo", "atlas3d"))
import mg_wow as M
import reescalar as R
ICONOS = dict(drenar_vida="spell_shadow_lifedrain02", escudo="spell_holy_powerwordshield", golpe_mortal="ability_warrior_savageblow",
              golpe_lanza="inv_spear_04", enfurecer="spell_shadow_unholyfrenzy", barrera_hielo="spell_ice_lament",
              escudo_mana="spell_shadow_detectlesserinvisibility", resguardo_fuego="spell_fire_firearmor",
              resguardo_escarcha="spell_frost_frostward", venda="inv_misc_bandage_12", comida="inv_misc_food_49",
              bebida="inv_drink_07", elixir="inv_potion_32", alquimia="trade_alchemy", aguante="spell_holy_wordfortitude",
              montura="ability_mount_ridinghorse", descanso="spell_nature_sleep", dalaran="spell_arcane_teleportdalaran",
              llave="inv_misc_key_13", nivel60="achievement_level_60", mapa="inv_misc_map_01", cabeza="inv_misc_head_troll_01",
              idolo="inv_misc_rune_01", gastronomia="inv_misc_food_15", reloj="inv_misc_pocketwatch_01", carta="inv_misc_note_01",
              sprint="ability_rogue_sprint")
m = R.red()
for slug, ic in ICONOS.items():
    sal = f"pegatinas/o_{slug}.png"
    if os.path.exists(sal):
        continue
    M.icono(ic, 64)
    im = cv2.imread(os.path.join("..", "..", "nucleo", "datos", "iconos_wow", ic + ".jpg"))
    g = R.x4(im, m)
    g = cv2.resize(g, (320, 320), interpolation=cv2.INTER_AREA)
    cv2.imwrite(sal, g); print(sal)
