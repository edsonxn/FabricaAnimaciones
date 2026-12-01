cd /c/FabricaAnimaciones
V=tes_ia_tiempo_real
for T in 0-375 375-750 750-1120; do
  a=${T%-*}; b=${T#*-}
  f=videos/$V/salida/tramo_${a}_${b}.mp4
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f 2>/dev/null)
  if [ -n "$d" ] && python -c "import sys; sys.exit(0 if float('$d')>=min($b,1118.75)-$a-1.5 else 1)" 2>/dev/null; then echo "ya $T ($d s)"; continue; fi
  rm -f $f
  python fab.py $V video --tramo $T 2>&1 | grep -v "^ *[0-9.]*s /" | tail -3
  echo "tramo $T fin"
done
echo FIN
