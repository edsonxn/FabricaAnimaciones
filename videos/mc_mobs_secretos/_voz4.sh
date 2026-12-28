# espera memoria libre (≥ 13 GB comprometidos) y corre la selección por turno; reintenta si el guardia de memoria la mata (eval.json conserva lo hecho)
export PYTHONUTF8=1
V=mc_mobs_secretos
libre(){ powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" | tr -d '\r'; }
for i in 1 2 3 4 5 6; do
  while [ "$(libre)" -lt 13 ]; do sleep 20; done
  echo "intento $i $(date +%T) libre $(libre) GB"
  python nucleo/atlas3d/turno.py --yo $V "python -X utf8 fab.py $V voz --seeds 2 --solo p12_6" "python -X utf8 fab.py $V seleccionar" "python -X utf8 nucleo/idioma_voz.py $V" "python -X utf8 fab.py $V tiempo" "python -X utf8 fab.py $V beats" && exit 0
  r=$?; [ $r -eq 137 ] || exit $r
done
exit 137
