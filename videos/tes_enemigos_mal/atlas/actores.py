# -*- coding: utf-8 -*-
"""Los 15 enemigos y TÚ, con piel, esqueleto y ANIMACIONES REALES de Skyrim SE → modelos_tes/a_<nombre>.glb (nucleo/atlas3d/bethesda/actor.py; CPU, sin Blender).
  python -X utf8 videos/tes_enemigos_mal/atlas/actores.py [nombre…]      (sin -I: nifly vive en C:/Herramientas)"""
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(RAIZ)
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, os.path.join(RAIZ, "nucleo", "atlas3d", "bethesda"))
import actor as A  # noqa: E402

AC = "meshes/actors/"; CA = "/character assets/"; H = AC + "character" + CA; I_ = "meshes/armor/iron/male/"; EB = "meshes/armor/ebony/m/"
CUERPO = [I_ + "cuirasslight_1.nif", I_ + "boots_1.nif", I_ + "gauntlets_1.nif", I_ + "helmet.nif", H + "malehead.nif", H + "eyesmale.nif"]
EBANO = [EB + "cuirass_1.nif", EB + "boots_1.nif", EB + "gauntlets_1.nif", EB + "helmet_1.nif", H + "malehead.nif", H + "eyesmale.nif"]
HUM = dict(esq=H + "skeleton.hkx", carpeta=AC + "character/animations/")
E = lambda a, piel, clips, **k: dict(dict(nifs=[AC + a + CA + p for p in piel], esq=AC + a + CA + "skeleton.hkx", carpeta=AC + a + "/animations/", clips=clips), **k)
WI, WD = "meshes/weapons/iron/", "meshes/weapons/draugr/"
D = {
    "tu": dict(HUM, nifs=CUERPO, armas=[(WI + "longsword.nif", "Weapon")], clips=dict(idle="1hm_idle", anda="1hm_walkforward", corre="1hm_runforward", atras="1hm_runbackward", tajo="1hm_attackright", reves="1hm_attackleft", poder="1hm_attackpowerfwd", bloquea="1hm_blockidle", golpeado="1hm_staggerbacklarge", cae="mt_getupfromback", lado="1hm_runleft", descansa="mt_wounded_01")),
    "tu_arco": dict(HUM, nifs=CUERPO, armas=[(WI + "ironbow.nif", "Shield")], clips=dict(idle="bow_idleheld", tensa="bow_drawheavy", tenso="bow_idledrawn", suelta="bow_release", anda="bow_walkforward", corre="bow_runforward", atras="bow_runbackward")),
    "tu_mago": dict(HUM, nifs=CUERPO, clips=dict(idle="mrh_idle", carga="mrh_chargeloop", suelta="mrh_release", chorro="mrh_aimedconcentration")),
    # OJO: draugrsword.nif trae la malla corrida -14.9 en x; el GLB va corregido a mano (29-dic 10:15). Si se regenera, volver a sumar +14.9
    "draugr": E("draugr", ["draugrmale01.nif", "helmet02.nif"], dict(idle="_h2hidle", hueco="alcove_idle", sale="alcove_wake", camina="1hmforward", tajo="1hmattacka", grito="shoutexhale", acostado="specialidle_sarcophagusidle", levanta="specialidle_sarcophagusexit", golpeado="mtstaggerheavy"), armas=[(WD + "draugrsword.nif", "Weapon")]),
    "atronach": E("atronachflame", ["atronachflame.nif"], dict(idle="mt_idle", pelea="combatidle", lanza="mag_ff_rh_out", muere="death", camina="walkforward", golpeado="staggerb_large"), emite={"": [.8, .55, .35]}, fuera=("Warp", "Plane01")),
    "madre_fatua": E("wisp", ["wisp.nif"], dict(idle="mt_idle", pelea="combat_magicidle", surge="ambush", lanza="magic_ff_out", chorro="magiccon_loop", camina="walkf"), emite={"": [.10, .13, .17]}, fuera=("SideViewMagic", "FrontVeiw", "SkirtMagic")),
    "fuego_fatuo": E("witchlight", ["witchlight.nif", "witchlightmesh.nif"], dict(idle="mt_idle", ataca="attack1"), emite={"": [1, 1, 1]}),
    "cascarudo": E("chaurus", ["chauurusskin.nif"], dict(idle="combatidle", escupe="attack_releasespit", carga="spitidle", muerde="attackcombobite", camina="forwardwalk", corre="forwardrun", avisa="aggrowarning1", atras="backwardwalk", cabeza="attackrheadbash")),
    "esfera": E("dwarvenspherecenturion", ["spherecenturion.nif"], dict(idle="combat_idle", abre="mt_unfold", tajo="h2h_attackslash", clava="h2h_attackstab", rueda="mt_fastforward", golpeado="combat_staggerheavy", flojo="combat_staggerlight", burla="specialidle_h2htaunt1")),
    "gato_sable": E("sabrecat", ["sabrecat.nif"], dict(idle="combatidle", corre="runforward", salta="attackpowerforward", gira="turncannedl180", gira_d="turncannedr180", derrapa="reversalrun", trota="trotforward", avisa="aggrowarning1", corre_i="runforwardl", corre_d="runforwardr", golpeado="staggerbackmedium"), opaco=False),
    "gato_sable_nieve": E("sabrecat", ["sabrecatsnow.nif"], dict(idle="combatidle", corre="runforward", salta="attackpowerforward", gira="turncannedl180", gira_d="turncannedr180", derrapa="reversalrun", avisa="aggrowarning1", corre_i="runforwardl", corre_d="runforwardr", golpeado="staggerbackmedium"), opaco=False),
    # OJO: las hojas (HandLeaves/BodyLeaves) son grises en el juego y van teñidas a mano en el GLB: textura 0 multiplicada por .20 .30 .05 lineal (horneado: realceTex ignora baseColorFactor); y su brillo interior (emissiveFactor) .50 .72 .08 en vez de blanco
    "spriggan": E("spriggan", ["spriggan.nif"], dict(idle="combatidle", arrodilla="idle_kneel", cura="idle_kneel_loop", levanta="idle_kneel_end", garra="attackright1", emerge="ambush", llama="mag_ff_call_in", cura_in="mag_ff_self_in", cura_out="mag_ff_self_out", golpeado="staggerback_large"), opaco=False, hojas=("SprigganHandLeaves", "SprigganBodyLeaves")),
    "falmer": E("falmer", ["falmer01.nif"], dict(idle="1hmidle", escucha="idledetection", husmea="idlesquatloop", camina="mtwalkforward", corre="mtrunforward", tajo="1hm_attack1", garra="h2hattack1", quieto="mtidle"), armas=[("meshes/weapons/falmer/falmerlongsword.nif", "Weapon")]),
    "sacerdote": E("dragonpriest", ["dragon_priest.nif", "maskbronze.nif"], dict(idle="mag_dual_idle", lanza="mag_rh_ff_r_release", atras="mag_idle_run_b", despierta="coffin_awake", flota="mt_idle")),
    "centurion": E("dwarvensteamcenturion", ["steamcenturion.nif"], dict(idle="h2hidle", inhala="shout_inhale", vapor="shout_exhale", despierta="specialidle_hibernateexit", colgado="specialidle_hibernateidle", busca="specialidle_scan", tajo="h2hattackleftslash", corte="h2hattackleftchop", camina="mtforward", golpeado="stagger_heavy")),
    "trol": E("troll", ["troll.nif"], dict(idle="h2hidle", ruge="specialidle_h2h_roar", camina="mtwalkforward", zarpazo="h2hattackrighta", corre="mtrunforward"), opaco=False),
    "gargola": E("dlc01/vampirebrute", ["vampirebrute.nif"], dict(idle="combatidle", estatua="statueidle", despierta="statueexit", ataca="attack_standingpower", avisa="combatwarn", quieto="idle", camina="walkforward")),
    "gargola_piedra": E("dlc01/vampirebrute", ["vampirebrutebadazmofostone.nif"], dict(estatua="statueidle", despierta="statueexit", camina="walkforward", quieto="idle")),
    "ebano": dict(HUM, nifs=EBANO, armas=[("meshes/weapons/ebony/ebonysword.nif", "Weapon"), ("meshes/weapons/ebony/ebonyshield.nif", "Shield")], clips=dict(idle="1hm_idle", tajo="1hm_attackright", poder="1hm_attackpowerfwd", bloquea="1hm_blockidle", anda="1hm_walkforward")),
    "vampiro": dict(HUM, nifs=["meshes/dlc01/clothes/vampire/vampirerobes_1.nif", "meshes/dlc01/clothes/vampire/vampiregloves_1.nif", "meshes/dlc01/clothes/vampire/vampireboots_1.nif", H + "malehead.nif", H + "eyesmalevampire.nif"], clips=dict(idle="mlhmrh_aimedconcentrationloop", drena="mrh_aimedconcentration", quieto="mrh_idle")),
    "dragon": E("dragon", ["dragon.nif"], dict(idle="ground_combatidle", muerde="ground_bite", fuego="ground_exhalefirebreath", inhala="ground_inhale", vuela="mtidle_hover", planea="mtforward_glide", aterriza="mtlandvertical")),
}
if __name__ == "__main__":
    for n in sys.argv[1:] or D:
        try: q = dict(D[n]); print("==", n); A.hacer("a_" + n, q.pop("nifs"), q.pop("esq"), q.pop("carpeta"), q.pop("clips"), **{**dict(fuera=("scb", "blood"), opaco=False), **q})
        except (Exception, SystemExit) as e: print("FALLO", n, type(e).__name__, e)
