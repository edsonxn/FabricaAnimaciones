#!/bin/bash
# Espera a que no haya renders de otras sesiones y haya MEMORIA COMPROMETIBLE libre, rehace ambiente+mezcla y renderiza por tramos
# con reintento. 30-nov-2026. Historia: 14:05 chocó con un `-m secuencia video` ajeno (no se detectaba); 14:24 sin memoria virtual
# (otras sesiones: verificar 7 GB + idioma_voz 6,6 GB → 1 GB libre de 57). La RAM física libre NO basta: mirar FreeVirtualMemory.
cd /c/FabricaAnimaciones/videos/tes_haces_mal
ocupado() { powershell -NoProfile -c "(Get-CimInstance Win32_Process | Where-Object { (\$_.Name -eq 'ffmpeg.exe' -and \$_.CommandLine -match 'rawvideo') -or (\$_.Name -eq 'python.exe' -and \$_.CommandLine -match 'fab.py \S+ video|secuencia video|render3d|render_par|mg_chovy|m5_vitral') }).Count" | tr -d '\r'; }
virt() { powershell -NoProfile -c "[int]((Get-CimInstance Win32_OperatingSystem).FreeVirtualMemory/1024)" | tr -d '\r'; }
esperar() {  # $1 = MB de memoria virtual libre exigidos
  local libres=0
  while [ $libres -lt 2 ]; do
    n=$(ocupado); v=$(virt)
    if [ "$n" = "0" ] && [ "${v:-0}" -ge "$1" ]; then libres=$((libres+1)); else libres=0; fi
    [ $libres -lt 2 ] && sleep 60
  done
}
esperar 6000
echo "AUDIO_INICIO $(date +%H:%M) virt=$(virt)"
cd /c/FabricaAnimaciones
python fab.py tes_haces_mal ambiente > videos/tes_haces_mal/_amb_mezcla.log 2>&1 && python fab.py tes_haces_mal mezcla >> videos/tes_haces_mal/_amb_mezcla.log 2>&1
r=$?; cd videos/tes_haces_mal
if [ $r -ne 0 ]; then echo "AUDIO_FALLO"; tail -5 _amb_mezcla.log; exit 1; fi
grep -a "LUFS\|relación" _amb_mezcla.log
: > _render.log
for intento in 1 2 3; do
  esperar 10000
  echo "RENDER_INICIO intento $intento $(date +%H:%M) virt=$(virt)"
  bash _render_tramos.sh >> _render.log 2>&1
  ok=1
  for T in 0_415 415_830 830_1240; do
    a=${T%_*}; b=${T#*_}
    d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 salida/tramo_$T.mp4 2>/dev/null)
    python -c "import sys; sys.exit(0 if '$d' not in ('','N/A') and float('$d')>=min($b,1228)-$a-1.5 else 1)" || { ok=0; echo "  tramo $T corto ($d)"; rm -f salida/tramo_$T.mp4; }
  done
  [ $ok = 1 ] && break
done
if [ $ok != 1 ]; then echo "RENDER_FALLO $(date +%H:%M)"; tail -8 _render.log; exit 1; fi
bash _tras_render.sh > _tras_render.log 2>&1
echo "TODO_FIN $(date +%H:%M)"; tail -12 _tras_render.log
