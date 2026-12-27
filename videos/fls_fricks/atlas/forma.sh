#!/bin/bash
# renders finales (dentro de turno.py), solo tomas con ✔ del revisor: bash forma.sh T1 [T2a …]
cd C:/FabricaAnimaciones; A=videos/fls_fricks/atlas; mkdir -p $A/render/_crudo
for t in "$@"; do i=$(date +%s); python nucleo/atlas3d/render.py $A/tomas/$t.json $A/render/_crudo/$t.mp4 && python -X utf8 $A/rotulos.py $t
  j=$(date +%s); python -X utf8 -c "import json,sys;d=json.load(open('$A/tomas/$t.json',encoding='utf8'))['a'];s=$j-$i;l=f'$t {d:.2f} s de toma · {s} s de reloj · {s/d:.1f} s por segundo · {d/s*3600:.0f} s/h';print(l);open('$A/render/tiempos.txt','a',encoding='utf8').write(l+chr(10))"; done
