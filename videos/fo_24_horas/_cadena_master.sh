cd /c/FabricaAnimaciones
V=fo_24_horas
L=videos/$V/_render_master.log
for C in "python -X utf8 videos/$V/_promesas.py" "python -X utf8 fab.py $V fx --sin-montaje" "python -X utf8 fab.py $V mezcla" "python -X utf8 fab.py $V video" "python -X utf8 fab.py $V final" "python -X utf8 fab.py $V verificar"; do
  echo ">> $C $(date +%H:%M)" >> $L
  python nucleo/atlas3d/turno.py --yo $V "$C" >> $L 2>&1 || { echo "FALLO en: $C" >> $L; break; }
done
echo "CADENA_FIN $(date +%H:%M)" >> $L
