# Tomas Atlas 3D de «Las 15 MISIONES más CRUELES de Fallout» (Gavilán, 29-dic-2026)

## En curso (30-dic)
◐ 31-dic 08:15, Edson: «Termina yermo primero» → con paso en la fila. Corren solos: `_r2`,`_r3`,`_r5` (`_r235.log`), `_r1`+`_q1` (`_cede.log`) y luego `_sigue.sh` = cuadros T2-T6 (`_sigue.log`). NO duplicar.
◐ T1-T6 ESCRITAS sobre `../timeline.json` real (`_tl_prov.py` ya NO se usa) y miradas en el visor CPU. Chequeo: 0 ERROR de dirección; los 52 que salen son «NO EXISTE» de los 14 personajes por fabricar. `repetidos.py`: 0 reciclajes. NADA renderizado en final.
| Toma | Tramo real |
|---|---|
| T1 gancho | 0,00-34,23 |
| T2 p15 | 34,98-83,95 |
| T3 p14 | 105,15-166,86 |
| T4 p13 | 167,65-241,84 |
| T5 p12 | 242,65-306,87 |
| T6 p9 | 445,15-504,39 |
Sonido ✔ T1-T6: `tomas/T*_sfx.json` (368 sonidos del juego, el primero de cada toma en 1/30, agachados contra la voz real). Si cambia una toma: `_arma.py` → `tomas.py` → `bash carril.sh _l8.sh`.
Cuota medida: 343 s de Atlas (30 %), 99 s tapados por clip o por la capa 2D → **≈ 244 s a la vista = 21,5 %**; 3D grande 32,7 s (2,9 %).

### 31-dic 09:10 · T2 ABRE y T1 sin suelo verde (2.º dictamen)
- **GLB roto:** `modelos_fo/sec_v34_reactor_abierto.glb` (solo lo usa T2 de este video): 1 UV con NaN en `vfevchamber_p13` → a 0 y min/max rehechos. Los otros 69 .glb de T1-T6, limpios. `_glb_sano.py [--arregla]`; `tomas.py` ya lo corre y truena (código 1) si hay un .glb roto o que falte.
- **12,00-13,18:** el paso al plato es un CORTE en negro en tC = 12,07 (~0,1 s). Hasta ahí el patio sigue pintado y en pie; desde ahí, su mismo suelo real tendido a cuadro completo. Fuera la mancha de grava del plato.
- **Opcionales:** cámara más abierta en Rex (18,66) · fuera la bola `baseball` · Rey se agacha y arranca recogido (6 cuadros) · cámara más cerca en 9,0-9,4 · mensajero lejos de la llanta · la ficha escribe desde el primer instante · calavera: su sombra caía DEBAJO del cartón; ahora encima.
- Vistas por procesador (`_mq.sh`, y `_prueba_t1.py t…` = plato y regalo con sus capas reales). Faltan cuadros reales.
- **Por formar:** `_todo_q.sh` = `_q1c` (33 cuadros de T1, `_sueltos.json`) + `_q2`…`_q6`, cada uno en su turno. NO va dentro de turno.py: pasa solo por `_cede.sh`.

### 31-dic 08:50 · T1 CORREGIDA tras el revisor (✘ de 13 puntos) — falta verla en cuadros reales: `bash _cede.sh _q1b.sh` (lo forma el coordinador)
**Causa de 2, 3 y 4 (carrocería al lente, auto negro, chatarra a 8,00):** `oculta` NO alcanza a las piezas de VARIOS materiales (three.js las nombra <malla>_1 y pierde el nodo): `carstack04.009` y `car03hulkbodystatic.005` seguían ahí. Vaciadas del .glb con `_quita_nodos.py` (`sec_gibson_patio` y `_llano`; también sirve a T4). El visor CPU sí las ocultaba, por eso no se vio.
1 pasto: textura + normal arriba + escala .5 + nada sobre personajes, su ruta ni la línea de cámara (todas las tomas) · 3 ★ Gibson y Rey caben; sombra nueva (cabeza + brazo en alto); plato entra después del corte; exposición mínima .5 · 5 los dos en cuadro a 10,0 · 6 cambio en seco de Rey · 7 perros siguen la pendiente (`ladera()` → `tumba`) · 8 `_domo.py`: vidrio + cerebro rojo (también T4) · 9 `cabeza_cr`: marcador colgado del hueso de la cabeza (todas) · 10 clip `llama_alto` (`_llama_alto.py`: erguida, brazo en alto; T1 y T4) · 11 `detalle_cr` (grano fino del suelo; T1-T4, T6) + obturador .2 y foco 2 en 16,4-22,5 · 12 `contacto_cr`: sombra de contacto pegada al suelo (todas) · 13 el mensajero entra caminando a 20,3 con la cámara abierta.
Menores: NOVAC a 0,00 · placas oscuras en pestañas, zona y año · sin rótulo de zona en 30-34 · calavera más hundida · hueso «700 CHAPAS» separado del plato. T4: Rex ya no se sale por abajo a 11 s y la receta no le tapa la cabeza.
`_prueba_capas.py` = prueba barata sin GPU de las capas nuevas (`_capas.png`). Si se rehace `vivo_gibson`/`vivo_rex`: repetir `_llama_alto.py` / `_domo.py`. Chequeo oficial: **0 ERROR**, 0 reciclajes, 21,5 % a la vista.

### Cola de GPU, en este orden
1. `bash _cede.sh _r1.sh _q1.sh` YA está esperando (pid 37084, `_cede.log`): perros con ojos y domo en su cabeza + cuadros reales de T1. NO duplicarla. Al salir: `_hojas_hud.py T1` → `../previews/_camara/T1_hud_*.jpg` → revisor aparte.
2. `_r2.sh` Chris, Walter (lentes), Ethel, Heck (barba de candado) · 3. `_r3.sh` Weathers, Frank, Violetta, Lupa · 4. `_r5.sh` brillante, Jason, refugio m/f, Kenny, Sammy.
5. Comparar cada cara con su foto de la wiki; cuadros reales T2-T6 (`_cuadros.py`), `_hojas_hud.py`, revisor aparte. El final lo autoriza Tlacuache.

### Por mirar en cuadros reales (el visor CPU no lo pinta)
Suelos, pasto, cielo, luces, agua, fuego del despegue (T2), luces de los collares (T6), ventanitas del refugio (T3), la orilla del disco de tierra bajo el plato (T4) y el rótulo de Rex (sale alto por el domo flotante; se corrige con `_r1.sh`).

### Decidido el 30-dic
- Cámara mínima 26° fuera del relieve (regla del chequeo); a ras solo en T1 y la jaula de T6.
- T2: los cohetes salen DE PIE (en el juego van en lanzadera).
- T4: los «otros perros» de Gibson usan el modelo de Rey con otra talla y tono; cierre = plato de cerca que se abre hasta Gibson yéndose.
- T5: los viejitos se van a pie, sin monorriel, y la paga cae en la banca vacía; el rancho es granero + molino del juego en miniatura.
- T6: solo la familia en la jaula, luces de collar y nombres raspados; sin edades, daño ni explosión. Los niños `kenny`/`sammy` llevan caminata de adulto (`mtforward.kf`): mirar que les quede.

## Cómo se trabaja aquí
- `_chqs.sh` = chequeo SIMULADO (crea `tomas_sim/` con un maniquí donde falta el personaje; borrarla al acabar) · `_clips.py` = cada animación pedida existe en su personaje · `carril.sh <guion.sh>` = lo corre en el carril de procesador · `nif_cpu.py` = saca modelos sin Blender.
- `_arma.py` va SIEMPRE antes de `tomas.py`: la fuente son los `.txt`.
- `python _arma.py && python -X utf8 tomas.py` = junta `_cab/_base/_ayuda/_t1…_t6/_cola` y escribe `tomas/*.json`.
- `HU=1 bash _mq.sh T1 t…` = visor CPU · `bash _chq.sh` = chequeo + repetidos · en turno: `_cuadros.py T1 --paso 2 --anclas --sinven` → `_hojas_hud.py T1`.
- Capas propias: `capas_m15.js` (heredadas) y `capas_cr.js` (nuevas: `regalo_cr`). `atlas.js` NO se toca.
- Escenario «no básico»: `_suelo_real.py <sitio>` pinta el suelo con las capas LAND reales del juego (8192 px) y siembra el pasto donde el juego lo pone; `PASTO(...)` y `suelo_cr` lo usan. `_alt16.py` → `_aplana.py` → `_vidrio.py` tras cada sitio nuevo.
- Perros: ojos y domo cuelgan de SU cabeza (`persona_blender.py`, regla `/creatures/`). Canas: `_pelo.py <vivo_x> <malla> <ganancia>` tras rehacer a Gibson.
- `oculta=OC` en T1: 5 piezas de chatarra del lado de la cámara apartadas (como en un set); la del fondo, entera.
- Todo Blender/GPU: `python nucleo/atlas3d/turno.py --yo fo_misiones_crueles "…"`, una pieza por turno.

## Cuota del diseño del 29-dic (la medida está arriba)
| Toma | Tramo | Clip real dentro | A la vista |
|---|---|---|---|
| T1 intro | 0.2-33 | 5.9 («Esto es Radio Yermo… Fallout») | 27 |
| T2 p15 | 34-82.6 | 9 (diálogo de Chris; compañero) | 40 |
| T3 p14 | 104.7-165.8 | 22 (necrófagos; `palanca` 2D a cuadro completo en p14_4) | 38 |
| T4 p13 | 166.8-240 | 17 (Dr. Henry; las dos peleas; el Rey y Rex) | 56 |
| T5 p12 | 241-304 | 18.5 (casino/congelador; `menu` 2D en p12_4; Marjorie) | 44 |
| T6 p9 | 440.5-499 | 22 (Sra. Weathers, «¿ese hombre sabe…?»; Frank) | 36 |
| | | | **≈ 241 s = 21.5 %**; 85 % antes del 35 %; nada después del 45 % |

FUERA (clip real): p11 Zion y p10 Sierra Madre. Sus archivos SÍ están instalados (HonestHearts, DeadMoney); se dejan por cuota y ritmo: con ellas se pasa del 30 % y Sierra Madre ya salió en `fo_lugares_perturbadores`. También el comentario de Gastón (p15_5).

## Diseño frase por frase (★ = momento estrella)
**T1 · gancho, chatarrería de Gibson.** «Cerca de Novac» el mapa baja y brota la chatarrería REAL · «una anciana llama a su perro» Gibson en el patio, brazo en alto · «¡Toma, Rey!» la cámara barre el patio hasta Rey, que levanta la cabeza · «viene corriendo» carrera en paralelo entre la chatarra · ★ «la muerte» el sol se cae y la sombra de ella, con el brazo en alto, se alarga por el suelo hasta el perro, que sigue corriendo contento; ahí se corta · «setecientas chapas por su cerebro» el plato de lámina del perro se llena de chapas como si fueran croquetas · «otro perro» del plato a Rex, sentado al lado, con su domo · «misión secundaria / experiencia» aviso del Pip-Boy sobre los dos · clip · ★ «el regalo es una calavera» caja de regalo con papel gastado: salta la tapa, caen las paredes, la calavera del juego.
**T2 · REPCONN.** «Vuela conmigo» el centro de pruebas brota y se abre el domo · «una secta» necrófagos mirando al cielo entre los cohetes · «El mecánico» Chris con la llave, de espaldas a ellos · «pielsuave» CLIP · «él también es un necrófago» Chris junto a uno: misma pose, dos caras · «Es calvo» la cámara le pasa por encima de la calva y ahí se queda · «reactor / se le cayó el pelo» el peine del juego con pelos sobre la losa del Refugio 34 · «Un compañero le dijo» CLIP · ★ «toda la secta sabe» él trabaja y, detrás, cada cabeza se vuelve hacia él, una por una · «Lo necesitan» él aprieta la última pieza · «dejar en tierra» los cohetes suben y él se queda abajo con la mano en la frente · ★ «lo nombran santo» el aro de fuego del cohete, visto desde el suelo, le queda de aureola.
**T3 · Refugio 34.** «dejó Chris» su camino desandado por el mapa, de REPCONN al refugio · «abajo quedó gente» ventanitas encendidas debajo del papel del mapa · «se les mueren las cosechas» los surcos de los aparceros se secan surco por surco · «sigues el rastro» el verde corre por la tubería · CLIP necrófagos · «Mi familia…» la pantalla de la terminal frente a la puerta con el agua subiendo · p14_4 VENTANA ENTERA: ahí va la `palanca` 2D (COSECHA / FAMILIA); ni palanca ni dos luces mías · «acaban en un campo de refugiados» los rescatados llegan a Aerotech · ★ «si escoges las verduras» el soldado de la República pasa de largo frente a la familia y recoge la caja de mazorcas. SIN corte lateral.
**T4 · Rex.** Freeside: Rex echado frente a la escuela del Rey · «la receta» papel de receta: «1 cerebro (de otro perro)» · CLIP Dr. Henry · «tres donantes» recorrido por el mapa: la perra de Violet en su campamento, Lupa en la arena, Rey en su patio, cada quien en su suelo · CLIP peleas · «de la familia… otros perros» los otros cinco entran uno a uno y se sientan · p13_3 y p13_4: la `etiqueta` 2D (700 → GRATIS) va a la IZQUIERDA: sujetos a la DERECHA, sin HUD mío, sin precio ni chapas en 3D · «perfecto» ella le da unas palmadas en la pierna y Rey la sigue al edificio; la puerta se cierra (nada más) · CLIP el Rey y su Rexie · ★ «A uno de los dos le fue mejor» el patio de noche, el plato vacío de Rey.
**T5 · Strip.** De noche, la banca y los dos viejitos con las maletas · «les quitó el rancho» la cerca del rancho se va al otro lado, con Heck · CLIP casino · «le pone precio» Walter se levanta se voltea hacia el casino y Ethel le suelta el brazo (★) · p12_4 VENTANA ENTERA: `menu` 2D, ninguna cifra mía · «una forma más fina» el securitrón rueda hacia Heck · CLIP Marjorie · «paquete familiar» la banca vacía con las dos maletas, y el monorraíl se va.
**T6 · Cottonwood Cove.** Se llega por el río · la jaula con la familia, tres luces de collar latiendo · ★ «se les quita el nombre» los tres rótulos con su nombre se borran · CLIP la Sra. Weathers · «ya iban huyendo. De él» la ruta de ellos huye en el mapa y otra raya, la de Frank, sale del mismo punto detrás · «Él.» Frank solo en Aerotech. Sin daño, sin edades, sin explosión.

## Reparto con la capa 2D (Tlacuache, 29-dic)
- Sin HUD mío: p15_5 y p10_1 (tarjetas de comentario, izquierda) · p14_4 `palanca` (cuadro completo) · p13_3 + p13_4 `etiqueta` (izquierda) · p12_4 `menu` (cuadro completo).
- «Número X. Título»: rótulo del puesto arriba al centro (y ≈ .20) 3,4 s en cada p1x_0: ahí ni letreros míos ni caras.
- Entrego `tomas/_ventanas.json` y `tomas/_lista.json` como en fo_malvados_15.

## Decisiones sin el usuario
- Rex y tú SÍ están en la chatarrería: en esa misión Rex te acompaña (`misiones.md` 13).
- «No llega»: Rey nunca toca a Gibson; la toma corta con él en carrera.
