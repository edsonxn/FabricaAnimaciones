#!/bin/bash
# mismos 6 cuadros CON y SIN las mejoras del Ajolote + tiempo de cada tanda (SIEMPRE dentro de turno.py)
#   bash atlas/compara.sh at_p11 1.5 3.6 6 9.5 12 14.5
cd /c/FabricaAnimaciones; export PYTHONUTF8=1; A=videos/tes_nivel_mal/atlas; n=$1; shift
SIN_MEJORAS=1 python $A/tomas.py $n >/dev/null
for q in con sin; do
  f=$A/tomas/$n.json; [ $q = sin ] && f=$A/pruebas/${n}_sin.json
  rm -rf $A/rev/${n}_$q; a=$SECONDS
  python nucleo/atlas3d/render.py $f $A/rev/${n}_$q --cuadros "$@"
  echo "== $q: $((SECONDS-a)) s con carga, $# cuadros"
done
python $A/hoja_compara.py $A/rev/${n}_con $A/rev/${n}_sin $A/rev/hoja_${n}_con_sin.jpg
