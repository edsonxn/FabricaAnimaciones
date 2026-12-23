# Render por tramos cortos: cada tramo es un turno propio, para ceder la máquina entre uno y otro (los segmentos hechos se reutilizan).
export FAB_ATASCO_S=2400
for h in 247 completo; do
  if [ $h = completo ]; then x="python -X utf8 fab.py corcho_botella video"; else x="python -X utf8 fab.py corcho_botella video --hasta $h"; fi
  python nucleo/atlas3d/turno.py --yo corcho_botella "python -X utf8 videos/corcho_botella/_listo.py" "$x" || exit 1
done
python nucleo/atlas3d/turno.py --yo corcho_botella "python -X utf8 fab.py corcho_botella final" "python -X utf8 fab.py corcho_botella verificar"
