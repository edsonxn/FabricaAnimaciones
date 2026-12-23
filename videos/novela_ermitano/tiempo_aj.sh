cd /c/FabricaAnimaciones; D=videos/novela_ermitano; C=(); for n in choza1 puesto plaza; do for v in viejo_ ""; do C+=("python nucleo/atlas3d/render.py $D/toma_aj/${v}t_$n.json $D/previews/_t_$v$n.mp4"); done; done
PYTHONIOENCODING=utf-8 python nucleo/atlas3d/turno.py --yo ajolote_novela "${C[@]}" 2>&1 | grep -vE "WebGL|navegador|espero" | cut -c1-220
