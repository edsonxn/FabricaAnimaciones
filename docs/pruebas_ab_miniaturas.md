# Pruebas A/B de miniaturas con el Atlas 3D a la vista (RGC §R86)

**Edson, 26-dic-2026:** «para los videos que se publiquen hagamos prueba ab donde incluyamos al menos en 1 un miniatura de esas nuevas
que hemos hecho donde sale el atlas 3d» · «aplica para todos los canales esa prueba o sea canals que usen atlas 3d» · «despues de 1 semana
vemos que miniaturas que tipo funcionan mas».

**PRIMERA LECTURA: sáb 2-ene-2027**, en «buenos días». Después, una por semana mientras haya pruebas abiertas.

## Cómo se arma
1. **Compiten 2 o 3 (el tope de Studio):** la NORMAL del canal (`salida/miniatura.jpg`) + 1 o 2 ATLAS. La normal entra siempre: si todas son
   Atlas, no se puede saber qué TIPO funciona más.
2. **ATLAS = se ve el mapa del juego acostado como tablero**, una losa de terreno que se levanta de él con acantilado y brillo, y UN personaje u
   objeto enorme encima; 2-4 palabras. No cuenta un cuadro 3D sin mapa. Receta y prompt: `videos/wow_oro_1_30/prompt_miniatura.md`
   § «Pruebas Atlas 3D a la vista»; ingredientes reales y sueltos (§R85). Archivos en `videos/<v>/miniatura_ing/atlas5/`.
3. **Con el video ya subido en privado y ANTES de que salga:** Studio → Experimentos → Prueba A/B → Solo miniatura. «El contenido no es público» es
   normal: arranca al publicarse. Recargar y comprobar que quedó guardada; el día de salida, que diga «En curso…».
4. **Mientras corre:** no cambiar la miniatura principal ni correr `yt aplicar`. Si el video se vuelve a subir, la prueba se rearma en el ID nuevo.
5. Fila nueva en la tabla de abajo, en la misma sesión que arma la prueba.

## Cómo se lee
- Studio elige por **reparto del tiempo de visualización**, no por CTR. Se anota el % de cada miniatura y lo que dice Studio (ganadora / sin
  diferencia clara / en curso). Una prueba puede tardar hasta dos semanas: si sigue «en curso», su % es provisional y no declara ganadora.
- Se compara por TIPO (normal, Atlas con personaje, Atlas con ruta u objeto) y por canal, solo con pruebas donde compitió la normal. Un solo video
  no hace regla: hacen falta ≥ 3 pruebas cerradas en la misma dirección para cambiar la miniatura principal de un canal.
- Lo aprendido va a `canales/formula/<alias>.md` y a este archivo.

## Pruebas
| Canal | Video | ID | Compiten (N = normal, A = Atlas) | Desde | Resultado |
|---|---|---|---|---|---|
| Warcraft | wow_hardcore_reglas | 84cjibR6U-w | N «1 VIDA» · A kóbold «MATÓ A 68 MIL» · A caída «EL SUELO MATÓ A 74 MIL» | 24-dic | |
| Warcraft | wow_premios_viaje | Hdn0w6qBLNo | A mapa «¿DÓNDE ESTÁN?» · A bahía «¡TIENE HAMBRE!» · A zepelín «¿DÓNDE CAYÓ?» (sin normal) | 26-dic | **GANÓ A mapa «¿DÓNDE ESTÁN?» (gigante + bolsa roja) 37,3 %** · bahía 32,8 % · zepelín 29,9 % (tiempo de visualización; corrió del 25-dic 12:48 al 27-dic 06:42; leído 29-dic) |
| Warcraft | wow_oro_1_30 | LI6kwQJiw-I | N «10 DE ORO EN NIVEL 1» · A ruta y cofre «15 FARMEOS» · A tauren «¡NIVEL 1!» | 29-dic 09:00, rearmada el 28 | |
| Tamriel | tes_nivel_mal | lTF6lE1sUmU | A dragón «NIVEL 100» · A «100 HORAS PARA NADA» · A gigante «¿TE DEJAS PEGAR?» (sin normal) | 25-dic | |
| Tamriel | tes_seguidores_nunca | 7gXW8RomKhc | N «NO LOS LLEVES» · A Serana «¿TU FAVORITA?» · A perro «500 MONEDAS» | 28-dic 12:05, armada el 26 | |
| Tamriel | tes_enemigos_mal | QHBtibHHAWU | N dragón «ASÍ NO» · A falmer en losa sobre el mapa «ES CIEGO, PRENDE LA LUZ» · A centurión en losa sobre el mapa «PÉGATE, NO CORRAS» | 31-dic 12:06, armada el 29 | |
| Radio Yermo | fo_armas_nunca | RCooHwuxccc | N «15 ARMAS» · A Liberty Prime «VALE 9 MILLONES» · A granada «GRANADA BENDITA» | 24-dic | |
| Radio Yermo | fo_secretos_15 | 40kHGUEowg0 | N «ERES EL TREN» · A Forastero Misterioso «TIENE UN HIJO» · A cohete, presa Hoover y Elijah «ESTE FINAL EXISTE» | 26-dic 15:40, 3 h 30 después de salir (en curso) | |
| Expediente 141 | cod_easter_eggs | jsT6GQMPlB0 | N «24 DÍAS» · A mono «NADIE TE LO DIJO» · A Panzer «NI LO INTENTES» | 24-dic | **GANÓ A Panzer «NI LO INTENTES» 38,1 %** · A mono 32,9 % · N «24 DÍAS» 29 % (tiempo de visualización; corrió del 24-dic 13:02 al 29-dic 05:13; leído 29-dic) |
| Expediente 141 | cod_perturbadores | rx8hj-RmKG8 | N «ERA HUMANA» · A Brutus y Alcatraz «TE ESTÁ VIENDO» · A perro infernal «ERAN CACHORROS» | 27-dic, «En curso…» ✔ 13:09 | |
| Expediente 141 | cod_prohibidos | Vt3DPRDCxMg | N «NUNCA ENTRASTE» (cabeza en la celda) · A base lunar en losa y Tierra de cartón «LA TIERRA ES PLANA» · A Kino en losa y zombi sin cabeza «¿QUIÉN ES?» | 31-dic 13:04, armada el 29 | |
| Nadie Lee la Misión | novela_ermitano | qV8GXUm60ac | N personaje «TE LO ESCRIBÍ» · N ventana de misión · A mapa, cabaña y ermitaño «ACEPTASTE SIN LEER» | 27-dic 12:00, guardada en Studio | |
| Full Loot Stories | fls_fricks | 6VpzjE974oc | N ladrón y cofre vacío «1 BILLION GONE» · A mapa acostado y ladrón gigante «THE SPY TOOK IT ALL» | 29-dic 12:00, rearmada en el ID nuevo el 26 (la v1 D0W9LJIf3PI se anuló) | |
| Mapped in Blocks | mc_herobrine | ver canales/mapped_in_blocks.json | N · A «STILL HERE?» · A «DON'T LIGHT IT» | 24-dic | |
| Mapped in Blocks | mc_farlands | v6Upu2sHauc | N · A «14 YEARS WALKING» · A «THE MAP ENDS HERE» | 24-dic | |
| Mapped in Blocks | mc_pack_seed | iIP1NYv44HU | N · A «EXCEPT THE PIG» · A «WHICH ONE?» | 25-dic | |
| Mapped in Blocks | mc_mobs_secretos | WQ96I1L6Hck | N «THAT SCREAM IS A BABY» · A Enderman y aldea en losa «IT'S NOT RANDOM» · A Warden y ciudad antigua «WHOSE SOULS?» | 29-dic 08:00, armada el 28 | |
| Radio Yermo | fo_malvados_15 | gQnszQKHI5s | N «LA VENDIÓ» (Jeannie May) · A Lanius y campamento de la Legión en losa «MATÓ A SU TRIBU» · A Boone y dinosaurio de Novac en losa «¿QUIÉN LA VENDIÓ?» | 29-dic 15:45 (adelantado por Edson; era 30-dic 12:07), armada el 28 | |
| Runa Caída | er_sellen_atrocidades | ZtX5EJP8Ezw | N «LA LLEVAS PUESTA» · N «FALTAS TÚ» (ya corría; no se toca) | 26-dic | |
| Runa Caída | er_fia_atrocidades | YRYQbAdgvUU | N Fia abraza al Sinluz junto a la chimenea · A Fia sobre el castillo en losa · A Fia con la brasa sobre el mapa (las tres «NO ERA CARIÑO») | 30-dic 12:01 (adelantado por Edson; era 31-dic), armada el 30 (resubido) | |
| Nadie Lee la Misión | novela_vancleef | uDC679Exohc | N Vanessa y VanCleef «NADIE TE AVISÓ» · N ventana de misión «NO DECÍA» · A mapa y barco en losa «HABÍA UNA NIÑA» | 1-ene 12:00 (adelantado por Edson; era 4-ene), armada el 31-dic | |
| Crónicas de Warcraft | wow_premios_ocultos | MNY1NqLXvKs | N (principal) · A1 · A2 (salida/miniatura.jpg, _A1, _A2) | armada el 31-dic; «En curso…» comprobado el 1-ene 09:15 | |
| Radio Yermo | fo_misiones_crueles | STUHvaBO0As | N la anciana y Rex «CONFÍA EN TI» · A Harold sobre el mapa «SIGUE VIVO» · A cohete en losa «SE VAN SIN ÉL» | 2-ene 12:05, armada y comprobada el 31-dic («aún no ha empezado») | |
| Mapped in Blocks | mc_ancient_city | Dcy4LaQz3fY | N Steve come frente a la puerta «EAT TO OPEN» · A ciudad en losa y Warden «LOOK BELOW» · N Warden sano «IT WAS SICK?» | 2-ene 08:00, armada y guardada el 31-dic | |
| Crónicas de Tamriel | tes_desaparecidos | PqQ0CGxezRY | N niño de Helgen «NADIE LO BUSCÓ» · A mapa «15 DESAPARECIDOS» (miniatura_ing/atlas_a) · A «NO ES UN OSO» (atlas_b) | 3-ene 12:07, armada en la versión reparada el 1-ene | |
| Nadie Lee la Misión | novela_orcos | 0GWlRxlRt1w | N jabalí y fila «¡SIGUIENTE!» · N orco desvelado «UNA MÁS» · A fila sobre el mapa «LA FILA» | 6-ene 12:00, armada y guardada el 1-ene | |
| Expediente 141 | cod_armas_secretas | M_fFx9_WRik | N pistola de rayos «20 SECRETOS» · A «FIRMA OCULTA» (miniatura_ing/atlas_a) · A «¿QUÉ SE TRAGÓ?» (atlas_b) | 4-ene 13:00, armada y guardada el 1-ene | |
| Crónicas de Warcraft | wow_atajos | MiFDg2aHIl4 | N goblin y mapa «12 ATAJOS» · A isla en losa «CRUZA CAMINANDO» (miniatura_ing/atlas_a) · A «SOLO SI MUERES» (atlas_b) | 4-ene 09:00, armada y guardada el 1-ene | |
| Runa Caída | er_gideon_atrocidades | 1JQwhqwVeww | N Gideon con la carta «TÚ FUISTE SU ESPÍA» · B en la sala roja · C con el mapa en la mesa | 5-ene 12:00, armada y guardada el 1-ene | |
