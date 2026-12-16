# -*- coding: utf-8 -*-
"""PEDIDO DE MODELOS (= pedido_exports de WoW, §R63) para fo_lugares_perturbadores, sacados de corrido del juego instalado
(Fallout: New Vegas + DLC) → videos/_kit_atlas3d/modelos_fo/*.glb (no van a git; se reusan en los videos siguientes).
Lugares candidatos del director (15-dic, 2.º mensaje: NADA de refugios, ya salieron en «Los 25 refugios más MALVADOS»):
Nipton, Camp Searchlight, Cottonwood Cove / Fortification Hill, Cueva Dead Wind, Quarry Junction, Black Mountain, Sierra Madre,
Big MT, Zion y la Divisoria (Hopeville). Se confirman con el guion: lo que no salga en él no se usa.
Los modelos de refugio (v22_*, portador/planta de esporas, refugio_puerta, resplandeciente, necrofago_mono) ya se sacaron en la
1.ª tanda (12:35) y quedan en la biblioteca para otros videos: NO van en este. Pueblos enteros con relieve real: pueblos.py.
  python -I -X utf8 videos/fo_lugares_perturbadores/atlas/sacar_modelos.py [nombre …]     (por turno.py: usa Blender)
"""
import subprocess
import sys

K = "nucleo/atlas3d/bethesda/"
PEDIDO = {
    # --- 1.ª tanda (12:35): refugios, NO en este video (quedan en la biblioteca) ---
    "v22_entrada": "meshes/architecture/vault22/vault22entrance.nif",
    "v22_puerta": "meshes/architecture/vault22/vault22geardoor.nif",
    "v22_jardinera": "meshes/architecture/vault22/v22planter.nif",
    "portador_esporas": "meshes/creatures/nvsporecarrier/sporecarrier.nif",
    "planta_esporas": "meshes/creatures/nvsporeplant/nvsporeplant.nif",
    # Refugios 11 / 34 (puerta de engranaje genérica de refugio + resplandeciente)
    "refugio_puerta": "meshes/dungeons/vault/roomu/vgeardoor01.nif",
    "resplandeciente": "meshes/creatures/ghoul/glowingone.nif",
    "necrofago_mono": "meshes/creatures/ghoul/jumpsuitferalghoul.nif",
    # --- lugares de superficie ---
    # Cueva Dead Wind / Quarry Junction (garras mortales)
    "garra": "meshes/creatures/deathclaw/deathclaw.nif",
    "garra_madre": "meshes/creatures/deathclaw/deathclaw_mother.nif",
    "garra_cria": "meshes/creatures/deathclaw/deathclaw_baby.nif",
    "huevo_garra": "meshes/clutter/deathclaw_egg/deathclaw_egg.nif",
    # Jacobstown / Black Mountain (supermutantes y nightkin)
    "jacobstown_hostal": "meshes/architecture/jacobstown/jtownlodge_exterior01.nif",
    "nightkin": "meshes/creatures/smspinebreaker/nightkinlead.nif",
    "antena_black_mountain": "meshes/architecture/wasteland/nvsatellitedishblackmountain01.nif",
    # Cottonwood Cove (Legión: crucificados)
    "cruz": "meshes/architecture/thefort/nv_crucifix.nif",
    "cruz_esqueleto": "meshes/architecture/thefort/nv_crucifix-skeleton.nif",
    "bandera_legion": "meshes/furniture/nv_legionflagstatic.nif",
    # Sierra Madre (Dead Money)
    "sierra_madre": "meshes/nvdlc01/architecture/casino/sierramadre exterior/nvdlc01_sierramadreext.nif",
    "gente_fantasma": "meshes/nvdlc01/creatures/ghosts/nvdlc01ghost.nif",
    # Big MT (Old World Blues)
    "cerebro_think_tank": "meshes/nvdlc03/dungeons/nvdlc03_thinktank/nvdlc03_ttankbrainstand.nif",
    # La Divisoria (Lonesome Road)
    "excavador": "meshes/creatures/nvsporecarrier/nvdlc04_tunneler.nif",
    "crucificado_divisoria": "meshes/nvdlc04/clutter/skeleton/nvdlc04crucifiedskeleton.nif",
    "letrero_hopeville": "meshes/nvdlc04/clutter/signs/nvdlc04silosignhopeville01.nif",
    # --- 2.ª tanda (15-dic): Nipton, Searchlight, Fortification Hill, Zion ---
    "nipton_ayuntamiento": "meshes/architecture/nipton/nv_nipton-town-hall.nif",
    "nipton_letrero_suerte": "meshes/architecture/nipton/nv_signniptonluck.nif",
    # cruz_mueble (nv_crucifixfurniture) = sin malla: es el punto donde el juego cuelga al actor; las cruces visibles son nv_crucifix
    "tienda_cesar": "meshes/architecture/legion/cl_caesarstent01.nif",
    "searchlight_bomberos": "meshes/architecture/urban/nvsearchlightfirehouse.nif",
    "cazador": "meshes/creatures/nvcazadores/nvcazadores.nif",
    "nido_cazador": "meshes/scol/scolcazadornest01a.nif",
    # 3.ª tanda (15-dic, T2 Bitter Springs: las 12 tumbas reales, el casco Khan y la bandera de la RNC al revés)
    "tumba_1": "meshes/clutter/graves/grave01a.nif",
    "tumba_2": "meshes/clutter/graves/grave02a.nif",
    "tumba_3": "meshes/clutter/graves/grave03a.nif",
    "casco_khan": "meshes/armor/headgear/greatkhans/khanhelmet02.nif",
    "bandera_rnc": "meshes/clutter/flags/nv_ncr_flag_s.nif",
    "bandera_rnc_reves": "meshes/clutter/flags/nv_ncr_flag_s_flipped.nif",
    "asta": "meshes/clutter/junk/flagpole01.nif",
    # 4.ª tanda (15-dic, T3 Charlie: los sombreros de los rangers, la mina bajo los cadáveres y la trampa del dormitorio)
    "sombrero_ranger": "meshes/armor/headgear/rangerhat/rangerhatgo.nif",
    "mina_frag": "meshes/weapons/1handminedrop/minefrag.nif",
    "mina_chapa": "meshes/weapons/1handminedrop/minebottlecap.nif",
    "escopeta_trampa": "meshes/traps/shotguntrap.nif",
    "extintor": "meshes/clutter/fireextinguisher/fireextinguisher01.nif",
    "cable_trampa": "meshes/traps/tripwire01.nif",
    "litera": "meshes/furniture/bedframe01bunkstatic.nif",
    "colchon": "meshes/furniture/bedmattress01static.nif",
    "radio_ham": "meshes/clutter/hamradio/hamradio02.nif",
    "holodisco": "meshes/clutter/holodisk/holodisk01.nif",
    # 5.ª tanda (15-dic, T5 Ultra-Luxe: la máscara de la Sociedad del Guante Blanco y los letreros del casino)
    "mascara_wg": "meshes/armor/headgear/masks/mask_go.nif",
    "letrero_gourmand": "meshes/dungeons/nv_casinolo/nv_ultralux/nv_ul_gourmandsign.nif",
    "letrero_guante": "meshes/dungeons/nv_casinolo/nv_ultralux/nv_ul_whiteglovesign.nif",
    "mesa_banquete": "meshes/dungeons/nv_casinolo/nv_ultralux/nv_ul_banquet_table01.nif",
    # 6.ª tanda (15-dic, T6 Searchlight: el convoy, los contenedores y los soldados necrófagos de la RNC)
    "necrofago_rnc": "meshes/creatures/ghoul/feralghoul.nif",   # trooperghoulferal.nif no importa (15-dic): el necrófago salvaje base
    "barril": "meshes/clutter/barrel02.nif",
    "camion": "meshes/vehicles/nv_truck.nif",
    # 7.ª tanda (15-dic, T7 Sierra Madre y T8 Hopeville: el cerebro en tanque de Big MT, el traje de la Gente Fantasma y el misil del silo)
    "cerebro_think_tank": "meshes/nvdlc03/clutter/bodyparttank/nvdlc03playerbraintank.nif",
    "gente_fantasma": "meshes/nvdlc03/armor/nvdlc03ghost/nvdlc03hazmatsuitstatic.nif",
    "misil_silo": "meshes/nvdlc04/clutter/rocket/nvdlc04rocketsilo.nif",
    # 8.ª tanda (15-dic, T10 Fortification Hill: la barca del embarcadero del Fuerte, ref del .esm en 79126, 55040)
    "balsa": "meshes/vehicles/boat01a.nif",
    # 9.ª tanda (15-dic noche, promesas del director: lo que la voz nombra se ve con el modelo del juego, nunca utilería simbólica)
    "neumaticos": "meshes/clutter/junk/tirepile01.nif",                       # T9: la pila donde la Legión quemó a Steyn (Nipton)
    "terminal_sm": "meshes/nvdlc01/terminals/nvdlc01_terminaldesk01.nif",      # T11: la terminal de Sinclair (Sierra Madre)
    "soldado_rnc_traje": "meshes/armor/troupers/armornvncrtrooper.nif",       # T10 crucificado / T2 / arena: cuerpo con uniforme
    "legionario_traje": "meshes/armor/legion/legionrecruit.nif",             # T10 arena / T9 los que arrastran a Steyn
    "cabeza_humana": "meshes/characters/head/headhuman.nif",                  # se monta encima del traje (capa aparte)
    "soldado_rnc_muerto": "meshes/armor/troupers/nvncrtroopercorpse01.nif",   # T2: los que caen
    # 10.ª tanda: figura ENTERA en un solo .glb (traje en pose de reposo con los brazos abiertos + cabeza + casco) para poder
    # tumbarla (`tumba`) o arrastrarla sin que la cabeza se separe; la cabeza y el casco de la Legión ya traen su altura; el casco de soldado de la RNC va a z 113 (hueso Head)
    "soldado_rnc": ["meshes/armor/troupers/armornvncrtrooper.nif", "meshes/characters/head/headhuman.nif",
                    "meshes/armor/headgear/trooperhelmet/trooperhelm.nif@0,0,113,0"],
    "legionario": ["meshes/armor/legion/legionrecruit.nif", "meshes/characters/head/headhuman.nif",
                   "meshes/armor/headgear/legionhelmets/legionhelmetbase.nif"],
    # 11.ª tanda (T9: Steyn, el alcalde, arrastrado a la pila; y la otra pila de neumáticos de enfrente del ayuntamiento)
    "civil_traje": ["meshes/armor/1950stylesuit/m/outfit.nif", "meshes/characters/head/headhuman.nif"],
    "neumaticos_2": "meshes/clutter/junk/tirepile02.nif",
    # T10: el esclavo que pelea en la arena contra el soldado de la RNC capturado (ropa de colono + collar de esclavo de la Legión)
    "esclavo": ["meshes/armor/wastelandsettler01/m/outfit.nif", "meshes/characters/head/headhuman.nif",
                "meshes/armor/headgear/slavecollar/slavecollar.nif"],
    # T2: los Grandes Khans que caen en la masacre de Bitter Springs (las víctimas eran Khans, no la RNC)
    "khan": ["meshes/armor/greatkhans/greatkhan_v1.nif", "meshes/characters/head/headhuman.nif"],
    "khan_2": ["meshes/armor/greatkhans/greatkhan_v3.nif", "meshes/characters/head/headhuman.nif"],
}
TANDA2 = ["letrero_hopeville", "nipton_ayuntamiento", "nipton_letrero_suerte", "tienda_cesar",
          "searchlight_bomberos", "cazador", "nido_cazador"]
TANDA3 = ["tumba_1", "tumba_2", "tumba_3", "casco_khan", "bandera_rnc", "bandera_rnc_reves", "asta"]
TANDA4 = ["sombrero_ranger", "mina_frag", "mina_chapa", "escopeta_trampa", "extintor", "cable_trampa", "litera", "colchon",
          "radio_ham", "holodisco"]
TANDA5 = ["mascara_wg", "letrero_gourmand", "letrero_guante", "mesa_banquete"]
TANDA6 = ["necrofago_rnc", "barril", "camion"]
TANDA7 = ["cerebro_think_tank", "gente_fantasma", "misil_silo", "necrofago_rnc"]
TANDA8 = ["balsa"]
TANDA11 = ["civil_traje", "neumaticos_2"]
TANDA10 = ["soldado_rnc", "legionario"]
TANDA9 = ["neumaticos", "terminal_sm", "soldado_rnc_traje", "legionario_traje", "cabeza_humana", "soldado_rnc_muerto"]
pedir = {"tanda2": TANDA2, "tanda3": TANDA3, "tanda4": TANDA4, "tanda5": TANDA5, "tanda6": TANDA6, "tanda7": TANDA7, "tanda8": TANDA8, "tanda9": TANDA9, "tanda10": TANDA10, "tanda11": TANDA11}.get(" ".join(sys.argv[1:])) or sys.argv[1:] or list(PEDIDO)
for n in pedir:
    cmd = [sys.executable, "-I", "-X", "utf8", K + "modelo.py", "fo", n, *([PEDIDO[n]] if isinstance(PEDIDO[n], str) else PEDIDO[n])]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("==", n, r.returncode, "\n".join(l for l in r.stdout.splitlines() if l.startswith(("MALLAS", "GLB", "FALLA", "TEX")))[-400:]
          or (r.stdout + r.stderr)[-600:], flush=True)
