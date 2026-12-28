# espera memoria libre (≥ 13 GB comprometidos) y corre la selección por turno; reintenta si el guardia de memoria la mata (la caché de eval.json conserva lo hecho)
libre(){ powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1MB)" | tr -d '\r'; }
for i in 1 2 3 4 5 6; do
  while [ "$(libre)" -lt 13 ]; do sleep 20; done
  echo "intento $i $(date +%T) libre $(libre) GB"
  python nucleo/atlas3d/turno.py --yo mc_mobs_secretos "python -X utf8 fab.py mc_mobs_secretos seleccionar" "python -X utf8 nucleo/idioma_voz.py mc_mobs_secretos" "python -X utf8 fab.py mc_mobs_secretos tiempo" && exit 0
  r=$?; [ $r -eq 137 ] || exit $r
done
exit 137
