cd /c/FabricaAnimaciones; export PYTHONIOENCODING=utf8 PYTHONUTF8=1
V=fo_misiones_crueles; T="python nucleo/atlas3d/turno.py --yo $V"; R="python videos/$V/_espera_ram.py 10.5"
paso(){ for i in 1 2 3; do $R && $T "$1" && return 0; echo "REINTENTO $i: $1"; done; return 1; }
paso "python fab.py $V seleccionar" && paso "python fab.py $V tiempo" && paso "python fab.py $V beats" && paso "python nucleo/idioma_voz.py $V"
echo "FIN rc=$?"
