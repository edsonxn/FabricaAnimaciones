"""Lo que faltaba sacar de Classic para las escenas 2 y 4-12. Una tanda por turno: python exp/exporta2.py gente | bichos | cosas | iconos | sonidos"""
import sys; TANDA = sys.argv[1:]; sys.argv = sys.argv[:1]
from exporta import *          # trae oye, persona, orejas, foto, idn, saca, V, classic, puente
Q2 = {  # raza, sexo, [piel, cara, pelo, color, colmillo/barba], ropa {lugar: objeto}
 "zog": [2, 0, [4, 6, 0, 2, 0], {"7": 139, "8": 140}], "peon2": [2, 0, [6, 3, 4, 5, 2], {"7": 139}],
 "kaltunk": [2, 0, [1, 7, 5, 6, 9], {"3": 16733, "5": 16730, "6": 16736, "7": 16732, "8": 16734, "9": 16735, "10": 16737}],
 "yarrog": [2, 0, [8, 8, 2, 6, 4], {"3": 16701, "5": 16700, "6": 16702, "8": 16704, "9": 16703, "10": 16705}],
 "sinsu60": [8, 0, [3, 2, 3, 7, 5], {"3": 16832, "5": 16905, "6": 16910, "7": 16909, "8": 16906, "9": 16911, "10": 16907}]}
B_ = [(124622, "diablillo", (124627,)), (123418, "lobo", (123424, 123419)), (125815, "escorpido", (125822,))]
C_ = [(145301, "cachiporra", ()), (145300, "cachiporra2", ()), (137711, "gorro", (137722,)), (141449, "gorro_c", ()), (189118, "hoguera", ()), (189200, "tienda", ()), (189868, "letrero", ()), (166072, "vil_mano", ()), (166076, "vil_bola", ()), (166075, "vil_golpe", ()), (189085, "pez", ()), (198223, "platon", ()), (198360, "tarro", ()), (199357, "mesa", ()), (199356, "banca", ()), (199355, "fogon", ()), (198197, "lena1", ()), (198198, "lena3", ()), (202984, "tocon", ()), (201113, "pergamino", ()), (190719, "pajaro", ())]
I_ = ["interface/icons/" + q for q in ("inv_pants_01", "inv_pants_02", "inv_pants_06", "inv_pants_08", "inv_chest_cloth_12", "inv_chest_cloth_21", "inv_misc_monsterclaw_02", "inv_misc_monsterscales_02", "inv_drink_07", "inv_drink_04", "inv_stone_04", "inv_stone_06", "inv_helmet_28", "inv_helmet_30", "inv_helmet_33", "inv_jewelry_talisman_04", "inv_jewelry_necklace_04", "inv_misc_note_01", "inv_mace_01")] \
 + ["interface/questframe/" + q for q in ("ui-questdetails-botleft", "ui-questdetails-botright", "ui-quest-topleft", "ui-quest-topright", "ui-quest-botleft", "ui-quest-botright", "ui-questgreeting-topleft", "ui-questgreeting-topright", "ui-questgreeting-botleft", "ui-questgreeting-botright", "ui-questitemnameframe", "ui-questitemhighlight", "questbg")] + ["interface/lootframe/ui-lootpanel", "interface/lootframe/lootpanel-icon"] + ["interface/buttons/ui-grouploot-" + q for q in ("dice-up", "dice-highlight", "coin-up", "pass-up")] + ["interface/dialogframe/" + q for q in ("ui-dialogbox-background", "ui-dialogbox-border", "ui-dialogbox-gold-border")] + ["interface/buttons/" + q for q in ("ui-panel-button-up", "ui-panel-button-down", "ui-quickslot2", "ui-panel-minimizebutton-up")] + ["interface/targetingframe/" + q for q in ("ui-targetingframe", "ui-statusbar", "ui-targetingframe-elite")]
S_ = {**{f"peon_{n}": f"creature/peon/peon{n}" for n in ("buildingcomplete1", "pissed1", "pissed2", "pissed3", "pissed4", "ready1", "what1", "what2", "what3", "what4", "yes1", "yes2", "yes3", "yesattack1", "yesattack3")}, **{f"imp_{n}": f"creature/impvo/imp_{n}" for n in ("kill01", "kill02", "kill03", "kill04", "funny", "order01", "order02", "dismiss02", "dismiss03")},
 **{f"imp2_aviso{i}": f"creature/impv2/mon_imp_v2_aggro0{i}" for i in range(1, 6)}, **{f"imp2_ataque{i}": f"creature/impv2/mon_imp_v2_attack0{i}" for i in range(1, 6)}, "campana": "doodad/belltollhorde", "fantasma": "ambience/ghoststate", "cueva1": "ambience/wmoambience/cavesmallwarm01", "cueva2": "ambience/wmoambience/cavesmallwarm02", "noche": "ambience/zoneambience/canyondesertnight", "playa": "ambience/zoneambience/beachday", "fogata": "doodad/campfiresmallloop",
 "agua_g": "character/footsteps/enterwatersplash/enterwatergianta", "agua_m": "character/footsteps/enterwatersplash/enterwatermediuma", "agua_c": "character/footsteps/enterwatersplash/enterwatersmalla", "lista": "interface/readycheck", "botin": "interface/iglootcreature", "recoge": "interface/uilootpickupitem", "mision_abre": "interface/iquestlogopena", "mision_si": "interface/iquestactivate", "mision_ya": "interface/iquestcomplete", "mision_va": "interface/iquestupdate", "invita": "interface/iplayerinvitea", "alarma": "interface/raidwarning", "moneda": "interface/lootcoinsmall",
 "lobo1": "creature/wolf/mwolfaggro1", "lobo2": "creature/wolf/mwolfaggro2", "hechizo_s": "spells/precastshadowmagicmedium", "hechizo_f": "spells/precastfirehigh", "bola1": "spells/fireballimpacta", "bola2": "spells/fireballimpactb", "cura": "spells/heal_low_base", "renueva": "spells/renew", "lanza_s": "spells/cast/shadowcast",
 "o_muere": "character/orc/orcmale/orcmaledeath", "o_muere2": "character/playerexertions/orcmale/orcmalemaindeatha", "o_herida1": "character/orc/orcmale/orcmalewounda", "o_herida2": "character/orc/orcmale/orcmalewoundb", "o_herida3": "character/orc/orcmale/orcmalewoundcrit", "t_muere": "character/playerexertions/trollmalefinal/trollmalemaindeath", "tf_muere": "character/playerexertions/trollfemalefinal/trollfemalmaindeath", "t_ataque1": "character/playerexertions/trollmalefinal/trollmalemainattacka", "t_ataque2": "character/playerexertions/trollmalefinal/trollmalemainattackb", "t_bosteza": "character/troll/trollmaleyawn01", "tf_bosteza": "character/troll/trollfemaleyawn01", "tf_risa": "character/troll/trollfemalelaugh01",
 "lena1": "item/weapons/axe2h/m2haxehitwood1a", "lena2": "item/weapons/axe2h/m2haxehitwood1b", "lena3": "item/weapons/axe2h/m2haxehitwood1c", "poc1": "item/weapons/mace1h/1hmacehitwood1a", "poc2": "item/weapons/mace1h/1hmacehitwood1b", "poc3": "item/weapons/mace1h/1hmacehitwoodcrit"}
M_ = dict(mus_noche1="barrendry/nightbarrendry01", mus_noche2="desert/nightdesert01", mus_fantasma="ghostmusic/ghostmusic03", **{"mus_org" + k: "../citymusic/orgrimmar/" + v for k, v in dict(i="orgrimmar_intro-moment", z1="orgrimmar01-zone", z2="orgrimmar02-zone", m1="orgrimmar01-moment", m2="orgrimmar02-moment").items()})
if __name__ == "__main__":
    classic.carga()
    try:
        if "gente" in TANDA:
            V.Q.update(Q2)
            for k in Q2:
                if os.path.exists(f"{A}/../npc/{k}.glb"): continue
                oye(V.viste, k); oye(foto, k); oye(orejas, k); oye(persona, k); V.subprocess.run([sys.executable, A + "/pelo.py", "arregla", f"{A}/../npc/{k}.glb"], env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        for t, L in (("bichos", B_), ("cosas", C_)): [oye(saca.m2, i, n, v) for i, n, v in L if t in TANDA]
        if "iconos" in TANDA:
            os.makedirs(A + "/ui", exist_ok=True)
            for n in I_:
                i = idn(n + ".blp"); oye(lambda n: js("const B=require_blp();const d=await require_core().view.casc.getFile(%d);await new B(d).saveToPNG(%s,15);return 1" % (i, json.dumps(f"{A}/ui/{n.split('/')[-1]}.png")), 60), n) if i else print("no está", n, flush=True)
        if "sonidos" in TANDA:
            for e, D in (("ogg", S_), ("mp3", {k: os.path.normpath("music/zonemusic/" + v).replace("\\", "/") for k, v in M_.items()})):
                for n, p in D.items(): i = idn(f"sound/{p}.{e}"); oye(saca.son, i, f"{n}.{e}") if i else print("no está", p, flush=True)
    finally: puente.cerrar()
