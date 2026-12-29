# baja los clips escogidos a mano: beat video segundo
cd /c/FabricaAnimaciones; export FAB_MIN_ALTO=480
xargs -P 1 -L 1 bash -c 'python fab.py tes_enemigos_mal bajar $0 --url https://youtu.be/$1 --desde $2 2>&1 | grep -E "scene-[0-9]+ " | head -2' < "$1"
