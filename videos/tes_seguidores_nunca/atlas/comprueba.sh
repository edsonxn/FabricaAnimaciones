#!/bin/bash
# comprueba los mp4 (medida, duración contra _lista.json, negros, congelados) y junta sus hojas: bash comprueba.sh salida.jpg toma…
cd /c/FabricaAnimaciones; A=videos/tes_seguidores_nunca/atlas; s=$1; shift
for n in "$@"; do echo "$n $(ffprobe -v error -select_streams v -show_entries stream=width,height,r_frame_rate,duration -of csv=p=0 $A/render/$n.mp4) lista $(python -c "import json;a=json.load(open('$A/tomas/_lista.json'))['$n'];print(round(a[1]-a[0],2),a)")"
  ffmpeg -hide_banner -i $A/render/$n.mp4 -vf "blackdetect=d=0.05:pix_th=0.06,freezedetect=n=0.0003:d=0.7" -an -f null - 2>&1 | grep -i "black_start\|freeze_"; done
python -I - "$A/rev" "$s" "$@" <<'P'
import sys
from PIL import Image
R,s,*n=sys.argv[1:]; a=[Image.open(f'{R}/hoja_{q}.jpg') for q in n]
o=Image.new('RGB',(sum(i.width for i in a),max(i.height for i in a))); x=0
for i in a: o.paste(i,(x,0)); x+=i.width
o.save(f'{R}/{s}',quality=88)
P
