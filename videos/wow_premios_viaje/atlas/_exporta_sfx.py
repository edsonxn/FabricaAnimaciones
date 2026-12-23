# -*- coding: utf-8 -*-
"""Saca de wow.export (puente.py abierto) los sonidos ORIGINALES de WoW que usa _sfx_tomas.py (§R16) y anota su FileDataID."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "nucleo", "atlas3d", "wowexport"))
from puente import js
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sfx")
L = dict(papel_a=567562, papel_b=567556, mapa=567416, bolsa_a=567543, bolsa_b=567559, cuero_a=567565, cuero_b=567571, metal_a=567560, metal_b=567563, anillo=567551,
         piedra_ch=565735, piedra_m=565568, piedra_g=565587, temblor=568874, agua_a=567555, agua_b=567557, zambullida=540232, chapuzon=540233, elem_aggro=564072, elem_at=564069,
         burbuja_a=556803, burbuja_b=566770, nieve_a=540216, nieve_b=540194, nieve_c=540177, nieve_d=540142, desvanece=568798, quimera=943761, sucubo=561144, gigante_mar=559715,
         gigante_paso=540129, gigante_piedra=555860, fuego=568585, fogata=565519, velas=567191, oleaje=538977, cascada=566653, zepelin=567190, bocina=566719, explosion=565703, risa=540739,
         botella=565715, botella_b=566079, reloj=546266, icono=567524, botin_toma=567517, botin_abre=567435, mision=567400, mision_ok=567439, arana=549870, trol=543330, barril=565499,
         pluma_a=567396, pluma_b=567445, truco=568034, drake=547694, furbolg=549402, gema=567574, tambor=567027, boton=567407, pagina=567472)
names = {}
for l in open(sys.argv[1], encoding="utf-8", errors="ignore"):
    i, n = l.rstrip().split(";", 1); names[int(i)] = n
out = D.replace("\\", "/") + "/"
mal = js("const c=require_core(),L=%s,r=[]; for(const [n,id] of Object.entries(L)){try{const d=await c.view.casc.getFile(id); await d.writeToFile(%s+n+'.ogg');}catch(e){r.push(n+': '+String(e.message).slice(0,80));}} return r;" % (json.dumps(L), json.dumps(out)))
open(os.path.join(D, "_fuente.txt"), "w", encoding="utf-8").write("# sonidos ORIGINALES de WoW (CASC 12.1.7, wow.export), §R16 — nombre;FileDataID;ruta\n" + "".join(f"{n};{i};{names.get(i, '?')}\n" for n, i in L.items()))
print(len(L), "pedidos · fallos:", mal)
