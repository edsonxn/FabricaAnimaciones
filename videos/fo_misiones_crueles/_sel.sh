cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf8 PYTHONUTF8=1
V=fo_misiones_crueles; T="python nucleo/atlas3d/turno.py --yo $V"
$T "python fab.py $V seleccionar" && $T "python fab.py $V tiempo" && $T "python fab.py $V beats" && $T "python nucleo/idioma_voz.py $V"
echo "FIN rc=$?"
