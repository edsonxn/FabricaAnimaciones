#!/bin/bash
# lugares ENTEROS del juego → modelos_tes/<n>_ciudad.glb (Blender; SIEMPRE dentro de turno.py)
cd /c/FabricaAnimaciones; C="python -I -X utf8 nucleo/atlas3d/bethesda/ciudad.py tes"; R=videos/_kit_atlas3d/bethesda_crudo/tes/seg_
Q=marker,/fx,effects,ivy,interior,/int,door,leaves,plants
$C ${R}riverwood.json riverwood_seg_ciudad --centro 21900 -45400 -131 --incluye farmhouse/,stonewall,fence,walkway,mill,inn01,clutter/barrel,clutter/wood,clutter/hay,dock,bridge,sawmill,wheel --quita $Q --caja 17300 -50000 26500 -40800
$C ${R}darkwater.json darkwater_seg_ciudad --centro 121300 -33900 -9831 --incluye farmhouse/,fence,walkway,nordictent,tents,mineentrance,clutter/barrel,clutter/wood,campfire,minecart,rocks/rockcliff --quita $Q --caja 117000 -38200 125600 -29600
$C ${R}luz_oscura.json luzoscura_seg_ciudad --centro 147600 -116300 0 --incluye imperial/,impext --quita $Q --caja 143400 -120500 151800 -112100
$C ${R}hillgrund.json hillgrund_seg_ciudad --centro 82900 -16700 -7131 --incluye nordic/,norext,nordwelling,norrubble,nortmp,stonewall,ruins --quita marker,/fx,effects,ivy,interior,leaves,plants,norrms --caja 79600 -19900 86000 -13500
echo fin
