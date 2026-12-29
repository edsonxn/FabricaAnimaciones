# -*- coding: utf-8 -*-
"""PERSONAJES ANIMADOS de las 6 tomas (fo_malvados_15), armados con lo que cada PNJ lleva en el .esm (npc.py) y con los
clips .kf del juego → videos/_kit_atlas3d/modelos_fo/vivo_*.glb (persona_blender.py: UNA armadura, varios clips con nombre).
  python nucleo/atlas3d/turno.py --yo fo_malvados_15 "python -I -X utf8 videos/fo_malvados_15/atlas/personas.py [nombre …]"
"""
import json, os, re, struct, subprocess, sys

RAIZ = "C:/FabricaAnimaciones"
os.chdir(RAIZ)
sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda")
import modelo as MO  # noqa: E402

AQ = RAIZ + "/videos/fo_malvados_15/atlas/"
M_ = "meshes/characters/_male/"
ID, LO, HE, HA = M_ + "idleanims/", M_ + "locomotion/", "meshes/armor/headgear/", "meshes/characters/hair/"
ESQ = M_ + "skeleton.nif"
QUIETO = LO + "mtidle.kf"
CAMINA, CORRE = LO + "male/mtforward.kf", LO + "male/mtfastforward.kf"
MANOS = [M_ + "lefthand.nif", M_ + "righthand.nif"]


def cara(pelo=None, tinte=None, barba=None, viejo=False, cejas=True, gorra=False):
    """cabeza + ojos + cejas + pelo/barba con el color HCLR del PNJ (tope de brillo: la textura del pelo es gris claro)."""
    t = [round((c / 255) ** 1.6 * 3.0, 3) for c in tinte] if tinte else None
    t = [min(1, x) for x in t] if t else None
    L = [("meshes/characters/head/headold.nif" if viejo else "meshes/characters/head/headhuman.nif"),
         "meshes/characters/head/eyelefthuman.nif", "meshes/characters/head/eyerighthuman.nif"]
    if cejas:
        L.append(dict(nif=HA + "eyebrowm.nif", tinte=t))
    if pelo:
        L.append(dict(nif=HA + pelo + ".nif", quita=("^nohat" if gorra else "^hat"), tinte=t))
    if barba:
        L.append(dict(nif=HA + barba + ".nif", tinte=t))
    return L


def C(nombre, *kfs, **k):
    return dict(nombre=nombre, kfs=[QUIETO if x == "+" else x for x in kfs], **k)


MANOS_F = [M_ + "femalelefthand.nif", M_ + "femalerighthand.nif"]
CAMINA_F, CORRE_F = LO + "female/mtforward.kf", LO + "female/mtfastforward.kf"
AR, W2, W1, WM = "meshes/armor/", "meshes/weapons/2handrifle/", "meshes/weapons/1handpistol/", "meshes/weapons/1handmelee/"


def cara_f(pelo=None, tinte=None, vieja=False, gorra=False, extra=()):
    t = [min(1, round((c / 255) ** 1.6 * 3.0, 3)) for c in tinte] if tinte else None
    L = ["meshes/characters/head/headoldfemale.nif" if vieja else "meshes/characters/head/headfemale.nif",
         "meshes/characters/head/eyelefthumanfemale.nif", "meshes/characters/head/eyerighthumanfemale.nif", dict(nif=HA + "eyebrowf.nif", tinte=t)]
    if pelo:
        L.append(dict(nif=HA + pelo + ".nif", quita=("^nohat" if gorra else "^hat"), tinte=t))
    return L + list(extra)


def H(*x, **k):          # clip de cuerpo quieto + gesto
    return C(x[0], QUIETO, ID + x[1] + ".kf", **k)


RNC = [AR + "troupers/armornvncrtrooper.nif", *MANOS]
BOINA_V, BOINA_R = HE + "red beret/green_beret.nif", HE + "red beret/red_beret.nif"
LEGR, LEGP = AR + "legion/legionrecruit.nif", AR + "legion/legionprime.nif"
TRAJE = AR + "1950stylesuit/m/outfit.nif"
CASCO_L = HE + "legionhelmets/"
PERS = {
    # ---- T1 Novac
    "vivo_jeannie": dict(nifs=[AR + "1950stylecasual01/f/outfit.nif", *MANOS_F, *cara_f("hairbun", (54, 50, 46), vieja=True, extra=[HA + "glassesreading.nif"])],
                         clips=[C("quieto", QUIETO), C("camina", CAMINA_F), H("habla", "dialogbodyshiftrightfemaletalka"), H("habla2", "dialognobodyshifttalkc"), H("cuenta", "talk_fingersteepling"),
                                H("senala", "talk_handrpointf01"), H("niega", "talk_headshake_neutral"), C("cae", ID + "dadsdeath.kf"), C("mira", ID + "dlcanchpeeringaroundcorner.kf")]),
    "vivo_boone": dict(nifs=[AR + "wastelandclothing05/outfitm.nif", *MANOS, *cara("hairbase", (60, 50, 44), gorra=True), HA + "shades.nif", BOINA_R, W2 + "huntingriflescope.nif"],
                       clips=[C("quieto", QUIETO), C("apunta", QUIETO, M_ + "2hraim.kf"), C("dispara", QUIETO, M_ + "2hrattack3.kf"), C("camina", CAMINA, LO + "2hrforward.kf"), H("niega", "talk_headshake_sad")]),
    "vivo_carla": dict(nifs=[AR + "wastelandclothing02/outfitf.nif", *MANOS_F, *cara_f("hairfemaled", (46, 26, 14))],
                       clips=[C("quieto", QUIETO), C("camina", CAMINA_F), H("brazos", "dialogarmscrossedlistena"), C("teme", ID + "3rdp_cowering.kf"), H("niega", "talk_headshake_neutral"), C("llora", ID + "cryingstandinga.kf"), H("cadera", "handsonhip")]),
    "vivo_esclavista": dict(nifs=[AR + "legion/legionexplorer.nif", *MANOS, *cara(None), CASCO_L + "legionhood.nif", WM + "machete.nif"],
                            clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "1hmforward.kf"), C("apunta", QUIETO, M_ + "1hmaim.kf"), C("senala", ID + "dlcpittnpcpointingright.kf")]),
    "vivo_esclavista_2": dict(nifs=[LEGR, *MANOS, *cara(None), CASCO_L + "legionbandana.nif", WM + "machete.nif"],
                              clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "1hmforward.kf"), C("apunta", QUIETO, M_ + "1hmaim.kf"), C("corre", CORRE, LO + "1hmfastforward.kf")]),
    "vivo_courier": dict(nifs=[AR + "leatherarmor/m/outfitm.nif", *MANOS, *cara("hairbase", (60, 40, 22))],
                         clips=[C("quieto", QUIETO), C("camina", CAMINA), H("habla", "dialognobodyshifttalka"), H("explica", "talk_handrpointf01"), H("explica2", "dialogbodyshiftrighttalkb"), H("invita", "talk_handrpointr01"), H("escucha", "dialogarmscrossedlistena"),
                                C("asoma", ID + "dlcanchpeeringaroundcorner.kf"), C("mapa", ID + "dlcanchbattlemappointmiddle.kf")]),
    "vivo_courier_boina": dict(nifs=[AR + "leatherarmor/m/outfitm.nif", *MANOS, *cara("hairbase", (60, 40, 22), gorra=True), BOINA_R],
                               clips=[C("quieto", QUIETO), C("camina", CAMINA), H("habla", "dialognobodyshifttalka"), H("sombrero", "salutea")]),
    # ---- T2 caravanas
    "vivo_alice": dict(nifs=[AR + "1950stylesuit/f/outfitf.nif", *MANOS_F, *cara_f("hairfemaleb", (150, 150, 146), vieja=True)],
                       clips=[C("quieto", QUIETO), C("camina", CAMINA_F), H("habla", "dialogbodyshiftrightfemaletalkb"), H("brazos", "dialogarmscrossedlistena"), H("senala", "talk_handrpointf01"), C("mapa", ID + "dlcanchbattlemappointmiddle.kf"), H("cadera", "handsonhip"), H("aplaude", "cheeringclapping")]),
    "vivo_cass": dict(nifs=[AR + "cass/cass_companion.nif", *MANOS_F, *cara_f("hairbun", (68, 29, 15), gorra=True), AR + "cass/cass_hat.nif"],
                      clips=[C("quieto", QUIETO), H("habla", "dialogbodyshiftrightfemaletalkc"), H("niega", "talk_headshake_neutral"), C("sentada", ID + "dynamicidle_sitstool.kf"), C("bebe", ID + "sitstooldrinka.kf"), C("platica", ID + "sitstooltalkb.kf"), C("senala", ID + "laughandpoint.kf"), H("cadera", "handsonhip")]),
    "vivo_caravanero": dict(nifs=[AR + "wastelandclothing03/outfitm.nif", *MANOS, *cara("hairmessy03", (50, 33, 14), "beardcircle")],
                            clips=[C("quieto", QUIETO), C("camina", CAMINA), C("teme", ID + "3rdp_cowering.kf"), H("alto", "handsupnoharm"), C("corre", CORRE), C("cae", ID + "dadsdeath.kf"), C("mira", ID + "dlcanchpeeringaroundcorner.kf")]),
    "vivo_caravanero_2": dict(nifs=[AR + "wastelandclothing04/outfitm.nif", *MANOS, *cara("hairbase", (24, 16, 7), "beardthin")],
                              clips=[C("quieto", QUIETO), C("camina", CAMINA), C("teme", ID + "3rdp_cowering.kf"), H("alto", "handsupnoharm"), C("corre", CORRE), C("cae", ID + "dadsdeath.kf")]),
    "vivo_vangraff_p": dict(nifs=[AR + "combatarmor/m/outfitm.nif", *MANOS, *cara("hairbuzzcut", (20, 14, 8)), W2 + "plasmarifle.nif"],
                            clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "2hrforward.kf"), C("apunta", QUIETO, M_ + "2hraim.kf"), C("dispara", QUIETO, M_ + "2hrattack3.kf")]),
    "vivo_vangraff_l": dict(nifs=[AR + "combatarmor/m/outfitm.nif", *MANOS, *cara(None), HE + "combatarmorhelmet/m/combatarmorhelmetm.nif", W2 + "laserrifle.nif"],
                            clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "2hrforward.kf"), C("apunta", QUIETO, M_ + "2hraim.kf"), C("dispara", QUIETO, M_ + "2hrattack3.kf")]),
    "vivo_brahman": dict(esq="meshes/creatures/brahmin/skeleton.nif", nifs=["meshes/creatures/brahmin/brahminpack.nif"],
                         clips=[C("quieto", "meshes/creatures/brahmin/mtidle.kf"), C("camina", "meshes/creatures/brahmin/locomotion/mtforward.kf"), C("muge", "meshes/creatures/brahmin/idleanims/mtspecialidle_lmoo.kf"), C("golpe", "meshes/creatures/brahmin/idleanims/mtspecialidle_hitleft.kf")]),
    # ---- T3 McCarran
    "vivo_curtis": dict(nifs=[*RNC, *cara("hairbase", (24, 16, 7), gorra=True), BOINA_V],
                        clips=[C("quieto", QUIETO), C("camina", CAMINA), C("saluda", ID + "salutea.kf"), H("habla", "dialognobodyshifttalkb"), H("brazos", "dialogarmscrossedlistena"), C("opera", ID + "dlcanchradiooperator01.kf", t1=9), C("opera2", ID + "dlcanchradiooperator02.kf", t1=9),
                               C("asoma", ID + "dlcanchpeeringaroundcorner.kf"), H("yo", "pointatself"), H("senala", "talk_handrpointf01"), C("sentado", ID + "sitchairtalka.kf")]),
    "vivo_picus": dict(nifs=[AR + "legion/legionvexillarius.nif", *MANOS, *cara("hairbase", (24, 16, 7), gorra=True)],
                       clips=[C("quieto", QUIETO), H("brazos", "dialogarmscrossedlistena"), C("opera", ID + "dlcanchradiooperator01.kf", t1=9), C("saluda", ID + "salutea.kf")]),
    "vivo_hsu": dict(nifs=[*RNC, *cara("hairbase", (14, 11, 9), gorra=True), BOINA_V],
                     clips=[C("quieto", QUIETO), H("habla", "dialognobodyshifttalkc"), H("senala", "talk_handrpointf01"), H("brazos", "dialogarmscrossedlistena"), C("saluda", ID + "salutea.kf"), C("mapa", ID + "dlcanchbattlemappointmiddle.kf")]),
    "vivo_rnc_marcha": dict(nifs=[*RNC, *cara(None), HE + "trooperhelmet/trooperhelm.nif", W2 + "varmintrifle.nif"],
                            clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "2hrforward.kf"), C("apunta", QUIETO, M_ + "2hraim.kf"), C("cae", ID + "dadsdeath.kf"), C("saluda", ID + "salutea.kf")]),
    "vivo_crenshaw": dict(nifs=[*RNC, *cara("hairspikey", (24, 16, 7), gorra=True), HE + "trooperhelmet/trooperhelmglasses.nif"],
                          clips=[C("rie", ID + "laughandpoint.kf"), C("quieto", QUIETO), C("tendido", ID + "deathpose1.kf"), C("cae", ID + "dadsdeath.kf"), C("sentado", ID + "dynamicidle_chairsit.kf")]),
    # ---- T4 Gomorra
    "vivo_nero": dict(nifs=[TRAJE, *MANOS, *cara("hairpompadour", (55, 38, 19)), W1 + "10mmpistol.nif"],
                      clips=[C("quieto", QUIETO), C("camina", CAMINA), H("habla", "dialognobodyshifttalka"), H("cuenta", "talk_fingersteepling"), H("senala", "talk_handrpointf01"), H("brazos", "dialogarmscrossedlistena"), C("apunta", QUIETO, M_ + "1hpaim.kf"), H("niega", "handsupnoharm"), C("dispara", QUIETO, M_ + "1hpattackright.kf"), C("cae", ID + "dadsdeath.kf")]),
    "vivo_sal": dict(nifs=[TRAJE, *MANOS, *cara("hairwavy", (45, 30, 15), viejo=True, gorra=True), HE + "1950stylehat/m/suithat.nif", W1 + "10mmpistol.nif"],
                     clips=[C("quieto", QUIETO), C("camina", CAMINA), H("escucha", "dialogarmscrossedlistena"), H("asiente", "talk_headnodsingle_neutral"), H("habla", "dialognobodyshifttalkc"), C("apunta", QUIETO, M_ + "1hpaim.kf"), C("dispara", QUIETO, M_ + "1hpattackright.kf")]),
    "vivo_clanden": dict(nifs=[AR + "1950stylecasual01/m/outfit.nif", *MANOS, *cara("hairmessy01", (101, 71, 50), "beardmustache"), dict(nif=HA + "beardgoatee.nif", tinte=[min(1, round((c / 255) ** 1.6 * 3.0, 3)) for c in (101, 71, 50)])],
                         clips=[C("quieto", QUIETO), C("camina", CAMINA), H("explica", "dialognobodyshifttalkd"), H("niega", "talk_headshake_neutral"), H("brazos", "dialogarmscrossedtalka"), C("mapa", ID + "dlcanchbattlemappointmiddle.kf")]),
    "vivo_omerta": dict(nifs=[TRAJE, *MANOS, *cara("hairbase", (40, 27, 13)), HE + "1950stylehat/m/suithat.nif", W1 + "10mmsubmachinegun.nif"],
                        clips=[C("quieto", QUIETO), C("camina", CAMINA), C("apunta", QUIETO, M_ + "1hpaim.kf"), H("brazos", "dialogarmscrossedlistena")]),
    # ---- T5 Lanius
    "vivo_lanius": dict(nifs=[AR + "legatearmor/legatearmor.nif", AR + "legatearmor/legatearmorlh.nif", AR + "legatearmor/legatearmorrh.nif", HE + "legatehelm/legatehelm.nif", "meshes/weapons/2handmelee/legateswrod.nif"],
                        clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "2hmforward.kf"), C("apunta", QUIETO, M_ + "2hmaim.kf"), C("golpe", M_ + "2hmattackpower.kf"), H("piensa", "dialogarmscrossedlistena"), H("habla", "talk_handrpointf01"), H("asiente", "talk_headnodsingle_neutral"), C("paso", CAMINA)]),
    "vivo_hidebark": dict(nifs=["meshes/nvdlc02/armor/deadhorse/nvdlc02deadhorsestalking.nif", *MANOS, *cara("hairmessy02", (90, 80, 70), "beardmuttonchops"), WM + "hatchet.nif"],
                          clips=[C("quieto", QUIETO), C("furia", ID + "cheeringbotharmsup.kf"), C("ataca", M_ + "1hmattackforwardpower.kf"), C("golpe", M_ + "1hmattackrightpower.kf"), C("corre", CORRE, LO + "1hmfastforward.kf"), C("herido", ID + "dlcpittlayingonfloorinpain.kf"), C("cae", ID + "dadsdeath.kf"), C("camina", CAMINA)]),
    "vivo_tribu": dict(nifs=["meshes/nvdlc02/armor/sorrows/nvdlc02sorrowsoutfit01.nif", *MANOS, *cara("hairmessy01", (30, 20, 12))],
                       clips=[C("quieto", QUIETO), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("arrodilla", ID + "dlc05samuraikneelenter.kf"), C("teme", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf"), H("alto", "handsupnoharm"), C("camina", CAMINA)]),
    "vivo_tribu_2": dict(nifs=["meshes/nvdlc02/armor/sorrows/nvdlc02sorrowsoutfit02.nif", *MANOS, *cara("hairraiderspike", (30, 20, 12))],
                         clips=[C("quieto", QUIETO), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("teme", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf"), H("alto", "handsupnoharm")]),
    "vivo_tribu_a": dict(nifs=["meshes/nvdlcpre2/armor/preordarmortribalraiding/outfitm.nif", *MANOS, *cara("hairmessy01", (30, 20, 12))],
                          clips=[C("quieto", QUIETO), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("teme", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf"), H("alto", "handsupnoharm")]),
    "vivo_tribu_b": dict(nifs=[AR + "wastelandclothing03/outfitm.nif", *MANOS, *cara("hairraiderspike", (30, 20, 12))],
                          clips=[C("quieto", QUIETO), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("teme", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf"), H("alto", "handsupnoharm")]),
    "vivo_tribu_c": dict(nifs=[AR + "wastelandsettler02/m/outfit.nif", *MANOS, *cara("hairmessy02", (46, 30, 18), "beardmuttonchops")],
                          clips=[C("quieto", QUIETO), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("teme", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf"), H("alto", "handsupnoharm")]),
    "vivo_tribu_d": dict(nifs=[AR + "wastelandclothing05/outfitm.nif", *MANOS, *cara("hairwavyold", (34, 24, 16))],
                          clips=[C("quieto", QUIETO), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("teme", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf"), H("alto", "handsupnoharm")]),
    "vivo_tribu_e": dict(nifs=[AR + "wastelandclothing02/outfitm.nif", *MANOS, *cara("hairbase", (24, 16, 10))],
                          clips=[C("quieto", QUIETO), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("teme", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf"), H("alto", "handsupnoharm")]),
    "vivo_cacique": dict(nifs=["meshes/nvdlcpre2/armor/preordarmortribalraiding/outfitm.nif", "meshes/nvdlc02/armor/saltwounds/nvdlc02saltwounds.nif", *MANOS, *cara("hairwavyold", (150, 150, 146), viejo=True)],
                         clips=[C("quieto", QUIETO), C("arrodilla", ID + "dlc05samuraikneelenter.kf"), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), H("alto", "handsupnoharm"), C("cae", ID + "dadsdeath.kf")]),
    "vivo_cesar": dict(nifs=[AR + "caesar/caesar.nif", *MANOS, *cara(None, (90, 80, 70), viejo=True)],
                       clips=[C("quieto", QUIETO), H("habla", "dialognobodyshifttalka"), H("ofrece", "talk_handrpointf01"), H("brazos", "dialogarmscrossedlistena"), C("camina", CAMINA)]),
    "vivo_recluta": dict(nifs=[LEGR, *MANOS, *cara(None), CASCO_L + "legionhelmetbase.nif", WM + "leadpipe.nif"],
                         clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "1hmforward.kf"), C("alza", QUIETO, M_ + "1hmaimup.kf"), C("golpe", M_ + "1hmattackrightdown_a.kf"), C("cae", ID + "dadsdeath.kf"), C("rodilla", ID + "dlc05samuraikneel_dynamicidle.kf"), C("arrodilla", ID + "dlc05samuraikneelenter.kf"), C("firme", QUIETO, M_ + "1hmaim.kf"), H("mira", "talk_headshake_sad")]),
    "vivo_centurion": dict(nifs=[AR + "legion/legionvexillarius.nif", *MANOS, *cara(None), CASCO_L + "legionfeatherhead01.nif", WM + "machete.nif"],
                           clips=[C("quieto", QUIETO), C("camina", CAMINA, LO + "1hmforward.kf"), C("senala", ID + "dlcpittnpcpointingright.kf"), H("cuenta", "talk_handrpointr01"), H("brazos", "dialogarmscrossedlistena")]),
    # ropa civil del juego para los que mueren en los casinos y la viejita de la risa: extras
    "vivo_huesped": dict(nifs=[AR + "1950stylesuit/m/outfit.nif", *MANOS, *cara("hairwavy", (70, 50, 30))],
                         clips=[C("quieto", QUIETO), C("camina", CAMINA), C("corre", CORRE), C("tose", ID + "3rdp_cowering.kf"), C("cae", ID + "dadsdeath.kf")]),
}


def prn(ruta):
    b = open(ruta, "rb").read()
    i = b.find(b"\x03\x00\x00\x00Prn")
    if i < 0:
        return None
    n = struct.unpack_from("<I", b, i + 7)[0]
    s = b[i + 11:i + 11 + n].decode("latin-1", "replace") if 0 < n < 60 else None
    return s if s and (s.startswith("Bip") or s in ("Weapon", "SideWeapon", "Weapon2")) else None


def existe(r):
    return any(b for b in [MO.bsa.buscar(MO._abre(MO.JUEGOS["fo"]["mallas"]), r)])


def plan(n):
    e = PERS[n]
    nifs, falta = [], []
    for x in e["nifs"]:
        x = dict(nif=x) if isinstance(x, str) else dict(x)
        if not existe(x["nif"]):
            falta.append(x["nif"]); continue
        r, f = MO.preparar("fo", [x["nif"]], estricto=False)
        falta += f
        x["ruta"] = r[0]; x["hueso"] = prn(r[0]) or ("Weapon" if "/weapons/" in x["nif"] else "Bip01 Head"); x.pop("nif")
        if x["hueso"] == "Weapon":
            x.setdefault("quita", r"^weapon:|casing|speedloader|backpack|hose|^flamer:")
        nifs.append(x)
    clips = []
    for c in e["clips"]:
        mal = [k for k in c["kfs"] if not existe(k)]
        if mal:
            falta += mal; continue
        c = dict(c, kfs=[MO.preparar("fo", [k])[0][0] for k in c["kfs"]])
        if c.get("piernas"):
            c["piernas"] = MO.preparar("fo", [c["piernas"]])[0][0]
        clips.append(c)
    q = e.get("esq", ESQ)
    return dict(salida=(AQ + f"modelos/{n}_s15.glb" if e.get("propio") else f"{MO.KIT}/{MO.JUEGOS['fo']['carpeta']}/{n}.glb"), esq=MO.preparar("fo", [q])[0][0], nifs=nifs, clips=clips, kit=RAIZ + "/nucleo/atlas3d/bethesda",
                pynifly=MO.PYNIFLY, fps=e.get("fps", 20)), falta


if __name__ == "__main__":
    seco = "--seco" in sys.argv
    pedir = [a for a in sys.argv[1:] if not a.startswith("--")] or list(PERS)
    os.makedirs(AQ + "_planes", exist_ok=True)
    for n in pedir:
        if "--faltan" in sys.argv and os.path.exists(f"{MO.KIT}/{MO.JUEGOS['fo']['carpeta']}/{n}.glb"):
            continue
        p, falta = plan(n)
        json.dump(p, open(AQ + f"_planes/{n}.json", "w", encoding="utf-8"), indent=1)
        print("==", n, len(p["nifs"]), "nif", len(p["clips"]), "clips", [(os.path.basename(x["ruta"]), x["hueso"]) for x in p["nifs"] if x["hueso"]] if seco else "", "FALTA:" if falta else "", falta, flush=True)
        if seco:
            continue
        r = subprocess.run([MO.BLENDER, "-b", "--factory-startup", "--python", AQ + "persona_blender.py", "--", AQ + f"_planes/{n}.json"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        print("\n".join(l for l in r.stdout.splitlines() if l.startswith(("CLIP", "GLB", "AVISO", "MALLA", "MAT"))), flush=True)
        if r.returncode or "GLB" not in r.stdout or "Traceback" in r.stdout + r.stderr:
            print((r.stdout + r.stderr)[-2200:], flush=True)
    if not seco:                                                 # ojos en su cuenca, caída corta y la CARA/ropa de cada PNJ (identidad, 28-dic)
        todo = len(pedir) == len(PERS); T1 = {"vivo_carla", "vivo_jeannie", "vivo_boone", "vivo_esclavista", "vivo_esclavista_2"}      # con nombres, SOLO esos (los de la T1 congelada no se tocan)
        for g, ar in (("_ojos.py", [f"{MO.KIT}/{MO.JUEGOS['fo']['carpeta']}/{n}.glb" for n in pedir]), ("_cara.py", [n[5:] for n in pedir if n[5:] in "jeannie boone alice cass curtis hsu crenshaw nero sal clanden hidebark cesar lanius".split()]),
                      ("_desploma.py", [n[5:] for n in pedir if n[5:].startswith("tribu") or n[5:] in ("crenshaw", "jeannie", "huesped")])):
            if not todo and not ar: continue
            r = subprocess.run([sys.executable, "-X", "utf8", AQ + g, *([] if todo else ar)], cwd=AQ, capture_output=True, text=True, encoding="utf-8", errors="replace")
            print(g, r.stdout[-1500:], r.stderr[-1500:], flush=True)
