#!/bin/bash
# cuadros sueltos (dentro de turno.py): bash lote_n.sh [T1 T4a mini …]  (sin nombres = todo)
cd C:/FabricaAnimaciones; A=videos/fls_fricks/atlas; L="$*"; [ -z "$L" ] && L="T1 mini T4a T2a T4b T2b T3a T3b T5a T5b T6 R"
for t in $L; do
  if [ $t = mini ]; then python $A/miniatura.py; python $A/cuadros.py _mini_salon 0 .06 -- _mini_ladron 0 1.5 -- _mini_ladron_cara 0 1.5 -- _mini_cofre 0 1.5 -- _mini_novato 0 1.5 -- _mini_mapa 0 1.5; python $A/miniatura.py png
  else python $A/cuadros.py $t auto; fi
done
