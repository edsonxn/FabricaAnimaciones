# Baja lo de Tamriel cuando acabe el descargador de Runa (un solo descargador a la vez)
cd /c/FabricaAnimaciones/videos
export PYTHONIOENCODING=utf8 PYTHONUTF8=1
until tail -1 er_gideon_atrocidades/_bodega.log | grep -q "fin$"; do sleep 60; done
sleep 120
cd tes_nunca_vender && python _bodega.py > _bodega.log 2>&1
tail -35 _bodega.log | cut -c1-160
