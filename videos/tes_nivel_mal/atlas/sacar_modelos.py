# -*- coding: utf-8 -*-
"""Modelos REALES de Skyrim SE para las tomas Atlas de tes_nivel_mal (24-dic-2026). Mecanismo de builds_trampa.
  python nucleo/atlas3d/turno.py --yo tes_nivel_mal "python -I -X utf8 videos/tes_nivel_mal/atlas/sacar_modelos.py"
"""
import json, os, struct, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(RAIZ)
MT = "videos/_kit_atlas3d/modelos_tes/"
W = "meshes/architecture/whiterun/wrbuildings/"; S = "meshes/armor/steel/"; G = "meshes/clutter/giant/"
OBJ = {
    "cangrejo": "meshes/actors/mudcrab/character assets/mcrab1.nif", "mamut": "meshes/actors/mammoth/character assets/mammothwild.nif",
    "gigante": "meshes/actors/giant/character assets/giant.nif", "maza_gigante": "meshes/weapons/giant/giantclub.nif",
    "fogata_gigante": G + "giantcampfire01burningnoland.nif", "fogata_gigante_off": G + "giantcampfire01off.nif",
    "craneo_mamut": "meshes/clutter/bones/mammothskull1.nif", "dedo_gigante": "meshes/clutter/ingredients/giantstoe.nif",
    "huevas": "meshes/_byoh/clutter/ingredients/salmonroe01.nif",
    "cerradura": "meshes/interface/lockpicking/lockpicklock01.nif", "ganzua_ui": "meshes/interface/lockpicking/lockpick01.nif",
    "ganzua": "meshes/clutter/common/lockpick.nif", "punal_ui": "meshes/interface/lockpicking/lockpickshiv01.nif",
    "lingote_hierro": "meshes/dungeons/mines/ore/ingotiron01.nif", "lingote_oro": "meshes/dungeons/mines/ore/ingotgold.nif",
    "horno_fundir": "meshes/clutter/smelter/smelter01.nif", "fragua": "meshes/clutter/blacksmith/blacksmithforge01/blacksmithforge01.nif",
    "jorrvaskr": W + "wrjorvaskr01.nif", "templo_kynareth": W + "wrtempleofk01.nif", "estatua_ysgramor": "meshes/clutter/statues/statueysgramor.nif",
    "coraza_hierro": "meshes/armor/iron/male/cuirassgnd.nif", "botas_hierro": "meshes/armor/iron/male/bootsgnd.nif",
    "casco_hierro": "meshes/armor/iron/f/helmetgnd.nif", "casco_acero": S + "helmetsteelgo.nif", "coraza_acero": S + "cuirasssteelgo.nif",
    "botas_acero": S + "bootssteelgo.nif", "guantes_acero": S + "gauntletssteelgo.nif",
    "pocion_salud": "meshes/clutter/potions/potionfortifyhealthextreme.nif", "mesa_alquimia": "meshes/furniture/workbenches/alchemyworkbench01.nif",
    "gema_grande": "meshes/clutter/soulgem/soulgemgrand01.nif", "gema_menor": "meshes/clutter/soulgem/soulgempetty01.nif",
    "daga_daedrica": "meshes/weapons/daedric/daedricdagger.nif", "escudo_acero": "meshes/armor/steel/shield.nif", "flecha_acero": "meshes/weapons/steel/steelarrow.nif",
    "daga_acero": "meshes/weapons/steel/steeldagger.nif", "coraza_elfica": "meshes/armor/elven/m/cuirassgnd.nif", "casco_elfico": "meshes/armor/elven/m/helmetgnd.nif",
    "flecha_vuelo": "meshes/weapons/steel/steelarrowflight.nif", "forja_cielo": "meshes/architecture/whiterun/wrterrain/wrskyforge01.nif",
    # utilería (24-dic): campamento de gigantes, herrería, orilla del lago
    "huesos_colgados": G + "gianthangingbones.nif", "asador_gigante": G + "giantspit01.nif", "obelisco_gigante": G + "giantobelisk01.nif", "cubo_mamut": G + "mammothcontainer01.nif",
    "costillar_mamut": "meshes/clutter/bones/mammothribcage.nif", "lena": "meshes/clutter/firewood/firewoodpilemedium01.nif", "tronco": "meshes/landscape/trees/treepineforestcutlog01.nif",
    "piel_oso": "meshes/clutter/ingredients/bearpelt.nif", "olla": "meshes/clutter/kettle01.nif", "madera_lago": "meshes/landscape/trees/tundradriftwood01.nif",
    "afiladora": "meshes/clutter/blacksmith/blacksmithsharpeningwheelstatic.nif", "banco_herrero": "meshes/clutter/blacksmith/blacksmithworkbench01.nif", "curtidor": "meshes/clutter/common/tanningrack01.nif",
    "barril": "meshes/clutter/barrel01.nif", "cofre": "meshes/clutter/containers/chest01/chest01.nif", "saco": "meshes/clutter/containers/miscsack02large.nif",
    "plato": "meshes/clutter/dining set/basicplate01.nif",
}
CONJ = {   # armadura completa puesta (piezas con piel en el mismo cuerpo → un maniquí de pie)
    "armadura_acero": [S + "cuirass_1.nif", S + "boots_1.nif", S + "gauntlets_1.nif", S + "helmet_1.nif", S + "shield.nif"],
    "armadura_hierro": ["meshes/armor/iron/male/" + x for x in ("cuirasslight_1.nif", "boots_1.nif", "gauntlets_1.nif")] + ["meshes/armor/iron/male/helmet.nif"],
    "armadura_elfica": ["meshes/armor/elven/m/" + x for x in ("cuirass_1.nif", "boots_1.nif", "gauntlets_1.nif", "helmet_1.nif")]}
CONJ["guerrero_espada"] = CONJ["armadura_hierro"] + ["meshes/weapons/daedric/daedricsword.nif"]; CONJ["guerrero_arco"] = CONJ["armadura_hierro"] + ["meshes/weapons/boundweapons/boundbow.nif"]      # armas vinculadas = las daédricas en morado
_CAB = "meshes/actors/character/character assets/"
for _n in CONJ: CONJ[_n] = CONJ[_n] + [_CAB + "malehead.nif", _CAB + "eyesmale.nif"]      # cabeza y cuello del juego: sin ellos la armadura se ve hueca
MODO = {"armadura_acero": "escudo", "guerrero_espada": "tajo", "guerrero_arco": "arco"}
for _n, _l in CONJ.items(): OBJ[_n] = _l[0]
TRANS = {"gema_grande", "gema_menor", "fogata_gigante", "huevas"}
ped = sys.argv[1:]
from concurrent.futures import ThreadPoolExecutor
def uno(n):
    env = dict(os.environ, **({} if n in TRANS else {"NIF_OPACO": "1"}), **({"NIF_ANIMAR": os.path.abspath("videos/tes_nivel_mal/atlas/mazo_gigante.py")} if n == "gigante" else {"NIF_ANIMAR": os.path.abspath("videos/tes_nivel_mal/atlas/pose_armadura.py"), "POSE_MODO": MODO.get(n, "")} if n in CONJ else {}))
    extra = [OBJ["maza_gigante"]] if n == "gigante" else CONJ.get(n, [""])[1:]
    r = subprocess.run([sys.executable, "-I", "-X", "utf8", "nucleo/atlas3d/bethesda/modelo.py", "tes", n, OBJ[n], *extra],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    f = MT + n + ".glb"
    if n.startswith("guerrero_") and os.path.exists(f):      # el arma vinculada BRILLA (emisión propia; el cuerpo no)
        b = open(f, "rb").read(); L_ = struct.unpack("<I", b[12:16])[0]; j = json.loads(b[20:20 + L_])
        for m in j["materials"]:
            if any(k in m.get("name", "").lower() for k in ("sword", "bow")): m["emissiveFactor"] = [.55, .26, 1.0]
        q = json.dumps(j).encode(); q += b" " * (-len(q) % 4); r_ = b[20 + L_:]
        open(f, "wb").write(b[:8] + struct.pack("<I", 20 + len(q) + len(r_)) + struct.pack("<I", len(q)) + b[16:20] + q + r_)
    print(n, r.returncode, os.path.getsize(f) // 1024 if os.path.exists(f) else "—", "KB", (r.stdout + r.stderr).strip().splitlines()[-(25 if n == "gigante" or n in CONJ else 2):], flush=True)
L = ped + [n for n in OBJ if n not in ped and not os.path.exists(MT + n + ".glb")]
with ThreadPoolExecutor(3) as ex: list(ex.map(uno, L))
