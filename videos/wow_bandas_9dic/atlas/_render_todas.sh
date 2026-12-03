#!/bin/bash
# Renderiza las 13 tomas 3D UNA A UNA (regla: un render a la vez). Uso: bash videos/wow_bandas_9dic/atlas/_render_todas.sh
cd /c/FabricaAnimaciones
for n in K1_kalimdor K2_corte_tumulo K2b_corte_cima K3_hyjal K4_marjal K5_alianza_este K6a_rn_windsor K6b_rn_drakkisath K6c_rn_horda K7_cruce K8_horda_mundo K9_craneos K10_corte_guarida; do
  s=$(date +%s)
  PYTHONUTF8=1 python nucleo/atlas3d/render.py videos/wow_bandas_9dic/atlas/tomas/$n.json videos/wow_bandas_9dic/atlas/render/$n.mp4 > videos/wow_bandas_9dic/atlas/render/$n.log 2>&1
  echo "$n codigo=$? $(( $(date +%s) - s )) s"
done
echo FIN
