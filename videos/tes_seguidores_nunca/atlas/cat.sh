#!/bin/bash
# tú + la torre + la hoja del catálogo de modelos nuevos (SIEMPRE dentro de turno.py)
cd /c/FabricaAnimaciones
python -I -X utf8 videos/tes_seguidores_nunca/atlas/sacar_modelos.py heroe
python -I -X utf8 nucleo/atlas3d/bethesda/ciudad.py tes videos/_kit_atlas3d/bethesda_crudo/tes/seg_luz_oscura.json luzoscura_seg_ciudad --centro 147120 -116430 12900 --incluye imperial/,impext --quita marker,/fx,effects,ivy,interior,/int,door,leaves,plants --caja 145900 -117500 148500 -115300
python nucleo/atlas3d/render.py videos/tes_seguidores_nunca/atlas/pruebas/catalogo.json videos/tes_seguidores_nunca/atlas/rev/catalogo --cuadros 1
