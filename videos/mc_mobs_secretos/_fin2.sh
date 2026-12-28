# arreglo de tramos (franjas negras y empalme T13/T14) + final + doblaje + sonidos + verificar, esperando memoria libre
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
cd /c/FabricaAnimaciones || exit 1
V=mc_mobs_secretos
libre(){ powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" | tr -d '\r'; }
espera(){ while [ "$(libre)" -lt 13 ]; do sleep 20; done; echo "$(date +%T) libre $(libre) GB"; }
paso(){ # reintenta si el guardia de memoria lo mata
  for i in 1 2 3 4 5; do espera; python nucleo/atlas3d/turno.py --yo $V "$@"; r=$?; [ $r -eq 0 ] && return 0; [ $r -eq 137 ] || exit $r; done; exit 137; }
paso "python -X utf8 videos/$V/doblaje_es/mezclar.py" "python -X utf8 videos/$V/_citas.py"
paso "python -X utf8 fab.py $V verificar"
echo LISTO_FIN
