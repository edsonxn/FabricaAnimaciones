# -*- coding: utf-8 -*-
"""PEDIDO DE MODELOS (= pedido_exports de WoW, §R63) de fo_armas_nunca, sacados de corrido de Fallout: New Vegas + DLC
→ videos/_kit_atlas3d/modelos_fo/*.glb (no van a git; quedan en la biblioteca). Armas y lugares de `investigacion.md` (19-dic):
lo que no salga en el guion final no se usa. FO3 y FO4 NO están instalados: Liberty Prime (solo su esqueleto en NV), la celda
Tunnels, el Yangtze… van con clip real.
  python -I -X utf8 videos/fo_armas_nunca/atlas/sacar_modelos.py [nombre …|tanda1]     (por turno.py: usa Blender)
Armas = objetos PLANOS: en la toma se miden con `ancho`, nunca con `alto` (§8.20).
"""
import os
import subprocess
import sys

K = "nucleo/atlas3d/bethesda/"
SB = "meshes/creatures/smspinebreaker/"
_DE_PIE = "meshes/characters/_male/locomotion/mtidle.kf"
_ESQ_H = "meshes/characters/_male/skeleton.nif"


def _HUMANO(traje, *extra):
    """Traje + cabeza + manos de varón humano (pose_kf.py los cuelga de una sola armadura; copiado de fo_24_horas)."""
    return [traje, "meshes/characters/head/headhuman.nif", "meshes/characters/_male/lefthand.nif",
            "meshes/characters/_male/righthand.nif", *extra]

PEDIDO = {
    # --- armas (NV, y las de FO3 que NV comparte) ---
    "arma_granada_sagrada": "meshes/weapons/1handgrenadethrow/grenade_holy.nif",       # 15 · Granada fragmentación sagrada
    "arma_blaster_alien": "meshes/weapons/1handpistol/alienblaster.nif",                # 14 · Lanza de fuego (FO3) = blaster alien
    "arma_espada_lily": "meshes/weapons/2handmelee/lilyweapon.nif",                     # 13 · espada de vertibird de Lily
    "arma_pistola_10mm": "meshes/weapons/1handpistol/10mmpistol.nif",                   # 12 · 10 mm de Sonora Cruz
    "arma_rorschach_1": "meshes/clutter/rorchachtest/rorschachtest01.nif",              # 11 · Rorschach Drawing (las láminas)
    "arma_rorschach_2": "meshes/clutter/rorchachtest/rorschachtest02.nif",
    "arma_rorschach_3": "meshes/clutter/rorchachtest/rorschachtest03.nif",
    "artilleria_nellis": "meshes/vehicles/nvnellisartillery/nvnellisartillery_static.nif",  # 10 · Nellis Artillery (VEHÍCULO §8.19)
    "arma_revolver_44": "meshes/weapons/1handpistol/44magnumrevolver.nif",              # 5 · .44 del Forastero Misterioso
    "arma_revolver_44_unico": "meshes/weapons/1handpistol/44magnumrevolverunique.nif",
    "arma_rifle_laser": "meshes/weapons/2handrifle/laserrifle.nif",                     # 4 · The Disintegrator (rifle láser)
    "arma_rifle_laser_unico": "meshes/weapons/2handrifle/laserrifleunique.nif",
    "arma_mochila_esclavo": "meshes/weapons/hand2hand/nv_slavebackpackweapon.nif",      # reserva · Slave's Burden
    "arma_fatman": "meshes/weapons/2handlauncher/fatman.nif",
    "libro_guia_moira": "meshes/clutter/questitems/ms03survivalbook01.nif",
    "dedo_cortado": "meshes/clutter/questitems/severedfinger.nif",   # T6 · «por cada dedo» (20-dic)           # 12 · la Wasteland Survival Guide de Moira (20-dic)                           # reserva / comparación (Nuke de FO4)
    # --- lugares y utilería ---
    "iglesia_yermo": "meshes/architecture/wasteland/wastelandchurch01.nif",             # 15 · iglesia de Searchlight
    "letrero_iglesia_sl": "meshes/clutter/signnv/nv_sign_churchsl.nif",
    "ovni_estrellado": "meshes/vehicles/ufocrash.nif",                                   # 14 · «Unidentified Flying Debris» (§8.19: posa)
    "lily": dict(nifs=[SB + "nv_lily.nif"], kf=SB + "mtidle.kf", esq=SB + "skeleton.nif"),   # 13 · Lily de pie (nunca pose T)
    "lily_muerta": dict(nifs=[SB + "nv_lily.nif"], kf=SB + "2hmdeath.kf", esq=SB + "skeleton.nif", cuadro="fin"),   # 13 · su cadáver, tendida (20-dic)
    "lily_muerta_1gt": dict(nifs=[SB + "nv_lily.nif"], kf=SB + "1gtdeath.kf", esq=SB + "skeleton.nif", cuadro="fin"),
    "lily_muerta_2ha": dict(nifs=[SB + "nv_lily.nif"], kf=SB + "2hadeath.kf", esq=SB + "skeleton.nif", cuadro="fin"),
    "lily_muerta_2hh": dict(nifs=[SB + "nv_lily.nif"], kf=SB + "2hhdeath.kf", esq=SB + "skeleton.nif", cuadro="fin"),
    "lily_muerta_2hl": dict(nifs=[SB + "nv_lily.nif"], kf=SB + "2hldeath.kf", esq=SB + "skeleton.nif", cuadro="fin"),
    "lily_muerta_2hr": dict(nifs=[SB + "nv_lily.nif"], kf=SB + "2hrdeath.kf", esq=SB + "skeleton.nif", cuadro="fin"),
    # --- 2.ª tanda (19-dic 23:15, guion congelado: p15-p9 + gancho) ---
    "gecko_dorado": dict(nifs=["meshes/creatures/nvgecko/nvgoldengecko.nif"], kf="meshes/creatures/nvgecko/mtidle.kf",
                         esq="meshes/creatures/nvgecko/skeleton.nif"),                  # 15 · los dos gecos dorados del sótano
    "caja_municion": "meshes/clutter/ammo/ammobox01.nif",                                # 15 · la caja de las granadas
    "arma_granada_frag": "meshes/weapons/1handgrenadethrow/grenadefrag.nif",            # 12 · el cebo = granada frag por fuera
    "minibomba": "meshes/weapons/2handlauncher/mininuke.nif",                              # 15 · sin Yermo Salvaje: dos minibombas
    "mirelurk": dict(nifs=["meshes/creatures/mirelurk/mirelurk.nif"], kf="meshes/creatures/mirelurk/mtidle.kf",
                     esq="meshes/creatures/mirelurk/skeleton.nif"),                      # 12 · los mirelurks que la ignoran
    "rata_topo": dict(nifs=["meshes/creatures/molerat/molerat.nif"], kf="meshes/creatures/molerat/mtidle.kf",
                      esq="meshes/creatures/molerat/skeleton.nif"),                      # 12 · «empieza por una rata topo»
    "arma_gauss": "meshes/weapons/2handrifle/gaussrifle.nif",                            # 1/gancho · el Faderator (rifle Gauss)
    "arma_gauss_unico": "meshes/weapons/2handrifle/gaussrifleunique.nif",
    "sombrero_vaquero": "meshes/armor/headgear/cowboyhat/cowboyhat.nif",
    # --- 3.ª tanda (20-dic, T2 · p14: el OVNI del Yermo Capital) ---
    "tanque_agua": "meshes/architecture/wasteland/watertower01.nif",                     # 14 · el arma atorada en lo alto
    "celula_alien": "meshes/ammo/alienpowercell.nif",                                    # 14 · las 24 células alienígenas
    "perro_albondiga": dict(nifs=["meshes/creatures/dog/dogskin.nif"], kf="meshes/creatures/dog/mtidle.kf",
                            esq="meshes/creatures/dog/skeleton.nif"),                    # 14 · «manda a Albóndiga a buscarla»
    "errante_refugio": dict(nifs=_HUMANO("meshes/armor/vaultsuit/m/outfit.nif"), kf=_DE_PIE, esq=_ESQ_H),   # 14 · tú, caminando
    "saqueador_pie": dict(nifs=_HUMANO("meshes/armor/raiderarmor01/m/outfit.nif"), kf=_DE_PIE, esq=_ESQ_H),  # 14 · «cualquier enemigo»
    # 20-dic · T5: los Boomers de Nellis (traje + gorro de aviador del juego), de pie
    "boomer_pie": dict(nifs=_HUMANO("meshes/armor/boomers/boomer_outfit01.nif", "meshes/armor/headgear/boomers/boomerhat01.nif"),
                       kf=_DE_PIE, esq=_ESQ_H),
    "boomer_pie_2": dict(nifs=_HUMANO("meshes/armor/boomers/boomer_outfit02.nif", "meshes/armor/headgear/boomers/boomerhat02.nif"),
                         kf=_DE_PIE, esq=_ESQ_H),
}
TANDA4 = ["boomer_pie", "boomer_pie_2"]
TANDA3 = ["tanque_agua", "celula_alien", "perro_albondiga", "errante_refugio", "saqueador_pie"]
TANDA1 = ["arma_granada_sagrada", "arma_blaster_alien", "arma_espada_lily", "arma_pistola_10mm", "arma_rorschach_1",
          "arma_rorschach_2", "arma_rorschach_3", "artilleria_nellis", "arma_revolver_44", "arma_revolver_44_unico",
          "arma_rifle_laser", "arma_rifle_laser_unico", "arma_mochila_esclavo", "arma_fatman", "iglesia_yermo",
          "letrero_iglesia_sl", "ovni_estrellado", "lily"]
TANDA2 = ["gecko_dorado", "caja_municion", "arma_granada_frag", "mirelurk", "rata_topo", "arma_gauss", "arma_gauss_unico",
          "sombrero_vaquero"]
pedir = {"tanda1": TANDA1, "tanda2": TANDA2, "tanda3": TANDA3, "tanda4": TANDA4}.get(" ".join(sys.argv[1:])) or sys.argv[1:] or list(PEDIDO)
for n in pedir:
    e, env = PEDIDO[n], dict(os.environ)
    if isinstance(e, dict):              # posado (pose_kf.py): el clip y el esqueleto van por variables de entorno
        env.update(NIF_POSE_KF=e["kf"], NIF_POSE_ESQUELETO=e["esq"], NIF_POSE_CUADRO=str(e.get("cuadro", "")))
        e = e["nifs"]
    cmd = [sys.executable, "-I", "-X", "utf8", K + "modelo.py", "fo", n, *([e] if isinstance(e, str) else e)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    print("==", n, r.returncode, "\n".join(l for l in r.stdout.splitlines() if l.startswith(("MALLAS", "GLB", "FALLA", "TEX", "POSE")))[-2500:]
          or (r.stdout + r.stderr)[-600:], flush=True)
