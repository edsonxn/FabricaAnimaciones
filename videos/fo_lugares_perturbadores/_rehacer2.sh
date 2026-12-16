cd /c/FabricaAnimaciones
while IFS='|' read n v d; do
  python fab.py fo_lugares_perturbadores bajar $n --rehacer --url "https://www.youtube.com/watch?v=$v" --desde $d -j 1 2>&1 | grep -E "scene-0*$n |fallaron|FALL" | tail -1 | cut -c1-160
done < videos/fo_lugares_perturbadores/_rehacer2.txt
python fab.py fo_lugares_perturbadores bajar 132 --rehacer --q "Croup Manor Fallout 4 feral ghouls walkthrough" -j 1 2>&1 | grep -E "scene-132|fallaron" | tail -1
python fab.py fo_lugares_perturbadores bajar 178 --rehacer --q "HalluciGen Inc Fallout 4 walkthrough no commentary" -j 1 2>&1 | grep -E "scene-178|fallaron" | tail -1
