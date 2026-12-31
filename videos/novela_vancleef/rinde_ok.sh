#!/bin/bash
# 29-dic: antes de dibujar mide las caras y pone el revelado de cine (mide_foco.py + revelado.py) sobre la copia de toma_final/
# uso: rinde_ok.sh <escena> → render final de toma/_ok/<escena>.json (la copia con los dos ✔), un solo turno de GPU, y su comprobación (cuadros, detectores, hoja cada 2 s en previews/f_<escena>.jpg)
cd /c/FabricaAnimaciones; D=videos/novela_vancleef; n=$1; export PYTHONIOENCODING=utf-8 PYTHONUTF8=1; mkdir -p $D/render $D/toma_final
cp $D/toma/_ok/$n.json $D/toma_final/$n.json; [ -f $D/render/$n.mp4 ] && cp -n $D/render/$n.mp4 $D/render/_${n}_v1.mp4
i=$(date +%s); python nucleo/atlas3d/turno.py --yo novela_vancleef "python $D/mide_foco.py $n .3 $D/toma_final/$n.json" "python $D/revelado.py $n $D/toma_final/$n.json $D/toma_final/$n.json" "python videos/novela_ermitano/reintenta.py $D/toma_final/$n.json $D/render/$n.mp4" > $D/_final_$n.log 2>&1 || { echo "FALLO $n" | tee -a $D/_final.txt; tail -n 5 $D/_final_$n.log | cut -c1-300; exit 1; }
echo "$n listo · $(date +%H:%M) · $(( $(date +%s)-i )) s contando la fila" | tee -a $D/_final.txt; cd $D; python comprueba_render.py $n
