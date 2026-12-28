# arreglo de tramos (franjas negras y empalme T13/T14) + final + doblaje + sonidos + verificar, esperando memoria libre
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
cd /c/FabricaAnimaciones || exit 1
V=mc_mobs_secretos
libre(){ powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" | tr -d '\r'; }
espera(){ while [ "$(libre)" -lt 13 ]; do sleep 20; done; echo "$(date +%T) libre $(libre) GB"; }
paso(){ # reintenta si el guardia de memoria lo mata
  for i in 1 2 3 4 5; do espera; python nucleo/atlas3d/turno.py --yo $V "$@"; r=$?; [ $r -eq 0 ] && return 0; [ $r -eq 137 ] || exit $r; done; exit 137; }
paso "python -X utf8 nucleo/rehacer_tramos.py $V 128-138.5 178.8-181.5 441.8-443.4 564.4-570.4 596-598 633.8-640.6 --n 2" "python -X utf8 fab.py $V final"
paso "python -X utf8 videos/$V/doblaje_es/mezclar.py" "python -X utf8 videos/$V/_citas.py"
paso "python -X utf8 fab.py $V verificar"
echo LISTO_FIN
