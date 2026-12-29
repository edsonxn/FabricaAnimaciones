# -*- coding: utf-8 -*-
"""Utilería suelta de las 6 tomas (New Vegas) → videos/_kit_atlas3d/modelos_fo/. Lo que se mueve vive en personas.py.
  python nucleo/atlas3d/turno.py --yo fo_malvados_15 "python -I -X utf8 videos/fo_malvados_15/atlas/sacar_modelos.py [nombre …|--faltan]" """
import os, subprocess, sys
os.chdir("C:/FabricaAnimaciones")
K = "nucleo/atlas3d/bethesda/"; W = "meshes/architecture/wasteland/"; B = "meshes/clutter/bathroom/"
A, C_ = "meshes/architecture/", "meshes/clutter/"
PEDIDO = {
    # T1
    "dinky": A + "novac/novac_dino.nif", "caja_piso": C_ + "security/genericsafefloor01.nif", "boina_roja": "meshes/armor/headgear/red beret/red_beret.nif", "chapa_nuka": C_ + "junk/nukacolacap.nif",
    "cactus_barril_flor": "meshes/trees/barrel_cactus/nv_barrelcactus.nif", "cactus_barril_1": "meshes/trees/barrel_cactus/nv_barrelcactus01.nif", "cactus_barril_2": "meshes/trees/barrel_cactus/nv_barrelcactus02.nif", "cactus_barril_3": "meshes/trees/barrel_cactus/nv_barrelcactus03.nif",
    "dino_juguete": C_ + "dinotoy.nif",
    # T2
    "ceniza": "meshes/effects/nvashpile01.nif", "ceniza_2": "meshes/effects/ashpile01.nif", "carreta": "meshes/vehicles/nv_woodcart.nif", "caja_novac": "meshes/dlc03/clutter/watercrate/nv_cratebosgeneric01.nif",
    # T3
    "monorriel": A + "mccarran/nvmonorailcarengine.nif", "monorriel_anim": A + "mccarran/nvmonorailcarengineanimation.nif", "monorriel_ducto": A + "mccarran/nvmonorailcarvent.nif",
    "terminal01": A + "mccarran/nv_mccarran_terminal01_low.nif", "terminal03": A + "mccarran/nv_mccarran_terminal03_low.nif", "terminal05": A + "mccarran/nv_mccarran_terminal05wl.nif",
    "c4": "meshes/weapons/1handminedrop/c4.nif", "bomba_tiempo": "meshes/weapons/1handgrenadethrow/timebomb.nif", "detonador": "meshes/weapons/1handminedrop/c4detonator.nif", "baul": C_ + "footlocker/footlocker01.nif", "litera_rnc": "meshes/furniture/bedframe01bunkstatic.nif",
    "bomba_ducto": "meshes/dlcanch/clutter/questitems/dlcanchexplosivecharge01.nif", "avion_mc": "meshes/vehicles/nv_mccomplane01.nif",
    # T4
    "denario": C_ + "money/legionmoney1.nif", "aureo": C_ + "money/legionmoney25.nif", "tanque_cloro": C_ + "holdingtanks/holdingtank01.nif", "tanque_cloro_2": C_ + "holdingtanks/holdingtank04.nif",
    # T5
    "espada_legado": "meshes/weapons/2handmelee/legateswrod.nif", "casco_legado": "meshes/armor/headgear/legatehelm/legatehelm.nif", "tienda_soldado": A + "legion/cl_soldierstent01.nif", "estandarte_legion": "meshes/furniture/nv_legionflag.nif", "fogata_legion": "meshes/furniture/nv_firepita.nif",
}
if __name__ == "__main__":
    pedir = [a for a in sys.argv[1:] if not a.startswith("--")] or list(PEDIDO)
    for n in pedir:
        if "--faltan" in sys.argv and os.path.exists(f"videos/_kit_atlas3d/modelos_fo/{n}.glb"):
            continue
        e, env = PEDIDO[n], dict(os.environ)
        if isinstance(e, dict):
            env.update(NIF_POSE_KF=e["kf"], NIF_POSE_ESQUELETO=e["esq"], NIF_POSE_CUADRO=str(e.get("cuadro", "")))
            e = e["nifs"]
        r = subprocess.run([sys.executable, "-I", "-X", "utf8", K + "modelo.py", "fo", n, *([e] if isinstance(e, str) else e)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env)
        print("==", n, r.returncode, "\n".join(l for l in r.stdout.splitlines() if l.startswith(("MALLAS", "GLB", "FALLA", "POSE")))[-700:] or (r.stdout + r.stderr)[-500:], flush=True)
