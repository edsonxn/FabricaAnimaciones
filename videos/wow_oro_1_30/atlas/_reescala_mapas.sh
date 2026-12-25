# Mapas M 1-30 que faltaban en zonas4k: Real-ESRGAN x4 y luego letras nítidas (§R82). Correr dentro de turno.py
cd /c/FabricaAnimaciones/videos/_kit_atlas3d/mapas
for z in 14:durotar 85:tirisfal 141:teldrassil 148:costa_oscura 130:argenteos 406:espolon 267:trabalomas 11:humedales 16593:zephras 400:mil_agujas 36:alterac; do
  id=${z%%:*}; n=${z##*:}; o=_idiomas/$id/eses.jpg; [ -f $o ] || o=_idiomas/$id/enus.jpg
  [ -f zonas4k/_antes_letras/$n.jpg ] || python -X utf8 ../../../nucleo/atlas3d/reescalar.py $o zonas4k/_antes_letras/$n.jpg
done
for z in 14:durotar 85:tirisfal 141:teldrassil 148:costa_oscura 130:argenteos 406:espolon 267:trabalomas 11:humedales 400:mil_agujas 36:alterac; do
  id=${z%%:*}; n=${z##*:}; echo "== $n"; [ -f zonas4k/$n.jpg ] || python -X utf8 ../../../nucleo/atlas3d/rotulos_mapa.py pintar $id rotulos/$n.json zonas4k/_antes_letras/$n.jpg zonas4k/$n.jpg
done
