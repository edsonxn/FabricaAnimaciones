# 28-dic: mechas y creaking más fuertes + sonidos «demo» en la pista ES. fx → mezcla → (final ∥ mezcla ES) → sonidos EN ∥ ES
# (correr DENTRO de turno.py)
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1; unset FAB_SIN_ATLAS FAB_FX_FINAL
cd /c/FabricaAnimaciones || exit 1
V=mc_mobs_secretos
set -e
python fab.py $V fx --sin-montaje
python fab.py $V mezcla
python videos/$V/doblaje_es/mezclar.py --sin-idioma > videos/$V/_mezcla_es.log 2>&1 & ES=$!
python fab.py $V final
wait $ES || { cat videos/$V/_mezcla_es.log; exit 3; }
tail -4 videos/$V/_mezcla_es.log
python videos/$V/_citas.py es > videos/$V/_citas_es.log 2>&1 & ES=$!
python videos/$V/_citas.py
wait $ES || true
cat videos/$V/_citas_es.log
echo LISTO_FIN3
