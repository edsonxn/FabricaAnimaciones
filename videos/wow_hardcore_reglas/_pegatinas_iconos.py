# -*- coding: utf-8 -*-
"""(wow_hardcore_reglas, copia de wow_16dic) pegatinas/o_<slug>.png (320x320) de los íconos reales del juego: ícono large de Wowhead (56 px) → Real-ESRGAN ×4 → 320.
Corre en la GPU: dentro de turno.py.   python _pegatinas_iconos.py"""
import os, sys
import cv2
sys.path.insert(0, os.path.join("..", "..", "nucleo")); sys.path.insert(0, os.path.join("..", "..", "nucleo", "atlas3d"))
import mg_wow as M
import reescalar as R
ICONOS = dict(fingir="ability_rogue_feigndeath", esfumar="ability_vanish", nova="spell_frost_frostnova",
              traslacion="spell_arcane_blink", grito="ability_golemthunderclap", pisoton="ability_warstomp",
              fusion="ability_ambush", accion_libre="inv_potion_04", ingenieria="trade_engineering",
              escudo_divino="spell_holy_divineintervention", hogar="inv_misc_rune_01", piedra_alma="spell_shadow_soulgem",
              reencarnacion="spell_nature_reincarnation", respiracion="spell_shadow_demonbreath", calavera="inv_misc_bone_humanskull_01",
              venda="inv_misc_bandage_12", aguante="spell_holy_wordfortitude", reloj="inv_misc_pocketwatch_01",
              llave="inv_misc_key_13", carta="inv_misc_note_01", mapa="inv_misc_map_01", pvp="inv_bannerpvp_02",
              caida_lenta="spell_magic_featherfall", resurreccion="spell_holy_resurrection", bolsa="inv_misc_bag_10",
              sprint="ability_rogue_sprint", gnoll="inv_misc_head_gnoll_01", primeros_auxilios="spell_holy_sealofsacrifice",
              comida="inv_misc_food_49", oreja="inv_misc_ear_human_01")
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
