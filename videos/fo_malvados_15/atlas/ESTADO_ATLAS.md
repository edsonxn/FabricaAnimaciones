# ATLAS de `fo_malvados_15` (Gavilán, 28-dic-2026) — checkpoint
Encargo: 5 tomas (T1-T5 = p15 Novac, p14 McLafferty, p13 Curtis, p12 Nero, p11 Lanius), ~215-240 s a la vista, 3D grande ≤ 80 s. NO renderizar el final: solo cuadros + hojas; lo aprueba el revisor. Límite: martes 29-dic media tarde.
Receta: código de `fo_secretos_15/atlas` (`tomas.py` se arma con `_arma.py` de `_cab,_base,_ayuda,_t1.._t5,_cola`). `mapas/`, `texturas/`, `sonidos/crudo/` = enlaces duros: no editar en sitio.
## 28-dic 14:05 · pasada tras ver los cuadros REALES de las cinco
- Nadie caía a tiempo («cae» del juego tarda 7.5 s): clip nuevo «desploma» (1.15 s) con `_desploma.py` en tribu, tribu_2, crenshaw, jeannie, huesped (repetir tras personas.py). Los quince de T5 ya caen a cuadro.
- «cuenta» (talk_fingersteepling) dobla al personaje a 90°: PROHIBIDO; Nero usa habla/senala.
- `_opaco.py`: aletas del Lucky 38 y muro del Ultra-Luxe (caras de un lado + calcomanía) → dos caras, sin calcomanía. Repetir si se rehace sec_strip_noche.
- T4 N: noche de verdad (exposición .46, casinos prendidos), cloro con volumen, ruta que se borra. Big Sal sin sombrero (se le ve la cara).
- T3: flechas junto al cuerpo, tren y bomba salen juntos, Crenshaw de pie antes de reír, radio menos verde. T2: ceniza gris (`ceniza_gris.glb`), Alice fuera del HUD. T1: se ve caer a Jeannie (de lejos, sin sangre).
- Falta: ver estos retoques en cuadro real (`_sueltos.json`), timeline real, sonidos, tanda final.

## Diseño (segundos provisionales; ventanas = clip real)
- T1 33.1→91: mapa a Novac, Dinky y motel brotan · Carla entre cactus ★ (nadie se acerca) · ESCENARIO noche: 3 esclavistas se llevan a Carla, las demás ventanas apagadas · caja fuerte + recibo 1000/+500/+500 · ESCENARIO: el paseo, Boone apunta desde la boca, destello · recibo con sello «SIN DEVOLUCIONES». Ventanas: motel/Jeannie (~39.5-46.5), Boone en Dinky (~61.5-65), boina (~81-83).
- T2 92→158: Crimson Caravan y lista de la competencia · tres caravanas en su sitio real caen una por una (láser, plasma, todas) · ESCENARIO Griffin: tres hombres → tres montones ★ · caminos libres · Cass en el Outpost + contrato · tres montones en el libro. Ventanas: Crimson (97.5-101), Van Graff/Silver Rush (116.4-120.4), Alice contrata (127.9-131.4), comentario de Luis Gael (142.2-153.2).
- T3 159.3→217: base entera de noche, señales a la Legión, Hsu → Curtis · ESCENARIO torre: UNA ventana se enciende ★, Curtis en la radio desde la escalera · monorriel real sobre su vía con la bomba · baúl de Crenshaw. Ventanas: interrogatorio (175.4-182), Picus (~194.5-199).
- T4 222→283: Strip de noche, hilo McCarran→Gomorra · monedas de César · casinos que se apagan · ESCENARIO: cloro ★ Ultra-Luxe → Gomorra → otros · Nero y Big Sal. Ventanas: Gomorra (229-233), Clanden (246.5-250.5), Nero (264.8-268).
- T5 284→357: presa → campamento del Legado, espada junto al Mensajero · tribu rodeada y los quince ★ · casco · ESCENARIO decimación · ESCENARIO Mensajero y Lanius, se retira. Ventanas: Lanius (297.9-301.4), condición (319-326), batalla final (337.2-340.5).
## Hecho (28-dic, 12:15)
- [x] refs y relieve de 9 sitios (`_refs.py` → `bethesda_crudo/fo/mal_*_wl.json`), trajes, `_tl_prov.py` (usa `voz/palabras.json` si existe).
- [x] Las CINCO tomas escritas (`_t1..5.txt`); `_chq.sh` 0 ERROR salvo `vivo_centurion` sin extraer; `repetidos.py` 0 reciclajes. Total provisional 324.7 s de toma, 3D grande 68.5 s. Ventanas en `VENTANAS["T#"]` de cada pieza.
- [x] Personajes y escenarios extraídos (`personas.py`, `pueblos.py`, `sacar_modelos.py`), ojos pintados (`_ojos.py`), poblados aplanados (`_aplana.py`), marquesina de Gomorra cortada (`_corta_marquesina.py`), torre girada (`_gira_torre.py`).
- [x] `sonidos.py` reescrito para este video (extrae del .bsa a `sonidos/crudo_m`); se corre cuando exista `timeline.json`.
- `decorado=True` (exentos de «fuera de cuadro»): Curtis en la torre (primer plano de la cara), caravanero de Crimson, montones 2 y 3.
## En curso
- ◐ turno: vía del monorriel → cacique → cuadros reales T1 y T2 (`_cuadros.py`), luego hojas (`_hojas_hud.py`)
## Falta
- cuadros reales de T3-T5 y corregir; escenarios por sus cuatro lados (`hueco_cielo.py`); recalcular con `timeline.json`; `sonidos.py`; informe. NO renderizar el final.

## Checkpoint 28-dic 12:55
- Cuadros reales de T1 y T2 vistos (1.ª tanda) y corregidos: rótulo de Boone fuera de su cara, Carla a la vista entre los dos esclavistas, caja fuerte sin marco blanco y con rótulo, contrato/libro a la derecha con Cass y Alice a la izquierda, sello de Alice al pie, fuego de las caravanas ARRIBA de la carreta y sin franja (halo sin depthTest en `capas_s15.js`), cielo del atardecer más apagado, la carreta única seguida por la cámara. 2.ª tanda (T1 T2) formada en `turno.py`.
- T3 T4 T5: 1.ª tanda de cuadros formada en `turno.py`.
- `_vidrio.py` (nuevo): vidrios/brasas/placas sin textura de Bethesda salían blancos → color propio; correrlo otra vez si se re-extrae un `sec_*` o `caja_piso`.
- `_lejos.py` (relieve de las casillas vecinas) y `_choques.py` (personaje × geometría, §R87-6) ya aplicados a las cinco; Strip encendido a lo lejos en T3.
- Oficial de la Legión = traje de vexillarius (centurion_m.nif no importa en PyNifly).
- `sonidos.py`: `eventos()` completo (98) con T1-T5; nada suena dentro de las ventanas de clip. Se corre cuando exista `timeline.json`.
- Exentos con `decorado`: Curtis en la torre (primer plano), caravanero de Crimson, montones 2-3, ejército de Lanius, ronda de McCarran 2-3.
- 13:15, notas de Tlacuache aplicadas: el nombrado ocupa ≥ 40 % del alto (T1 Jeannie y el paseo, T2 Alice con carga al lado, T3 Hsu/Curtis/Crenshaw/espía, T4 Nero/Big Sal), horizonte con sierra y nubes en bruma en cada atardecer/noche (`cielo(…, nube=, sierra=)`), T3 sin cortar a Curtis antes del clip, rótulo del jefe a la altura de su cabeza, fogata sin disco blanco.
- Herramientas nuevas: `_anims.py` (¿existe cada animación?), `HU=1 bash _mq.sh T# t…` (visor CPU CON rótulos), `_ing.py` (ingredientes de miniatura → `../miniatura_ing/src/`; salen en la tanda de cuadros con la marca `_ing_pendiente`).
- Las ventanas de clip exactas (segundos locales) están SIEMPRE en `tomas/_ventanas.json`; con `timeline.json` se recalculan solas.
- Falta: hojas T3-T5, `timeline.json` real → recalcular, informe. NO renderizar el final.

## 28-dic 13:55 · IDENTIDAD de personajes (aviso urgente de Tlacuache) — hecha por CPU, sin Blender
`_cara.py` (nuevo; `personas.py` ya lo llama solo): a cada `vivo_*.glb` con nombre le pone la forma de cara de su registro NPC_ (FaceGen × .egm), su piel (`facemods`), sus ojos, la textura ALTERNA de su ropa (`_txalt.py` la lee del ARMO) y las piezas que faltaban. Originales en `_base_glb/`. Comparación modelo × foto de la wiki: `_retratos.py [nombre…]` → `previews/_camara/_retratos_N.jpg`.
- identidad ✔ Lanius: el nif del casco SÍ trae la máscara; la cabeza humana la atravesaba → quitada. Espada = `legateswrod.nif`, la misma de su NPC_ (WeapNVLegateSword); se veía corta por perspectiva.
- identidad ✔ Jeannie May: mismo vestido del juego, pero con su textura (`outfit02fold`, café sucio); era azul porque el ARMO lleva textura alterna.
- identidad ✔ Boone: `shades.nif` (aviador) con cristal negro entero.
- identidad ✔ Alice (traje `outfitdarkf`, corbata roja) · Cass · Curtis · Hsu · Nero · Big Sal (con su sombrero, echado atrás 20° para que se le vea la cara) · Clanden (chaleco verde, camisa azul, perilla) · César.
- identidad ✔ Crenshaw: casco `trooperhelmglasses` con goggles.
- Hidebark (Lanius joven, sin casco): cara del NPC_ de Lanius; la ropa tribal es invención (en el juego no sale).
- Carla: no hay modelo ni registro suyo (en el juego nunca se ve viva) → civil genérica. El Mensajero: personaje del jugador, sin cara oficial.
- Cachino: ni el guion ni las tomas lo nombran; sin modelo.
Checks tras el cambio: chequeo 0 ERROR / 574 AVISO, repetidos 0, `_anims` listo 30. EN FILA: `_cuadros.py T1-T5 --sueltos` + `_ing_pendiente` (rehace los ingredientes). FALTA: verlos en real, timeline.json → recalcular, cuota/35 %, sonidos, tanda completa, informe.
- 28-dic 13:56 · Jeannie: cristal de los lentes QUITADO (queda el armazón, se le ven los ojos) en vivo_jeannie.glb = todas las tomas; queda en _cara.py. Tlacuache dio identidad ✔ a los 12 retratos: no tocar más identidad.

## 28-dic 14:25 · RECÁLCULO CON EL TIMELINE REAL (13:59)
- Tomas: T1 32.41-90.00 · T2 90.15-157.01 · T3 157.65-217.20 · T4 217.65-276.99 · T5 277.59-347.88 (todo antes del 35 % = 379.5 s). Cuota 29 % completa, 21.8 % a la vista; 3D grande 6.2 %. chequeo 0 ERROR, repetidos 0.
- Ventanas (las VIEJAS de arriba ya no valen; manda `tomas/_ventanas.json`):
  - T1 38.54-42.72 p15_1 el motel Dino Dee-Lite y Jeannie May atendiendo (clip real FNV)
  - T1 59.83-64.17 p15_2 Boone en la boca de Dinky, su diálogo de «One for My Baby» (clip real)
  - T1 78.85-80.81 p15_4 ponerse la boina del 1st Recon en el Pip-Boy / frente a Dinky (clip real)
  - T2 96.28-99.52 p14_1 la Crimson Caravan por dentro: el patio con brahmanes y Alice en su escritorio (clip real FNV)
  - T2 117.35-122.16 p14_3 Silver Rush: los Van Graff y sus armas de energía (clip real)
  - T2 127.33-129.51 p14_4 Alice McLafferty te da el trabajo (clip real)
  - T2 139.59-150.85 p14_5 comentario de Luis Gael: tarjeta + ED-E en la Divisoria (clip real)
  - T3 163.33-165.39 p13_1 el Campamento McCarran por fuera, la terminal y las tiendas de la RNC (clip real FNV)
  - T3 173.23-179.04 p13_2 el capitán Curtis en su oficina y los interrogatorios en McCarran (clip real FNV, «I Put a Spell on You»)
  - T3 191.15-195.76 p13_3 Curtis/Picus: su diálogo cuando lo confrontas o con uniforme de la Legión (clip real)
  - T3 198.32-202.74 p13_4 viaje en el monorriel de McCarran al Strip y, si alcanza, las barracas (clip real)
  - T4 222.45-226.84 p12_1 el Strip de noche y la fachada o el lobby de Gomorra (clip real FNV)
  - T4 242.27-248.91 p12_3 Clanden en su cuarto de Gomorra, diálogo de «How Little We Know» (clip real)
  - T4 260.59-262.55 p12_4 Nero en su oficina de Gomorra (clip real)
  - T5 281.56-283.39 p11_1 la presa Hoover (clip real FNV; sirve ia_nv_presa_1)
  - T5 290.99-293.59 p11_2 el Legado Lanius de cerca en su campamento (clip real FNV)
  - T5 312.04-317.29 p11_3 la Legión: entrenamiento en Fortification Hill o cruces en la carretera (clip real; nada de ejecuciones a cuadro)
  - T5 328.12-333.66 p11_5 segunda batalla de la presa Hoover, el asalto al campamento del Legado (clip real)
- Cambios: ventanas nuevas T3 (McCarran) y T5 (presa); T4 la cámara centra la presa Hoover; T5 «tomar la presa» ya con la presa a la vista; Lucky 38 sin jirones (`_haces.py` quita los haces de luz recortados del modelo sec_strip_noche); T4 puerta y T5 campamento con más exposición; suelo del Strip más ancho.
- Sonidos: `sonidos.py` corrido, 100 pistas en `tomas/_sonidos.json` (si cambia una ventana, repetir).
- ◐ En turno (bhukk9r10): `_cuadros.py T1..T5 --paso 2 --anclas --sinven`. Luego `_hojas_hud.py`, mirar, corregir, informe.

## 28-dic 14:59 · CORRECCIONES TRAS MIRAR LA TANDA REAL COMPLETA (248 cuadros)
- T1: la caída de Jeannie se ve completa antes del recibo · T2: la escena de Cass dura hasta el clip · T3: **Curtis flotaba 136 unidades** en la torre (piso real 12144, medido en el .glb): bajado, detrás de su escritorio, y cámaras rehechas; el llano sigue hasta la sierra (`LLANO`) en T1 y T3 · T4: Nero entra cuando ya cabe en cuadro, rótulo Lucky 38 bajado, fuera el edificio suelto (`gtstorecorner`), luz más neutra en Big Sal · T5: Lanius ya no cruza los brazos con la espada; rótulo «Se retira» antes de que el Mensajero lo tape.
- chequeo 0 ERROR, repetidos 0, sonidos regenerados (100), ventanas SIN cambio.
- ◐ En turno: cuadros reales de las 5 (`_cuadros.py T1 T2 T3 T4 T5 --paso 2 --anclas --sinven`) → luego `_hojas_hud.py`, mirar, y mandar informe a Tlacuache. NO renderizar el final.

- 15:20 · La 2.ª tanda real enseñó: `LLANO` tapaba el relieve (ahora `yFija=.012`) y el motor solo respetaba la bruma del ÚLTIMO «ambiente» de cada toma (horizonte negro en T3): capa propia `niebla_s15` en capas_s15.js, la pone `toma()`. T3: las pistas verdes van por el mapa (`ruta`), de canto parecían rayas. ◐ 3.ª tanda completa en turno.
- 15:12 · T5: Arizona movida a u=.892 y cámara más cerca (se veía el borde negro del mapa); el sentenciado sube .024 al arrodillarse; cámara más alta para que «uno de cada diez» no tape cabezas.
- 15:25 · 3.ª tanda: **revisión pre-render ✔ T1 y ✔ T2** (hojas de las 15:18, miradas por Gavilán; falta el revisor aparte). T3-T5: turno.py mató la tanda por memoria (4.4 GB libres del sistema, dos java de otra cosa con 4 GB) antes de T3; ◐ relanzadas una por turno. Las hojas T4/T5 de las 15:19 son de cuadros viejos.

## 28-dic 15:50 · revisor aparte: T1 ✗ y T2 ✗ (`_revision_T1T2.md`) → corregido en las cinco
- `rumboSuave` .45 en `actor()` (Hidebark .12): nadie se voltea en un cuadro. `tiro()` + `BOCA_ARMA`: el que dispara apunta con el ARMA (se abre 39-40° del cuerpo) y el rayo sale de la punta medida (Boone, matones, Griffin, Sal).
- T1: esclavistas y Jeannie sin media vuelta, sin suelo verde, sin letrero de .25 s, caja sin marco (nodo oculto), las tres pilas a la vista. T2: brahmán en la vara, fuego vertical (`fuego`), Cass a 6-12° y su Outpost ya con relieve, suelo nítido y `_lejos`; HECHA CENIZAS .45 s antes; sello arriba. T5: lumbre en la fogata.
- En turno: T1 y T2 solo sueltos (`_sueltos.json`; los cuadros de antes en `previews/_camara/T1_ant`, `T2_ant`); T3, T4, T5 completas. 3D grande 7.2 %.

### 28-dic 15:50 · correcciones del revisor, segunda vuelta
- **Lumbre:** capa propia `hoguera_s15` (`capas_s15.js`): carretas de T2, la de Griffin y la fogata de T5. Vista en cuadro real ✔. Las del mapa se apagan en `N0+.25` (antes flotaba una llama en 22.10).
- **T3:** `oculta="dlc03"` (pistas rotas junto a la torre), luz de la torre más baja, Crenshaw sin casco/lentes.
- **T4:** fundido de salida de los actores .35 → .1 s (`actor()`): el omerta salía SIN CABEZA en 17.32. Vale para las cinco.
- **T5:** `D=(V2[1]-1.0…)`: el campamento ya está en pie al salir del clip; cámara de 32.3-34.5 más abierta (la cresta de Lanius se metía bajo el menú).
- Sonidos regenerados (100). chequeo 0 ERROR · repetidos 0 · cuota 29 % / 21.8 % a la vista.
- **T1 ✔ mío.** T2: falta ver 21.2-22.1. T3: 6 sueltos en fila. T4: 4 sueltos en fila (juego completo en `T4_rev`). T5: completa en fila.

### 28-dic 15:55 · cierre de T1 y retoques
- **T1 (lista del revisor):** luz de la puerta y relleno lejos de la cara de Carla (`FN(40,95)` 1.02 alto · `FN(245,-30)` cálida); la bala sale del cañón en la pose «apunta» (`BOCA_ARMA["boone_ap"]`, a tRes todavía no entra «dispara»); Jeannie cae a `tRes+.15` (×1.25) y su golpe a +.95; renglones del recibo cuando llega el papel; `esclavista` pasa a la izquierda (su «senala» abre el brazo 107°) y `esclavista_2` a la derecha con «apunta»: los dos hacia Carla.
- **T3:** la losa negra al pie de la torre era la sombra horneada `mccarran_terminal05_10` (sin alfa): oculta, igual que `wall-shadow`.
- **T5:** completa mirada ✔ (copia en `T5_rev`); fogata: llama metida en el canasto, base redondeada, sin el disco plano `NV_FirePitA:1`.
- En fila: T1 11 sueltos · T2 4 · T4 4 · T3 3 · T5 5.

### 28-dic 16:00 · T1 ✔ y T2 ✔ (Gavilán, en cuadro real)
- T1: `T1_hud_1.jpg` (11 cuadros de cierre) limpia → lista para render cuando Tlacuache confirme. T2: `T2_hud_1.jpg` (21.2-22.1) + `T2_rev3/`.
- T4: lo del «omerta sin cabeza» NO era el fundido: era el ala del sombrero contra la puerta oscura. Va sin sombrero (`oculta="SuitHat"`) y más cerca de Nero. 5 sueltos en fila. T3 (3) y T5 (5) en fila.

## 28-dic 16:12 — T1 confirmada (CONGELADA) y bloqueo de T2
- T1: render final en la fila (lo lanzó Tlacuache). `_base.txt` tiene `CONGELADAS={"T1"}`: tomas.py ya no reescribe T1.json (md5 42f220a0…). No tocar `capas_s15.js` ni los GLB de T1.
- T2: `_vidrio.py` acepta nombres; corrido en `sec_outpost_sitio` (4 materiales sin textura), `sec_mccarran_base` (14) y `sec_strip_noche` (17). `_retoca_glb.py`: pelo de Cass pelirrojo, caja de Griffin apoyada, tanque de cloro oscuro, sombras horneadas de McCarran fuera. Los cuerpos al desintegrarse llevan la misma pose que el actor.
- T4: el omerta del sombrero se pasó junto a Nero (quedaba bajo el panel). T5: fogata ✔ en cuadro real.
- En la fila: cuadros de cierre T2 → T4 → T3 (`_sueltos.json`). Chequeo 0 ERROR, 0 reciclajes, 29 % / 21.8 % a la vista.

## 28-dic 16:15 — ◐ T5, primera vuelta del revisor (8 puntos)
- Hecho en `_t5.txt`: 1) la tribu en dos filas a pasos iguales (`_arco15`, medido con las mallas: nadie encima, ni de pie ni caído) y ruta de Lanius por dentro; 3) clip nuevo «levanta» en vivo_recluta (`_levanta.py`; el «alza» del juego solo sube la cara) a 47.8 y cámara .5 s más tarde; 4) arrodillado +.06 y mancha .5; 5) tablero se para en el séptimo (`cual=6` en hud.py); 6) el Mensajero se aparta a la derecha; 7) sin año en Arizona y en la tienda (`valor=None`); 8) fin de ruta más lejos del jefe y la opción de diálogo arriba (`y=100`).
- Falta: 2) ropa. `personas.py` vivo_tribu_a…e (en turno, buqvm5zzg) → mirarlos con `_pose.py`, elegir 3 (hoy a/b/c en `_t5.txt`), y luego `_cuadros.py T5 --sueltos` (15 cuadros ya puestos en `_sueltos.json`).
- personas.py con nombres ya solo repasa esos personajes. OJO: si se rehace vivo_recluta, correr `_levanta.py`; vivo_cass, `_retoca_glb.py`.

## 28-dic 16:35 — rótulos que cambiaban de lado en el render final (T1 ya renderizada)
- `_anclas_cpu.py` (nuevo, sin GPU): anclas a 30 fps de cada toma + qué rótulo cambia de lado y cuál toca una cabeza. `_hojas_hud.py` ya llama a `lado_seguro` con ellas: la hoja = el render final. `hud.lado_seguro` cuenta también el `sube`.
- Tapaban una cara: T3 «La Legión» (César) y «Soldado Crenshaw»; T5 «El jefe», «Lanius» y «La Legión». Corregidos; repaso de T1-T5: ninguno toca una cabeza. T1.json se deja congelada (corresponde al mp4).
- El primer intento de cuadros de T2 lo mató turno.py por memoria (16:25); repetido en b9r9oqcqm. No correr `_anclas_cpu.py`/`_mq.sh` de varias tomas mientras corre un cuadro propio.

## 28-dic 16:45 — T5: tribu vestida, cuadros en la fila
- vivo_tribu_a (tribal con hombrera), b (chaleco y mohicano), c (camisa y botas) en `_t5.txt`; medidos con su malla: nadie encimado. «El jefe» y «Su mejor guerrero» con el rótulo a los pies. 0 ERROR, 0 reciclajes.
- En la fila: T4 y T3 (bjsdewom1), T2 (b9r9oqcqm), T5 (buicifdz2). Al salir: `_hojas_hud.py`, mirar y avisar por partes.

## 28-dic 16:50 — T2 a falta de 2 cuadros; T3 y T4 listas para el revisor
- T2: `T2_hud_1.jpg` (9 cuadros de cierre) limpia. Los filetes de la estatua seguían en gris medio: bajados de .13 a .045 en `sec_outpost_sitio` DESPUÉS del cuadro (no visto en real).
- T4: `T4_hud_1.jpg` (10 cuadros) + `T4_rev/` completa. El omerta del sombrero queda con los ojos bajo el ala (figurante).
- Faltan cuadros T3 (bjsdewom1) y T5 (buicifdz2).
- T3: cuadros 16:48 mirados, limpios → `T3_cierre/`. T4 → `T4_cierre/`. T5: 15 cuadros de las 16:47 mirados → `T5_cierre/` (7 de 8 puntos ✔; el arrodillado de frente parecía cortado por las rodillas → puesto de tres cuartos).
- En turno (benqrx37x): T5 45.70/46.94/48.60 y T2 41.00/46.00 (filetes de la estatua). Después: chequeo.py + repetidos.py + _choques T5 y congelar T2.

## 28-dic 16:55 — T2 y T5 ✔ y CONGELADAS
- T2 41.00/46.00 y T5 45.70/46.94/48.60 limpios. T2: render final formado por Tlacuache. T5: lo forma Gavilán con `_cierre_t5.sh` (chequeo → `_final.py T5` solo con 0 ERROR; log `_cierre_t5.log`).
- NO correr `tomas.py` (reescribe `_hud.json`) ni tocar GLB/`hud.py` hasta que existan `final/T2.mp4` y `final/T5.mp4`. T3 y T4 con el revisor.

## 28-dic 17:15 — T3 y T4 ✗ del revisor: arreglos en `tomas_b/`
- `FAB_TOMAS=tomas_b` hace que `tomas.py`, `_cuadros.py`, `_cpu.py`, `_mq.sh`, `_anclas_cpu.py` y `_choques.py` trabajen en `tomas_b/` SIN tocar `tomas/` (T2 y T5 renderizándose). Respaldos `_prev_t3c.bak`, `_prev_t4c.bak`; cambios en `_ed30.py`.
- T3: bomba dentro del vagón, tren transparente desde 39.4, una sola flecha a César, aviso rojo en la terminal, baúl que se abre (`_baul_abierto.py`), pistas a Curtis, 2 bardas fuera.
- T4: rótulos de casinos sobre su edificio, clientes con camino medido, presa apoyada (nivel -2343) con fuego y humo, sin puntos blancos (`gomorrahlights`), sin trazos amarillos, Nero arriba de la banqueta, giro de Big Sal en 1 s.
- Cuadros en turno (bpl73onp5). Si salen limpios: `turno.py … "bash videos/fo_malvados_15/atlas/_cierre.sh T3 T4"` (exige final/T2 y final/T5).

## Checkpoint 28-dic ~18:05
- `final/T2.mp4` (66.9 s, 17:08) y `final/T5.mp4` (70.3 s, 17:37) renderizadas, sin negros ni congelados. T1 ya estaba.
- T3/T4 mirados en cuadro real (17:48): limpios salvo retoques. Hechos (`_ed31.py`, ya corrido): 2 bardas fuera del terreno quitadas del GLB (`oculta` no servía: la malla se llama `walllong_N`, no como el nodo), tren al .6, humo sobre la presa, luz a la mitad, flecha que cae junto a la presa. `chequeo tomas_b` 0 ERROR.
- Cuadros nuevos formados (T3 2-4 y 39.3-40.6; T4 19.8-20.95). Si salen bien: `turno.py … "bash videos/fo_malvados_15/atlas/_cierre.sh T3 T4"`.

## Checkpoint 28-dic ~18:10
- T3 ✔ y T4 ✔ de Tlacuache; mis últimos retoques mirados y limpios (tren al .45: al .6 tapaba la bomba). Hojas de `tomas_b` ya en MAYÚSCULAS como el final (`_anclas_cpu._mayus`); ningún rótulo se corta ni toca cabeza.
- ◐ En turno: `_cierre.sh T3 T4` → `final/T3.mp4`, `final/T4.mp4`. Después: negros/congelados, hoja cada 6 s, informe final.
- `sonidos.py` regenerado: la tapa del baúl suena en «piezas».

## Checkpoint 28-dic 19:05 · ATLAS TERMINADO
- `final/T1..T5.mp4` renderizadas (57.6 · 66.9 · 59.6 · 59.3 · 70.3 s). T3 y T4 a las 19:00: chequeo 0 ERROR, 0 reciclajes, sin negros ni congelados, rótulos en MAYÚSCULAS y completos.
- «PRESA HOOVER» sale debajo de su marca en el final (arriba en la hoja): se lee bien.
- Sonidos: `tomas/_sonidos.json` (103) + `sonidos/at_NN_*.mp3`, regenerados 18:08. Nada pendiente de Gavilán.
