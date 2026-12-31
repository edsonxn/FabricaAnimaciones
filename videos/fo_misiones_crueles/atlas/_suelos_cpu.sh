cd /c/FabricaAnimaciones; A=videos/fo_misiones_crueles/atlas
for n in "$@"; do python -X utf8 $A/_suelo_real.py $n 4096 2>&1 | tail -4 | cut -c1-200; done
