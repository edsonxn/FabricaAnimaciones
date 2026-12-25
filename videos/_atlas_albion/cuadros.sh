cd /c/FabricaAnimaciones
[ -f /c/FabricaPesados/albion/mapa_4k.png ] || python nucleo/atlas3d/reescalar.py C:/FabricaPesados/albion/mapa_recorte.png C:/FabricaPesados/albion/mapa_4k.png --lado 4096
python -X utf8 videos/_atlas_albion/mapa_real.py rotula .32 .385
rm -rf videos/_atlas_albion/previews/_c; python nucleo/atlas3d/render.py videos/_atlas_albion/atlas/tomas/albion_robo.json videos/_atlas_albion/previews/_c --cuadros "$@"
