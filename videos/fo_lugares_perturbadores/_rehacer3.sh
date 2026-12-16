cd /c/FabricaAnimaciones
while IFS='|' read n q; do
  python fab.py fo_lugares_perturbadores bajar $n --rehacer --q "$q" -j 1 2>&1 | grep -E "scene-0*$n |fallaron" | tail -1
done < videos/fo_lugares_perturbadores/_rehacer3.txt > videos/fo_lugares_perturbadores/_rehacer3.log
python fab.py fo_lugares_perturbadores medios 2>&1 | tail -1 >> videos/fo_lugares_perturbadores/_rehacer3.log
