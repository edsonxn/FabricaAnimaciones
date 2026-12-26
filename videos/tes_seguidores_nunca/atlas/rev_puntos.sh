#!/bin/bash
# cuadros sueltos en segundos LOCALES (se suman a los de rev/<toma>). SIEMPRE dentro de turno.py:
#   bash atlas/rev_puntos.sh toma s1 s2 … [-- toma s1 …]
cd /c/FabricaAnimaciones; A=videos/tes_seguidores_nunca/atlas
una(){
  n=$1; shift
  python $A/muestras16.py $A/tomas/$n.json $A/pruebas/${n}_rev.json
  python nucleo/atlas3d/render.py $A/pruebas/${n}_rev.json $A/rev/$n --cuadros "$@" || echo "FALLO $n"
}
q=()
for x in "$@"; do if [ "$x" = "--" ]; then una "${q[@]}"; q=(); else q+=("$x"); fi; done
una "${q[@]}"
echo "== fin $(date +%H:%M:%S)"
