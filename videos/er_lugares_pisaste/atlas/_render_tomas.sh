#!/bin/bash
# Render de las 8 tomas del Atlas en un solo turno de GPU (turno.py) + HUD → atlas/final/<n>.mp4. Salta las ya hechas.
cd C:/FabricaAnimaciones
V=videos/er_lugares_pisaste/atlas
CMDS=()
for n in T1_alfileres T2_capilla T3_dominula T4_nokron T5_sol T6_aldea T7_direccion T8_expediente; do
  [ -s $V/final/$n.mp4 ] && continue
  CMDS+=("python nucleo/atlas3d/render.py $V/tomas/$n.json $V/render/$n.mp4" "python $V/hud.py $n")
done
[ ${#CMDS[@]} -eq 0 ] && { echo "todas hechas"; exit 0; }
PYTHONUTF8=1 python nucleo/atlas3d/turno.py --yo er_lugares_pisaste "${CMDS[@]}"
echo "fin turno $?"; ls -la $V/final/
