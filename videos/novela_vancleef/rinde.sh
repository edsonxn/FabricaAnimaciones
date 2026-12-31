#!/bin/bash
# uso: rinde.sh <escena> …  → copia toma/<escena>.json a toma_final/ (congelada: seguir editando no la toca) y render/<escena>.mp4 1080p + render/<escena>_sfx.json; un turno de GPU por escena
cd /c/FabricaAnimaciones; D=videos/novela_vancleef; export PYTHONIOENCODING=utf-8 PYTHONUTF8=1; mkdir -p $D/render $D/toma_final
for n in "$@"; do cp $D/toma/$n.json $D/toma_final/$n.json; (cd $D && python sfx_p1.py $n && cp toma/render/${n}_sfx.json render/); done
for n in "$@"; do
  i=$(date +%s)
  python nucleo/atlas3d/turno.py --yo novela_vancleef "python videos/novela_ermitano/reintenta.py $D/toma_final/$n.json $D/render/$n.mp4" > $D/_final_$n.log 2>&1 || { echo "FALLO $n" | tee -a $D/_final.txt; tail -n 5 $D/_final_$n.log | cut -c1-300; continue; }
  echo "$n listo · $(date +%H:%M) · $(( $(date +%s)-i )) s contando la fila · $(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/render/$n.mp4) s de video" | tee -a $D/_final.txt
done
