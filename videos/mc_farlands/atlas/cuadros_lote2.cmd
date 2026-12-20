@echo off
rem mc_farlands · lote 2: T2 y T6 tras el arreglo del shader (piezas «pop» que se hunden), T9b corregida, T10 nueva, T8a tramo final
cd /d C:\FabricaAnimaciones
call videos\mc_farlands\atlas\cuadros_T2.cmd
call videos\mc_farlands\atlas\cuadros_T6.cmd
call videos\mc_farlands\atlas\cuadros_T9b.cmd
cd /d C:\FabricaAnimaciones
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T10.json videos/mc_farlands/previews/_camara/T10 --cuadros 0 .8 1.6 2.4 3.4 4.4 5.4 6.4 7.4 8.4 9.4 10.2 11.0 11.8 12.8 13.6 14.4 15.4 16.4 17.6 18.8 20.0 21.0 21.8 22.6
python nucleo/atlas3d/render.py videos/mc_farlands/atlas/tomas/T8a.json videos/mc_farlands/previews/_camara/T8a_b --cuadros 12.0 13.0 14.2 15.4
