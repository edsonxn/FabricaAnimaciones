cd /c/FabricaAnimaciones
export FAB_WHISPER_INT8=1
FAB_WHISPER_INT8=1 python fab.py tes_enemigos_mal seleccionar | tail -6
python nucleo/idioma_voz.py tes_enemigos_mal
python fab.py tes_enemigos_mal tiempo | tail -5
python fab.py tes_enemigos_mal beats | tail -5
echo FIN
