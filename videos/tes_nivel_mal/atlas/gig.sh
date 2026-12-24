#!/bin/bash
# rehace gigante.glb (mazo_gigante.py + gig_pose.py) y saca los cuadros de prueba de at_p11 (dentro de turno.py)
cd /c/FabricaAnimaciones; export PYTHONUTF8=1
python -I -X utf8 videos/tes_nivel_mal/atlas/sacar_modelos.py gigante > videos/tes_nivel_mal/atlas/rev/gig.log 2>&1
bash videos/tes_nivel_mal/atlas/rev_puntos.sh at_p11 "$@"
