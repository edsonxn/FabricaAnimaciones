# -*- coding: utf-8 -*-
"""PERSONAJES ANIMADOS de las 6 tomas (fo_misiones_crueles), armados con lo que cada PNJ lleva en el .esm (npc.py) y con los
clips .kf del juego → videos/_kit_atlas3d/modelos_fo/vivo_*.glb (persona_blender.py: UNA armadura, varios clips con nombre).
  python nucleo/atlas3d/turno.py --yo fo_misiones_crueles "python -I -X utf8 videos/fo_misiones_crueles/atlas/personas.py [nombre …]"
"""
import json, os, re, struct, subprocess, sys

RAIZ = "C:/FabricaAnimaciones"
os.chdir(RAIZ)
sys.path.insert(0, RAIZ + "/nucleo/atlas3d/bethesda")
import modelo as MO  # noqa: E402

AQ = RAIZ + "/videos/fo_misiones_crueles/atlas/"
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


def _tx(g, *n):
    return [dict(nif=x, tex=g) for x in n]


# 31-dic (revisor): sin `tex`, headghoul.nif sale con la cara HUMANA (su .nif apunta a HeadHuman.dds; el juego la cambia por raza)
_G = "C:/FabricaAnimaciones/videos/_kit_atlas3d/bethesda_crudo/fo/textures/characters/"; _T = "C:/FabricaAnimaciones/videos/fo_misiones_crueles/atlas/texturas/"
_CAB, _OJ = "meshes/characters/head/headghoul.nif", ("meshes/characters/head/eyelefthuman.nif", "meshes/characters/head/eyerighthuman.nif")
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
PERRO = "meshes/creatures/dog/"
_P = [C("quieto", PERRO + "mtidle.kf"), C("camina", PERRO + "locomotion/mtforward.kf"), C("corre", PERRO + "locomotion/mtfastforward.kf"), C("sienta", PERRO + "idleanims/specialidle_sit.kf"), C("jadea", PERRO + "idleanims/specialidle_happypant.kf"),
      C("ladra", PERRO + "idleanims/specialidle_happybark.kf"), C("husmea", PERRO + "idleanims/specialidle_sniff.kf"), C("mira", PERRO + "idleanims/mtspecialidle_lookright.kf"), C("mira_i", PERRO + "idleanims/mtspecialidle_lookleft.kf"), C("gime", PERRO + "idleanims/specialidle_whimper.kf")]
CARA_N = ["meshes/characters/head/headchild.nif", "meshes/characters/head/eyelefthumanchild.nif", "meshes/characters/head/eyerighthumanchild.nif"]
PERS = {
    # ---- T1 la chatarrería de Gibson
    "vivo_gibson": dict(nifs=[AR + "wastelandsettler03/f/outfit.nif", *MANOS_F, *cara_f("haircurlyf", (192, 192, 192), vieja=True)],
                        clips=[C("quieto", QUIETO), C("camina", CAMINA_F), C("llama", ID + "beckoningtochilda.kf"), C("llama2", ID + "beckoningtochildb.kf"), C("llama3", ID + "beckoningtochildtalk.kf"), H("habla", "dialogbodyshiftrightfemaletalka"), H("cadera", "handsonhip"), C("toma", ID + "npctaking.kf")]),
    "vivo_rey": dict(esq=PERRO + "skeleton.nif", nifs=[PERRO + "dogskin.nif", PERRO + "eyessetoneblue.nif"], clips=_P),
    "vivo_rex": dict(esq=PERRO + "skeleton.nif", nifs=[PERRO + "rex.nif", PERRO + "rex_skullcap.nif", PERRO + "eyessetyellow.nif"], clips=_P),
    # ---- T2 REPCONN: Chris Haversam (calvo, bigote, bata blanca)
    "vivo_chris": dict(nifs=[AR + "projectpuritydoctor/outfitm.nif", *MANOS, *cara(None, (75, 50, 25), "beardmustache")],
                       clips=[C("quieto", QUIETO), C("camina", LO + "male/mtforward.kf"), H("mira", "lookingaround"), C("repara", ID + "3rdp_specialidle_repairwall01.kf"), C("triste", ID + "cryingstandinga.kf"), H("habla", "dialogbodyshiftrighttalka")]),
    # ---- T5 el Strip
    "vivo_walter": dict(nifs=[AR + "ncr_gambler/ncr_gambler_m01.nif", *MANOS, *cara("haircombover", (130, 129, 123), "beardmustache", viejo=True, gorra=True), HE + "cowboyhat/cowboyhat.nif", HA + "glassesreading.nif"],
                        clips=[C("sentado", ID + "dynamicidle_chairsit.kf"), C("habla_s", ID + "sitchairtalka.kf"), C("quieto", QUIETO), H("habla", "dialogbodyshiftrighttalka"), C("camina", LO + "male/mtforward.kf")]),
    "vivo_ethel": dict(nifs=[AR + "ncr_gambler/ncr_gambler_f01.nif", *MANOS_F, *cara_f("hairbun", (193, 162, 147), vieja=True)],
                       clips=[C("sentada", ID + "dynamicidle_chairfemalesit.kf"), C("habla_s", ID + "chairfemaletalka.kf"), C("quieto", QUIETO), C("camina", CAMINA_F)]),
    "vivo_heck": dict(nifs=[AR + "ncr_gambler/ncr_gambler_m02.nif", *MANOS, *cara("hairmessy01", (174, 174, 174), "beardgoateewideold", viejo=True, gorra=True), HE + "cowboyhat/cowboyhat.nif"],
                      clips=[C("quieto", QUIETO), H("cadera", "handsonhip"), H("habla", "dialogbodyshiftrighttalka"), C("camina", LO + "male/mtforward.kf")]),
    # ---- T6 Cottonwood Cove: la señora Weathers (los niños, aparte) y Frank
    "vivo_weathers": dict(nifs=[AR + "wastelandclothing03/outfitf.nif", *MANOS_F, *cara_f("hairmessy03f", (24, 16, 7)), HE + "slavecollar/slavecollar.nif"],
                          clips=[C("quieto", QUIETO), C("camina", CAMINA_F), H("habla", "dialogbodyshiftrightfemaletalka"), C("llora", ID + "cryingstandingb.kf")]),
    "vivo_frank": dict(nifs=[AR + "republicans/republican_02.nif", *MANOS, *cara("hairmessy01", (95, 79, 69))],
                       clips=[C("quieto", QUIETO), H("habla", "dialogbodyshiftrighttalka"), C("corre", LO + "male/mtfastforward.kf"), C("llora", ID + "cryingstandinga.kf"), C("camina", LO + "male/mtforward.kf")]),
    # ---- T3 y T6 (30-dic): los rescatados del Refugio 34 (mono del refugio) y los dos hijos de Weathers (0x1364c8, 0x1364c7: mallas de niño del juego)
    "vivo_refugio_m": dict(nifs=[AR + "vaultsuit/m/outfit.nif", *MANOS, *cara("haircombover", (60, 45, 30))], clips=[C("quieto", QUIETO), C("camina", LO + "male/mtforward.kf"), H("mira", "lookingaround"), H("habla", "dialogbodyshiftrighttalka")]),
    "vivo_refugio_f": dict(nifs=[AR + "vaultsuit/f/outfit.nif", *MANOS_F, *cara_f("hairbun", (70, 45, 25))], clips=[C("quieto", QUIETO), C("camina", CAMINA_F), H("mira", "lookingaround"), C("llora", ID + "cryingstandingb.kf")]),
    "vivo_kenny": dict(nifs=[AR + "wastelandchild01/outfitm.nif", AR + "wastelandchild01/gloveml.nif", AR + "wastelandchild01/glovemr.nif", *CARA_N, dict(nif=HA + "hairmessy01child.nif", quita="^hat", tinte=[.07, .04, .02]), HE + "slavecollar/slavecollar.nif"], clips=[C("quieto", QUIETO), C("camina", LO + "male/mtforward.kf"), H("mira", "lookingaround")]),
    "vivo_sammy": dict(nifs=[AR + "wastelandchild03/outfitm.nif", AR + "wastelandchild01/gloveml.nif", AR + "wastelandchild01/glovemr.nif", *CARA_N, dict(nif=HA + "hairmessy01child.nif", quita="^hat", tinte=[.07, .04, .02]), HE + "slavecollar/slavecollar.nif"], clips=[C("quieto", QUIETO), C("camina", LO + "male/mtforward.kf"), H("mira", "lookingaround")]),
    # ---- T2 la Hermandad Brillante (REPCONGhoul1) y Jason El Iluminado (0x1428ed)
    "vivo_brillante": dict(nifs=[AR + "bosscribe/outfitm.nif", *_tx(_G + "ghoul/handmale.png", *MANOS), dict(nif=HA + "hairghoul01.nif", quita="^hat"), *_tx(_G + "ghoul/headhuman.png", _CAB), *_tx(_G + "eyes/eyeghoul.png", *_OJ)], clips=[C("quieto", QUIETO), H("mira", "lookingaround"), C("camina", LO + "male/mtforward.kf")]),
    "vivo_jason": dict(nifs=[AR + "jasonbright/brightbody.nif", *_tx(_T + "jason_mano.png", *MANOS), *_tx(_T + "jason_cara.png", _CAB), *_tx(_G + "eyes/eyeghoul.png", *_OJ)], clips=[C("quieto", QUIETO), H("habla", "dialogbodyshiftrighttalka"), H("mira", "lookingaround")]),
    # ---- T4 las otras dos candidatas
    "vivo_violetta": dict(esq=PERRO + "skeleton.nif", nifs=[PERRO + "dogvicious.nif", PERRO + "eyessetvicious.nif"], clips=_P),
    "vivo_lupa": dict(esq=PERRO + "skeleton.nif", nifs=[PERRO + "nv_mongrel.nif", PERRO + "eyessetyellow.nif"], clips=_P),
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
    if not seco:                                                 # ojos en su cuenca y la CARA de cada PNJ con nombre
        for g, ar in (("_ojos.py", [f"{MO.KIT}/{MO.JUEGOS['fo']['carpeta']}/{n}.glb" for n in pedir if PERS[n].get("esq") is None]), ("_cara.py", [n[5:] for n in pedir if n[5:] in "gibson chris walter ethel heck frank weathers".split()])):
            if not ar: continue
            r = subprocess.run([sys.executable, "-X", "utf8", AQ + g, *ar], cwd=AQ, capture_output=True, text=True, encoding="utf-8", errors="replace")
            print(g, r.stdout[-1500:], r.stderr[-1500:], flush=True)
