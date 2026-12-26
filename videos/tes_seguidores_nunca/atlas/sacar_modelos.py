# -*- coding: utf-8 -*-
"""Modelos REALES de Skyrim SE para las tomas Atlas de tes_seguidores_nunca (24-dic-2026). Mecanismo de builds_trampa.
  python nucleo/atlas3d/turno.py --yo tes_seguidores_nunca "python -I -X utf8 videos/tes_seguidores_nunca/atlas/sacar_modelos.py"
"""
import json, os, struct, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); os.chdir(RAIZ)
MT = "videos/_kit_atlas3d/modelos_tes/"
W = "meshes/architecture/whiterun/wrbuildings/"; S = "meshes/armor/steel/"; G = "meshes/clutter/giant/"
OBJ = {   # los que ya existen en modelos_tes/ no se repiten
    "skeever": "meshes/architecture/solitude/sthe winking skeever.nif", "letrero_skeever": "meshes/clutter/signage/solitude/signswinkingskeever.nif",
    "calor_vela": "meshes/architecture/windhelm/whcandlehearthinn.nif", "letrero_vela": "meshes/clutter/signage/windhelm/signwhcandlehearthinn.nif",
    "flauta": "meshes/clutter/common/flute01.nif", "laud": "meshes/clutter/common/lute01.nif", "pico": "meshes/clutter/common/pickaxe01.nif",
    "barca": "meshes/dungeons/ship/shiprowboat01.nif", "queso": "meshes/clutter/food/cheesewheel01a.nif", "queso_b": "meshes/clutter/food/cheesewheel02a.nif",
    "tienda": "meshes/architecture/tents/largenordictent01.nif", "tienda_chica": "meshes/architecture/tents/smallnordictent01.nif",
    "torre_telvanni": "meshes/dlc02/architecture/telvannitower/dlc2telvannitowermain01.nif", "casa_seta": "meshes/dlc02/architecture/telvannitower/dlc2telvannigourdhouseext01.nif",
    "perro": "meshes/actors/canine/dogstatic.nif", "establo": "meshes/architecture/whiterun/wrbuildings/wrhousestables01.nif", "heno": "meshes/clutter/hay/haybale01.nif",
    "entrada_mina": "meshes/landscape/rocks/rockcliffmineentrance02.nif", "hagraven": "meshes/actors/hagraven/character assets/hagraven.nif",
    "senal_alba": "meshes/clutter/signage/roadsigns/roadsigndawnstar01r.nif", "senal_riften": "meshes/clutter/signage/roadsigns/roadsignriften01.nif", "poste_senal": "meshes/clutter/signage/roadsigns/roadsignpost.nif",
    "senal_ventalia": "meshes/clutter/signage/roadsigns/roadsignwindhelm01.nif", "nota": "meshes/clutter/books/note01/note01.nif",
    "ataud": "meshes/clutter/coffins/nordiccoffinstatic01.nif", "sarcofago": "meshes/clutter/ruins/ruinssarcophagusvert01.nif",
}
_I = "meshes/armor/iron/male/"; _CAB = "meshes/actors/character/character assets/"      # tú = la armadura de hierro del Sangre de Dragón con espada de hierro
CONJ = {"heroe": [_I + "cuirasslight_1.nif", _I + "boots_1.nif", _I + "gauntlets_1.nif", _I + "helmet.nif", "meshes/weapons/iron/longsword.nif", _CAB + "malehead.nif", _CAB + "eyesmale.nif"]}
MODO, TRANS = {"heroe": "tajo"}, set()
OBJ["heroe"] = CONJ["heroe"][0]
ped = sys.argv[1:]
from concurrent.futures import ThreadPoolExecutor
def uno(n):
    env = dict(os.environ, **({} if n in TRANS else {"NIF_OPACO": "1"}), **({"NIF_ANIMAR": os.path.abspath("videos/tes_seguidores_nunca/atlas/mazo_gigante.py")} if n == "gigante" else {"NIF_ANIMAR": os.path.abspath("videos/tes_seguidores_nunca/atlas/pose_armadura.py"), "POSE_MODO": MODO.get(n, "")} if n in CONJ else {}))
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
