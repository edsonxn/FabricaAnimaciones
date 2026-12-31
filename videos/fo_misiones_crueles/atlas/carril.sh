# carril.sh <guion.sh>: lo corre dentro del carril de procesador, parado en atlas/
cd /c/FabricaAnimaciones; python nucleo/atlas3d/carril_cpu.py --yo fo_misiones_crueles "\"C:/Program Files/Git/bin/bash.exe\" videos/fo_misiones_crueles/atlas/_en.sh $1" 2>&1 | cut -c1-240
