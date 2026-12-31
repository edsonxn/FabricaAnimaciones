# -*- coding: utf-8 -*-
"""Elenco de tes_desaparecidos: PNJ REALES (pnj.py: su cara, su ropa) y criaturas → modelos_tes/a_d_<nombre>.glb.   python -X utf8 atlas/actores.py [nombre…]   (CPU, sin -I)"""
import os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ); sys.stdout.reconfigure(encoding="utf-8")
import pnj as P, actor as A  # noqa: E402
import modelo as MO  # noqa: E402
_a, _x = P.A.anims, P.A.hkx.animacion      # clips al revés: "!nombre" (levantarse ← → desplomarse)
_rev = [False]


class _An:
    archivos = property(lambda s: _a().archivos)
    def lee(s, r): _rev[0] = "!" in r; return _a().lee(r.replace("!", ""))


def _anim(b):
    d = _x(b)
    if _rev[0]: d = dict(d, T=d["T"][::-1].copy(), R=d["R"][::-1].copy()); _rev[0] = False
    return d


P.A.anims = lambda: _An(); P.A.hkx.animacion = _anim
_c0 = P.clip
P.clip = lambda n, fem=False: _c0(n[1:], fem).replace("animations/", "animations/!") if n.startswith("!") else _c0(n, fem)
BASE = dict(idle="mt_idle", anda="mt_walkforward", corre="mt_runforward")
MU = dict(muerto=("bed_death", .28, .3)); BOCA = dict(muerto_b=("reanimatefacedown", 0, .05))
H = P.AC + "character assets/"; I_ = "meshes/armor/iron/male/"; WI = "meshes/weapons/iron/"
CU = [I_ + "cuirasslight_1.nif", I_ + "boots_1.nif", I_ + "gauntlets_1.nif", I_ + "helmet.nif", H + "malehead.nif", H + "eyesmale.nif"]
D = {
    "grosta": ("Grosta", dict(BASE, habla="dialogueangrya", enojada="dialogueangryhips", niega="dialogueangrye", triste="mt_idle_b_sigh", suspira="mt_idle_a_sigh_var1")),
    "leifnarr": ("FFHM01LeifnarrTreasCorpse", dict(BASE, **MU, **BOCA, habla="dialoguemovingtalkb", vende="idlesell_b", lleva="offsetcarrypot", asusta="idlecowerenter")),
    "bandido": ("EncBandit01Melee1HNordM", dict(BASE, brazos="mt_idle_a_arms_crossedloop", saca="1hm_equip", pelea="1hm_idle", tajo="1hm_attackright", rie="idlelaugh", arrodilla="idlekneelidle"), dict(armas=[(WI + "longsword.nif", "Weapon")], quita=("hideshield",))),
    "orco": ("EncBandit01Melee1HOrcM", dict(BASE, brazos="mt_idle_a_arms_crossedloop", saca="1hm_equip", pelea="1hm_idle", rie="idlelaugh", arrodilla="idlekneelidle"), dict(armas=[(WI + "longsword.nif", "Weapon")], quita=("hideshield",))),
    "wyndelio": ("WyndeliusGatharian", dict(BASE, bebe="idledrinkpotion", lee="idlebook_read", pagina="idlebook_onepage", busca="idlestudy", nervioso="mt_idle_nervous_lookaround", asusta="special_waveover", grita="special_ritualskull1"), dict(ropa=["meshes/clothes/monk/monkrobes_1.nif", "meshes/clothes/monk/monkboots_1.nif", H + "malehands_1.nif"])),
    "wilhelm": ("Wilhelm", dict(BASE, asusta="idlecoweridle", encoge="idlecowerenter", huye="mt_runforward", mira="mt_idlelookinga")),
    "valdr": ("Valdr", dict(BASE, herido="mt_wounded_01", herido2="mt_wounded_03", levanta="mt_getupfromback", da="idlegive", habla="dialoguemovingtalka", triste="mt_idle_b_sigh", reza="idleblessingkneel_loop")),
    "ari": ("dunMossMotherHunter01", dict(BASE, **MU, **BOCA, sigilo="sneakwalk_forward", pelea="1hm_idle", cae="!mt_getupfromback"), dict(quita=("hideshield",))),
    "niels": ("dunMossMotherHunter02", dict(BASE, **MU, **BOCA, sigilo="sneakwalk_forward", pelea="1hm_idle", cae="!mt_getupfromfront"), dict(quita=("hideshield",))),
    "firir": ("dunChillwindFalmerPrisonerFirir", dict(BASE, **MU, **BOCA, preso="offsetboundstanding", escribe="idlewriteledgeridle", asusta="idlecoweridle")),
    "preso": ("dunChillwindFalmerPrisoner02", dict(BASE, **MU, preso="offsetboundstanding", asusta="idlecoweridle")),
    "eydis": ("Eydis", dict(BASE, habla="dialoguemovingtalka", triste="mt_idle_b_sigh", barre="mt_idle_a_shoulders", mira="mt_idlelookingc")),
    "skuli": ("Skuli", dict(BASE, habla="dialogueneutralexpressivea", timido="special_childshy1", triste="special_childsulking1")),
    "angeline": ("AngelineMorrard", dict(BASE, habla="dialogueneutralexpressivea", triste="mt_idle_b_sigh", mira="mt_idlelookinga", espera="idlelookfar", llora="idleblessingkneel_loop"), dict(casco=True)),
    "aldis": ("CaptainAldis", dict(BASE, atras="idlehandsbehindback", brazos="mt_idle_a_arms_crossedloop", niega="dialogueresponsenegativea", nervioso="mt_idle_nervous", mira="mt_idlelookinga"), dict(quita=("shield.nif",))),
    "legion": ("EncSoldierImperialNordM01MaleSoldier", dict(BASE, tajo="1hm_attackright", reves="1hm_attackleft", pelea="1hm_idle", saluda="idlesalute"), dict(armas=[("meshes/weapons/imperial/imperialsword.nif", "Weapon")], mas=["meshes/armor/imperial/m/helmet.nif"])),
    "derkeeto": ("Derkeethus", dict(BASE, sigilo="sneakwalk_forward", agachado="sneakmtidle", ganzua="mt_lockpick", triste="mt_idle_b_sigh", saluda="idlewave", asusta="idlecoweridle", pesca="offsetcarrybucket", mira="mt_idlelookinga", preso="idlesit_crosslegged")),
    "fjola": ("dunMistwatchFjola", dict(BASE, brazos="mt_idle_a_arms_crossedloop", caderas="wall_soldier_idlehandsonhipsloop", senala="idleleantable_point"), dict(quita=("shield.nif",), pick=6)),
    "varona": ("DLC2Varona", dict(BASE, saluda="idlewave", cae="!mt_getupfromback", muere="deathanimationa", **MU), dict(juego="tes_db")),
    "selveni": ("dunSouthfringeSelveniNethri", dict(BASE, red="webidlebreathing", retuerce="webidlethrashshort", triste="mt_idle_b_sigh")),
}
Q = lambda n, nifs, clips, **k: P.A.hacer("a_d_" + n, nifs, H + "skeleton.hkx", P.AC + "animations/", {a: P.clip(b) if isinstance(b, str) else (P.clip(b[0]), *b[1:]) for a, b in clips.items()}, opaco=False, fuera=("scb", "blood"), **k)
OTROS = {
    "tu": lambda: Q("tu", CU, dict(BASE, saluda="idlewave", da="idlegive", cadena="idlepullchain", nota="idlenoteread", mira="mt_idlelookinga", recoge="idlepickup_ground", bendice="special_ceremony2blessing", hombros="mt_idle_a_shoulders", tajo="1hm_attackright", hurga="mt_lockpick")),
    "osa": lambda: P.A.hacer("a_d_osa", ["meshes/actors/bear/character assets/bear.nif"], "meshes/actors/bear/character assets/skeleton.hkx", "meshes/actors/bear/animations/", dict(idle="combatidle", anda="walkforward", corre="runforward", avisa="aggrowarning1", zarpa="attack1", ruge="aggrowarning2", echa="layloop"), opaco=False),
}


def hace(n):
    if n == "fantasma":      # el mismo Wyndelio, brillando
        P._FANT[0] = True; e, cl, *k = D["wyndelio"]
        try: return P.hornea("d_fantasma", e, cl, emite={"": [.22, .42, .70]}, **k[0])
        finally: P._FANT[0] = False
    if n in OTROS: return OTROS[n]()
    e, cl, *k = D[n]; k = dict(k[0]) if k else {}
    return P.hornea("d_" + n, e, cl, **k)


if __name__ == "__main__":
    for n in sys.argv[1:] or [*D, *OTROS, "fantasma"]:
        try: hace(n)
        except (Exception, SystemExit) as e: import traceback; print("FALLO", n, type(e).__name__, e)
