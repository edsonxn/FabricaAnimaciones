# _cede.sh a.sh b.sh …: cada pieza pesada espera a Runa y a la novela (y RAM), y entra sola a turno.py (Edson, 29-dic 17:35)
cd /c/FabricaAnimaciones
for s in "$@"; do python -u videos/fo_misiones_crueles/_espera_ram.py 10.5 && python nucleo/atlas3d/turno.py --yo fo_misiones_crueles "\"C:/Program Files/Git/bin/bash.exe\" videos/fo_misiones_crueles/atlas/$s" || exit 1; echo "HECHO $s"; done
