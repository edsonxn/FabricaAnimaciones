# -*- coding: utf-8 -*-
"""Utilería suelta de las 6 tomas (New Vegas) → videos/_kit_atlas3d/modelos_fo/. Lo que se mueve vive en personas.py.
  python nucleo/atlas3d/turno.py --yo fo_misiones_crueles "python -I -X utf8 videos/fo_misiones_crueles/atlas/sacar_modelos.py [nombre …|--faltan]" """
import os, subprocess, sys
os.chdir("C:/FabricaAnimaciones")
K = "nucleo/atlas3d/bethesda/"; W = "meshes/architecture/wasteland/"; B = "meshes/clutter/bathroom/"
A, C_ = "meshes/architecture/", "meshes/clutter/"
PEDIDO = {
    # T1
    **{f"pasto_{i}": f"meshes/landscape/grass/grasswasteland0{i}.nif" for i in (1, 2, 3, 4, 6, 7)},
    "plato_lamina": C_ + "food/foodplate01.nif", "calavera": C_ + "skeleton/skull.nif", "pila_autos": "meshes/vehicles/wreckage/carstack04.nif", "llantas_torre": C_ + "junk/tirestack01.nif",
    # T2-T6 (30-dic; sin Blender: nif_cpu.py pieza)
    "maiz_sano": "meshes/landscape/plants/maize_healthyp_group1.nif", "maiz_seco": "meshes/landscape/plants/maize_withered_group1.nif", "surco": "meshes/landscape/cropfurrowlongnv.nif",
    "maleta": C_ + "junk/suitcase01.nif", "baul_viaje": C_ + "chest/steamertrunk01.nif", "banca_strip": C_ + "nvbusbench/nvbusbench.nif", "llave_inglesa": C_ + "junk/wrench01.nif", "lavabo": B + "sink01.nif",
    "collar_esclavo": "meshes/armor/headgear/slavecollar/slavecollargo.nif", "portapapel": C_ + "office/clipboard02.nif", "caja_madera": "meshes/dlc03/clutter/watercrate/nv_cratebosgeneric01.nif",
    "securitron": ["meshes/creatures/nvsecuritron/nvsecuritron.nif", "meshes/creatures/nvsecuritron/nvsecuritronpolicescreen01.nif"], "letrero_rey": C_ + "kings/kingssign.nif",
    "granero": C_ + "farm/barn01.nif", "molino": C_ + "farm/windmill_nv.nif",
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
