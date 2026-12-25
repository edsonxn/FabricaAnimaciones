# -*- coding: utf-8 -*-
"""Utilería suelta de las 6 tomas (New Vegas) → videos/_kit_atlas3d/modelos_fo/. Lo que se mueve vive en personas.py.
  python nucleo/atlas3d/turno.py --yo fo_secretos_15 "python -I -X utf8 videos/fo_secretos_15/atlas/sacar_modelos.py [nombre …|--faltan]" """
import os, subprocess, sys
os.chdir("C:/FabricaAnimaciones")
K = "nucleo/atlas3d/bethesda/"; W = "meshes/architecture/wasteland/"; B = "meshes/clutter/bathroom/"
PEDIDO = {
    # T1
    "letrero_hh": "meshes/clutter/nv_htools_sign.nif", "puerta_bano": B + "bathroomstalldoor01.nif", "division_bano": B + "bathroomstalldivider01.nif",
    "inodoro": B + "toilet01.nif", "tablon_a": W + "woodplanks01nv.nif", "frasco_sangre": "meshes/clutter/food/bloodpack01.nif",
    "torreta_pie": dict(nifs=["meshes/creatures/sentryturret/sentryturret.nif"], kf="meshes/creatures/sentryturret/mtidle.kf", esq="meshes/creatures/sentryturret/skeleton.nif"),
    "torreta_techo": dict(nifs=["meshes/creatures/minisentryturret/minisentryturret.nif"], kf="meshes/creatures/minisentryturret/mtidle.kf", esq="meshes/creatures/minisentryturret/skeleton.nif"),
    "dinero": "meshes/clutter/junk/prewarmoney01.nif",
    "martillo": "meshes/clutter/junk/hammer01.nif",
    "alien_pie": dict(nifs=["meshes/dlc05/creatures/alien/dlc05alien1.nif"], kf="meshes/dlc05/creatures/alien/mtidle.kf", esq="meshes/dlc05/creatures/alien/skeleton.nif"),
    # T2
    "cuchillo_chance": "meshes/weapons/1handmelee/combatknife.nif", "cuchillo_chance_s15": "meshes/weapons/1handmelee/chancesknife.nif", "lanzallamas": "meshes/weapons/2handhandle/flamer.nif", "jeringa": "meshes/clutter/hospital/surgicalsyringe01.nif",
    "lapida_tabla": "meshes/clutter/graves/grave02a.nif", "pala": "meshes/dlc04/weapons/2handmelee/dlc04shovel.nif", "ficha_platino": "meshes/clutter/platinumchip/nv_platinumchip.nif", "lucky38_torre": "meshes/architecture/strip/lucky38_wl.nif",
    # T3
    "microfono": "meshes/clutter/microphone/microphone.nif", "bocina": "meshes/clutter/questitems/ms17loudspeakers01.nif",
    # T4
    "anuncio_sarsaparilla": "meshes/clutter/billboards/billboardheliosnv.nif", "magnum_44": "meshes/weapons/1handpistol/44magnumrevolverunique.nif", "guitarra_nv": "meshes/animobjects/nv_guitar.nif",
    # T5
    "candelero": "meshes/clutter/junk/nvcandlestick.nif",
    # T6
    "cohete_repconn": "meshes/architecture/repcon/reprocket.nif", "cohete_repconn_2": "meshes/architecture/repcon/replauncherrocket.nif",
    "cohete_repconn_3": "meshes/architecture/repconhq/rephqrocket01.nif",
    "torre_helios": "meshes/architecture/helios_one/heliosone_solartower.nif",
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
