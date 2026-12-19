cd /c/FabricaAnimaciones
python videos/tes_builds_trampa/atlas/sacar_modelos.py objetos libro_negro2 diana_disco
python videos/tes_builds_trampa/atlas/_prueba/prueba_objetos4.py
python nucleo/atlas3d/render.py videos/tes_builds_trampa/atlas/tomas/prueba_objetos4.json videos/tes_builds_trampa/atlas/rev/prueba_objetos4 --cuadros 0.5 1.5 2.5 3.5 4.5 5.5 6.5 7.5 8.5 9.5 10.5 11.5 12.5 13.5
python videos/tes_builds_trampa/atlas/hoja.py videos/tes_builds_trampa/atlas/rev/prueba_objetos4 videos/tes_builds_trampa/atlas/rev/hoja_prueba_objetos4.jpg --g0 0
bash videos/tes_builds_trampa/atlas/rev_lote.sh at_p6 at_p5a
