# -*- coding: utf-8 -*-
"""PERSONAJES ANIMADOS de las 6 tomas (fo_secretos_15), armados con lo que cada PNJ lleva en el .esm (npc.py) y con los
clips .kf del juego → videos/_kit_atlas3d/modelos_fo/vivo_*.glb (persona_blender.py: UNA armadura, varios clips con nombre).
  python nucleo/atlas3d/turno.py --yo fo_secretos_15 "python -I -X utf8 videos/fo_secretos_15/atlas/personas.py [nombre …]"
"""
import json, os, re, struct, subprocess, sys

RAIZ = "C:/FabricaAnimaciones"
os.chdir(RAIZ)
sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda")
import modelo as MO  # noqa: E402

AQ = RAIZ + "/videos/fo_secretos_15/atlas/"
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


RUBIO = (128, 104, 62)
REV = "meshes/weapons/1handpistol/44magnumrevolverunique.nif"
PERS = {
    # T4 · el Vagabundo Solitario: gabardina y sombrero de Lucas Simms, barba y la .44 (npc.py VMSTopsLonesomeDrifter)
    "vivo_drifter": dict(nifs=["meshes/armor/lucassimms/m/outfitm.nif", *MANOS, *cara("hairbuzzcut", (13, 11, 9), "beardchopper", gorra=True),
                               HE + "lucassimmshat/m/lucassimmshat.nif", dict(nif="meshes/animobjects/nv_guitar.nif", animobj=True)],
                         clips=[C("toca", ID + "specialidle_nvguitar.kf", t1=9), C("sentado", ID + "specialidle_nvguitar.kf", t1=9, piernas=ID + "dynamicidle_chairsit.kf")]),
    "vivo_drifter_pie": dict(nifs=["meshes/armor/lucassimms/m/outfitm.nif", *MANOS, *cara("hairbuzzcut", (13, 11, 9), "beardchopper", gorra=True),
                                   HE + "lucassimmshat/m/lucassimmshat.nif", REV],
                             clips=[C("quieto", QUIETO), C("mira", QUIETO, M_ + "1hpaim.kf"), C("habla", QUIETO, ID + "dialognobodyshifttalka.kf"),
                                    C("camina", CAMINA)]),
    # T4 · el Forastero Misterioso con su Mágnum
    "vivo_forastero": dict(nifs=["meshes/armor/mysteriousstranger/outfitm.nif", *MANOS, *cara("hairbase", (52, 43, 37), gorra=True),
                                 "meshes/armor/mysteriousstranger/hatmysteriousstranger.nif", REV],
                           clips=[C("quieto", QUIETO), C("apunta", QUIETO, M_ + "1hpaim.kf"), C("dispara", QUIETO, M_ + "1hpattackright.kf"),
                                  C("camina", CAMINA, LO + "1hpforward.kf")]),
    # T2 · Benny con María (9 mm única) y su traje a cuadros
    "vivo_benny": dict(nifs=["meshes/armor/1950stylesuit/m/nv_outfit_benny.nif", *MANOS, *cara("hairpompadour", (40, 27, 13)),
                             "meshes/weapons/1handpistol/9mmunique.nif"],
                       clips=[C("quieto", QUIETO), C("apunta", QUIETO, M_ + "1hpaim.kf"), C("dispara", QUIETO, M_ + "1hpattackright.kf"),
                              C("camina", CAMINA)]),
    # T2 · los Grandes Khans (greatkhan_v2 = el de Jessup) y Chance
    "vivo_khan": dict(nifs=["meshes/armor/greatkhans/greatkhan_v2.nif", *MANOS, *cara("hairraiderspike", (119, 60, 0), "beardgoatee"),
                            HE + "bandanared/jessupbandana.nif"],
                      clips=[C("quieto", QUIETO), C("brazos", QUIETO, ID + "dialogarmscrossedlistena.kf"), C("camina", CAMINA)]),
    # 25-dic: rubio, melena y sin barba, como en el cómic All Roads, y SU cuchillo (chancesknife); copias de este video (atlas/modelos/*_s15.glb)
    "vivo_chance": dict(propio=1, nifs=["meshes/armor/greatkhans/greatkhan_v3.nif", *MANOS, *cara("hairwastelandf", RUBIO),
                              "meshes/weapons/1handmelee/chancesknife.nif"],
                        clips=[C("quieto", QUIETO), C("corre", CORRE, LO + "1hmfastforward.kf"), C("ataca", M_ + "1hmattackforwardpower.kf"),
                               C("herido", ID + "dlcpittlayingonfloorinpain.kf"), C("cae", ID + "dadsdeath.kf")]),
    "vivo_chance_pelo2": dict(propio=1, nifs=["meshes/armor/greatkhans/greatkhan_v3.nif", *MANOS, *cara("hairfemalecherry", RUBIO)], clips=[C("quieto", QUIETO)]),
    "vivo_chance_manos": dict(propio=1, nifs=["meshes/armor/greatkhans/greatkhan_v3.nif", *MANOS, *cara("hairwastelandf", RUBIO)],
                              clips=[C("quieto", QUIETO), C("camina", CAMINA), C("brazos", QUIETO, ID + "dialogarmscrossedlistena.kf"), C("agarra", QUIETO, M_ + "2hhaim.kf"), C("forcejea", QUIETO, M_ + "2hhattackloop.kf"), C("herido", ID + "dlcpittlayingonfloorinpain.kf")]),
    # T2 · un Demonio (Fiend) con lanzallamas
    "vivo_demonio": dict(nifs=["meshes/armor/raiderarmor01/m/outfit.nif", *MANOS, *cara(None), HE + "fiendhelmet/fiendhelmet.nif",
                               dict(nif="meshes/weapons/2handhandle/flamer.nif", dobla=[.42, .58, .74])],
                         clips=[C("apunta", QUIETO, M_ + "2hhaim.kf"), C("dispara", QUIETO, M_ + "2hhattackloop.kf"),
                                C("tuerce", QUIETO, M_ + "2hhaim.kf", dobla=[0, 105, .7]), C("huye", CORRE, LO + "2hhfastforward.kf", dobla=[105, 105, .1]),
                                C("cae", M_ + "2hldeath.kf")]),
    "vivo_demonio_2": dict(nifs=["meshes/armor/raiderarmor02/outfitm.nif", *MANOS, *cara(None), HE + "fiendhelmet/fiendhelmet02.nif",
                                 "meshes/weapons/2handmelee/fireaxe.nif"],
                           clips=[C("apunta", QUIETO, M_ + "2hmaim.kf"), C("huye", CORRE, LO + "2hmfastforward.kf"), C("cae", ID + "dadsdeath.kf")]),
    # T2 · tú, el Mensajero: traje del Refugio 21; cava con la pala del juego
    "vivo_mensajero": dict(nifs=["meshes/armor/leatherarmor/m/outfitm.nif", *MANOS, *cara("hairbase", (60, 40, 22)), "meshes/dlc04/weapons/2handmelee/dlc04shovel.nif"],
                           clips=[C("quieto", QUIETO), C("cava", ID + "dlc04shoveling.kf"), C("corre", CORRE, LO + "2hmfastforward.kf")]),
    # 25-dic: la pala de The Pitt con SU animación (la de dlc04 en el hueso del arma no llegaba al suelo)
    "vivo_mensajero_cava": dict(propio=1, nifs=["meshes/armor/leatherarmor/m/outfitm.nif", *MANOS, *cara("hairbase", (60, 40, 22)), dict(nif="meshes/dlcpitt/animobject/dlcpittshovelanimobject.nif", animobj=True)],
                                clips=[C("cava", ID + "dlcpittshoveling01.kf"), C("cava2", ID + "dlcpittshoveling02.kf"), C("quieto", ID + "dlcpittshovelingrightidle.kf"), C("quieto2", ID + "dlcpittshovelingleftidle.kf")]),
    "vivo_mensajero_libre": dict(nifs=["meshes/armor/leatherarmor/m/outfitm.nif", *MANOS, *cara("hairbase", (60, 40, 22))],
                                 clips=[C("quieto", QUIETO), C("camina", CAMINA), C("cae", ID + "dadsdeath.kf"), C("saquea", ID + "dlc04gardeningkneela.kf", t1=6),
                                        C("sentado", ID + "dlcpittsitfloordepresseda.kf", t1=6), C("levanta", ID + "dlc04gettingupheadscar.kf"),
                                        C("asoma", ID + "dlcanchpeeringaroundcorner.kf")]),
    "vivo_cazador": dict(esq="meshes/creatures/nvcazadores/skeleton.nif", nifs=["meshes/creatures/nvcazadores/nvcazadores.nif"],
                         clips=[C("vuela", "meshes/creatures/nvcazadores/locomotion/mtfastforward.kf", suelo=False),
                                C("pica", "meshes/creatures/nvcazadores/h2hattackforwardpower.kf", suelo=False)]),
    # T1 · Anthony House y sus empleados (trajes de 1950 del juego)
    "vivo_anthony": dict(nifs=["meshes/armor/1950stylesuit/m/outfit.nif", *MANOS, *cara("hairpompadour", (75, 50, 25), "beardmustache")],
                         clips=[C("quieto", QUIETO), C("camina", CAMINA), C("grita", ID + "dlcanchdrillsergentyelling.kf", t1=9), C("vigila", ID + "dlcanchpeeringaroundcorner.kf"),
                                C("senala", ID + "dlcpittnpcpointingright.kf"), C("teme", ID + "3rdp_cowering.kf"), C("habla", QUIETO, ID + "dialognobodyshifttalkb.kf")]),
    "vivo_empleado": dict(nifs=["meshes/armor/1950stylesuit/m/outfit.nif", *MANOS, *cara("hairbuzzcut", (48, 32, 14)), HE + "1950stylehat/m/suithat.nif"],
                          clips=[C("quieto", QUIETO), C("camina", CAMINA), C("teme", ID + "3rdp_cowering.kf"), C("llora", ID + "cryingstandinga.kf")]),
    "vivo_empleado_2": dict(nifs=["meshes/armor/wastelandsettler01/m/outfit.nif", *MANOS, *cara("hairbase", (90, 70, 40))],
                            clips=[C("quieto", QUIETO), C("camina", CAMINA), C("teme", ID + "cryingstandingb.kf")]),
    # T3 · el ermitaño de la radio y el hombre del micrófono de la universidad
    "vivo_radista": dict(nifs=["meshes/armor/wastelandsettler02/m/outfit.nif", *MANOS, *cara("hairwastelandm", (95, 90, 80), "beardfull"),],
                         clips=[C("opera", ID + "dlcanchradiooperator01.kf", t1=9), C("sentado", ID + "dlcpittsitfloordepresseda.kf", t1=8),
                                C("pinta", ID + "3rdp_specialidle_repairwall01.kf", t1=8), C("duerme", ID + "bedstirinsleepa.kf")]),
    "vivo_orador": dict(nifs=["meshes/armor/1950stylecasual01/m/outfit.nif", *MANOS, *cara("hairwastelandm", (80, 55, 30), "beardfull")],
                        clips=[C("grita", ID + "dlcanchdrillsergentyelling.kf", t1=9), C("senala", ID + "dlcpittnpcpointingright.kf")]),
    # T5 · Ulises con la bandera; T6 · Elijah, holograma de seguridad, RNC y Legión con su arma
    "vivo_ulises": dict(nifs=["meshes/nvdlc04/armor/ulysses/ulysses_oldworld_npc.nif", "meshes/nvdlc04/armor/ulysses/ulysses_maskface.nif", *MANOS],
                        clips=[C("quieto", QUIETO), C("camina", CAMINA), C("brazos", QUIETO, ID + "dialogarmscrossedlistena.kf"), C("habla", QUIETO, ID + "dialognobodyshifttalka.kf")]),
    "vivo_elijah": dict(nifs=["meshes/nvdlc01/armor/elijah/nvdlc01elijahsrobes.nif", *MANOS, *cara("hairwavyold", (192, 192, 192), "beardfullold", viejo=True)],
                        clips=[C("quieto", QUIETO), C("habla", QUIETO, ID + "dialognobodyshifttalkc.kf"), C("alza", ID + "cheeringbotharmsup.kf"),
                               C("senala", ID + "dlcpittnpcpointingright.kf"), C("brazos", QUIETO, ID + "dialogarmscrossedtalka.kf")]),
    "vivo_holograma": dict(esq="meshes/nvdlc01/creatures/hologram/skeleton.nif", nifs=["meshes/nvdlc01/creatures/hologram/nvdlc01securityholo.nif"],
                           clips=[C("quieto", "meshes/nvdlc01/creatures/hologram/mtidle.kf"), C("dispara", "meshes/nvdlc01/creatures/hologram/1hpattackright.kf"),
                                  C("camina", "meshes/nvdlc01/creatures/hologram/locomotion/mtforward.kf")]),
    "vivo_rnc": dict(nifs=["meshes/armor/troupers/armornvncrtrooper.nif", *MANOS, *cara(None), HE + "trooperhelmet/trooperhelm.nif",
                           "meshes/weapons/2handrifle/varmintrifle.nif"],
                     clips=[C("apunta", QUIETO, M_ + "2hraim.kf"), C("dispara", QUIETO, M_ + "2hrattack3.kf"), C("huye", CORRE, LO + "2hrfastforward.kf"),
                            C("cae", ID + "dadsdeath.kf")]),
    "vivo_legion": dict(nifs=["meshes/armor/legion/legionrecruit.nif", *MANOS, *cara(None), HE + "legionhelmets/legionhelmetbase.nif",
                              "meshes/weapons/1handmelee/machete.nif"],
                        clips=[C("apunta", QUIETO, M_ + "1hmaim.kf"), C("huye", CORRE, LO + "1hmfastforward.kf"), C("cae", ID + "dadsdeath.kf")]),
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
