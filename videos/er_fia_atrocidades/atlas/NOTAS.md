# NOTAS del Atlas · er_fia_atrocidades (Gavilán)
## Checkpoints
- [28-dic] Tubería copiada de Sellen y limpia (tomas.py corre con timeline provisional, sin tomas). Variables: FI_MUESTRAS, FI_TL. Capas propias `_fi` en `capas_fi.js` + `escenarios_fi.js`.
- [28-dic] Lugares medidos: `_medir/lugares_fi.json` (script `_lugares.py`, hoja `lugares_check.jpg` mirada: todos sobre su dibujo). Subterráneo: `marcadores_rios.json` = 461 marcadores de Fextralife ya en u,v de `ti_rios_8k` (afín SIFT 1066 pares, error ≈ .0004).
- Letras: los mapas ER originales no llevan nombres legibles (cintas con garabato del juego) y están nítidos a 8K: §R82 no aplica; los nombres los pone el HUD.
- MISMO marco u,v en superficie y subsuelo: el trono del Príncipe (.4646,.3447) queda bajo la muralla norte de Leyndell (.4419,.385).
- [28-dic] Láminas: `_baja.py` (Fandom/Fextralife, fuentes en `_ref/`) → `_recorta.py` (rembg por turno) → `fotos/` + `_medir/fotos_hoja.jpg`. `_texturas.py`: alfombra REAL del cuarto de Fia enderezada y las tres armas REALES de la mesa.
- [28-dic] Escenarios `mesa_redonda_fi` y `raigambre_fi` en `escenarios_fi.js` (documentados en su cabecera). Prueba por los cuatro lados: `_prueba_esc.py mesa|raiz [índices]` por turno.py → `_medir/esc_mesa.jpg`, `_medir/esc_raiz.jpg`.
- NOMBRES del dossier para el HUD: Bendición del baldaquino · Daga desgastada · Sello maldito de la Muerte · Torre sagrada de Liurnia · Raíz Profunda · Conjunto siamés · Hechicero Rogier · Lionel, el Corazón de León.
- El cuarto de Fia del juego (captura `fotos/_crudo/fia_pagina.png`) tiene chimenea, alfombra, cama con cabecera tallada y pie bajo: NO tiene dosel. Se hizo como en el juego.
- Escenario C `iglesia_fi` copiado del clip real egk6EyTlreg 48-60 s (`_ref/iglesia_clip.jpg`). HALLAZGO: la cama de la Iglesia inferior es el MISMO mueble que la de Fia en la Mesa Redonda. El cadáver va tapado con la manta (no hay lámina de Lionel seco): el cuerpo real lo enseña el clip.
- `_recorta_mano.py`: abrazo, Godwyn, Lionel (arte oficial) y Vestido (ícono del juego) + limpieza de velos de rembg.
- La Mesa Redonda NO está en el mapa: se llega saliendo del papel por el borde, a oscuras, guiados por la luz de la gracia; dentro ya es el salón cerrado (nada de fortaleza inventada por fuera, que el juego no enseña).

- [28-dic] `velo_fi`: castillo levantado sobre su dibujo (torres/murallas/casas medidas: `_medir/_velo.py` → `velo_castillo.json`, `velo_check.jpg` mirado).
- [28-dic 12:05] T1-T7 ESCRITAS (T8 reserva: `FI_T8=1`) con HUD, ★ y SFX (`sfx_tomas.py`, piezas sin usar en otros ER). En seco: `chequeo.py` 0 ERROR y `repetidos.py` 0 ERROR esperado. SIN VER en render: en la fila de turno van `_prueba_esc.py raiz/mesa/iglesia` → `cuadros.py T1_recibo T1b_ascua` → `cuadros.py` T2-T7 (hojas en `previews/_camara/<Tn>_hoja.jpg`).
- `mini.py` = 5 cuadros limpios 1920×1080 a `_mini/` (cuarto_fia, abrazo, velo_levantado, ascua_cruza, ascua_raices): correrlo cuando T1b, T2 y T5 estén miradas.
- Ventanas de clip real que deja abiertas el Atlas (`tomas/_ventanas.json`): p4_1 «los mata, cobra…», p4_3 «sentado en un balcón…», p4b_2 «Seco. Acostado…», p3_3 (D la recibe).
- Ojo: `turno.py` NO tiene --estado ni --help: los encola como trabajo.

- [28-dic 12:10] Escenarios cotejados con los clips de Tlacuache (`_ref/tl/*.jpg`): cuarto de D = armería (duelas, alfombra roja, repisas al fondo, escudos colgados, armero, apliques); cuarto de Fia + tinajas, pila de libros y cuadro (fuera el baúl, que se metía en la cama); Trono con agua VIOLETA y manchas ámbar, raíces más negras, cúpula a 1536×768 con la mitad de trazos (memoria). Sin ver en render.
- [28-dic] T8 ENTRA (margen de cuota); `FI_T8=0` la quita. `cuadros.py` saca los de `_mini/` al empezar T2.
- Clips reales de las ventanas: p4_1 XabbhPQqSu4 72-84 o rqF4MwhXCaA 95-107 · p4_3 xzYdG6KV-wQ 156-170 · p4b_2 egk6EyTlreg 51-60 · p3_3 SaDOaZn0OQ0 170-185.
- NO renderizar tomas enteras sin el ✔ del revisor aparte (lo lanza Tlacuache cuando le diga que las hojas están).

## ESCALETA v2 (guion v2; claves de frase; segundos provisionales)
Escenarios: A = mesa_redonda_fi, B = raigambre_fi, C = iglesia_fi, M = mapa.
| Toma | Frases | ≈ s | Forma | Clip real dentro |
|---|---|---|---|---|
| T1_recibo | introb_1-2 | 24 | A: el calor sale por la espalda en hebras; las velas se apagan en ola y su lumbre va a ella; salida de espaldas del frío al oro; cinco brasas en la mesa | — |
| T1b_ascua | introb_3 | 9 | M: la brasa cae sobre el papel, se hunde y lo pone a contraluz: debajo, las raíces y el trono | — |
| T2_pasillo | p5_1-2 | 28 | A: a pie, de la mesa a la cama; el regalo brota del abrazo | — |
| T3_velas | p5b_3 (2.ª mitad)-p5b_4 | 32 | A: bodegón en la mesa, siete llamas cruzan a un cirio frío; la gracia sopla | — |
| T4_salen | p4_1-2 | 25 | B: 1+1+3 salen del agua, se deshacen en runas; el segundo vuelve: Rogier | pelea con los campeones |
| T5_velo | p4_3 | 15 | M: el castillo brota de su dibujo, señal azul en el puente, el hilo sale hacia arriba | Rogier en el balcón |
| T5b_hilo | p4_4 | 11 | A sin techo, como maqueta, de noche: el hilo baja, llega a la cama y gotea | — |
| T6_padre | p4b_1-3 | 43 | C: Lionel tapa el sol; al deshacerse la luz llega a la cama; cuerpo y Vestido en la MISMA cama | cadáver real |
| T7_daga | p3_1-3 | 46 | A: cámara pegada a la daga hasta la mano de D | D la recibe |
| T8_porton | p3_4-5 | 15 | A: el portón se abre; D en el suelo y ella de pie | — |
- T8 acaba ≈ 47 % con la provisional.
- Numeración del director: sus «1-6» = precio del abrazo (T1), ascua (T1b), oficio (T3), los de su cama (T4-T6), casa (T2) y daga (T7). «7» Ranni y «8» dos cuerpos caen después del 60 %: fuera.
- No se duplican las 2D del video. p3_6 (la MARCA, media rueda) se queda para la 2D.
- Hechos: la daga se la regaló «alguien»; T5 no dice que Fia lo enfermara; T6 no explica qué pasó; T8 no enseña arma ni manera; «Círculo de Elden».

- [28-dic 12:40] MIRADOS escenarios (raigambre ya no muere por memoria) y 1.ª hoja de T1-T7. Corregido y en la fila para volver a mirar: manta de la cama por delante de la falda, hoja de la puerta tapando el cuadro (T1), cámara dentro del ropero (T1), pasillo lento (T1), contraluz del mapa turbio (T1b), bendición encima de la cabeza (T2), llamas separadas del pabilo y cera quemada (T3), muros tapando y hilo grueso (T5b), manchas y vestido oscuro (T6), silla delante de D, daga tapando la cara y de canto (T7), agua muy violeta (T4).
- `fotos/fia_abrazo.png` mide 368x476: `_abrazo_x3.py` (ESRGAN, por turno) hace `fia_abrazo_x3.png`, que es la que usan T1 y T2.
- `mesa_redonda_fi` admite `sinSilla:[i]`; `rito_fi` admite `tFria` y `tFila`.
- TIEMPO (estimado, NO medido): las hojas salen a ~0.7 s por cuadro con 16 muestras, carga incluida → 7 560 cuadros a 24-32 muestras ≈ 2-2.5 h de GPU sin contar la fila. Confirmar con T1.

- [28-dic 13:40] TIEMPOS REALES puestos (corridos -3,0 s después; ver `_lista.json`): `_lista`, `_ventanas`, `_hud`, `_eventos2d` y `render/*_sfx.json` regenerados. Cuota 266 s = 23 %, 22,0 % a la vista, acaba en 528 s (47 %). chequeo y repetidos 0 ERROR; claves de cámara y capas en orden.
- ANTES DE RENDERIZAR T5b: volver a correr `tomas.py` (sin FI_MUESTRAS) y `sfx_tomas.py`: `seleccionar` afina las palabras de p4_4 (la toma ancla cuarto, sabe, noche, contaba, cama, lloraba).
- T8: el letrero «Pasada la forja de Hewg» lo pone el director en 2D; el HUD de T8 va vacío.
- 2.ª ronda mirada: T3, T4, T6 bien. En la fila: T8+T5 (13:07), T1b+T1+T2+T5b+T7+mini (13:12) y T3+T4+T6 a tiempos reales para el revisor.
- [28-dic 13:55] 3.ª ronda mirada: T1b BIEN. T1/T2/T5b/T7 corregidas SIN COMPROBAR: lumbre nueva por shader (`matFuego` en escenarios_fi.js; la vieja se veía como discos), manta que sigue a la sábana, `fotos/fia_abrazo_x3b.png` (dobladillo curvo), calor con hebras redondas y menos luz (piel quemada), hilo de T5b entra por detrás, no pegado a la lente, y T7 `sinSilla=[0,1]` (el respaldo tapaba la cámara en 29,2 s). `_mini/cuarto_fia.jpg` hay que repetirla con la lumbre nueva.
- [28-dic] T3, T4, T6 a tiempos reales MIRADAS: T4 y T6 BIEN; T3 retocada SIN COMPROBAR (`rito`: cera traslúcida solo arriba, pabilo naranja, base azul de la llama, y el cirio «casi prende» con una llamita que late).
- [28-dic] T8 y T5 miradas: D tendido no se leía → ahora es el cuerpo de D del juego (`fotos/d_muerto_x3.png`, recorte de `_crudo/d_muerte.png`) y Fia de pie delante de sus pies. Rogier tenía un AGUJERO en el pecho y Lionel muchos: `_tapa_huecos.py` → `rogier_pie2.png`, `lionel_pie2.png` (afecta T4, T5, T6). T5: cámara sin borde del mapa; ventana de clip hasta el final de la toma. Todo SIN COMPROBAR en cuadros.
- [28-dic] `seleccionar` PASÓ: timeline definitivo (1133,25 s); `tomas.py` y `sfx_tomas.py` regenerados (T5b con palabras afinadas). Fecha nueva: jue 31-dic 12:01. Huecos de TODAS las láminas revisados y tapados (`_tapa_huecos2.py`; antes en `fotos/_antes_huecos/`; `bendicion.png` se dejó original porque es translúcida). Falta: mirar las hojas de la fila, luego avisar a Tlacuache con las diez.
- [28-dic 14:22] Hojas nuevas MIRADAS y BIEN: T1, T2, T5b, T7 (y T1b). Brasas de la chimenea menos rosas (retoque de color, se ve en la siguiente tanda). FALTAN por mirar: T3, T8, T5, T4, T6 (tareas en fila) y `_mini/`.

## Revisión 1 (revisor aparte, 28-dic ~14:35): T1b ✔ · T1, T2, T7 ✘   ([ ] pendiente · [x] corregido y visto)
COMÚN AL CUARTO (T1, T2, T7; también T3, T5b, T8 si lo comparten) — IMPIDE
- [ ] A. Cuadro sobre la cama vacío → pintura grande del Árbol del juego (de `medios/scene-015.mp4`, último segundo), marco oscuro tallado.
- [ ] det: almohadas como huevos de piedra (aplanar, hundir); sábana con cuadrícula de malla (quitar trama).
T1 — IMPIDE
- [ ] 1. 0.40, 5.20, 12.40: la cama atraviesa a la pareja (larguero corta el bordado, sábana en pico, tablón borra la falda) → adelantar figura o limitar giro; comprobar cada 0.5 s de 0 a 15 s.
- [ ] 2. 19.2-22.2 «la mujer de negro que te esperaba sentada en una cama»: entera, centrada en el arco y con la cama hasta ~21.8; gira a la mesa en «Mesa Redonda» (22.2).  → hecho en código
- [ ] det: calor sale de un vértice (repartir por la espalda, desvanecer puntas); hilos a 10.0 como cables (que se vea una vela de origen); brasas en bloques planos (12.4-14.8); cinco brasas quemadas en rosa (24.4-26.1).
T1b ✔ (puede renderizarse ENTERA a calidad final, por turno; medir minutos por segundo de toma)
- [ ] det: 0.4-1.6 asoma el canto del mapa con negro (cerrar encuadre); 2.8 destello rosado, que dure poco.
T2 — IMPIDE
- [ ] 1. 26.8-29 la Bendición mordida y con medias lunas sueltas → cuadros en 25.4, 26.0, 26.8, 27.7, 28.8; si no se lee, fondo oscuro suave.
- [ ] 2. 7.6-22 tira de madera rojiza en la manga izquierda de Fia → borrarla de `fia_sentada.png` (también T7, T5b).  → hecho en código
- [ ] 3. Comprobar 22.4-23.0 cada 0.1 s el cambio «sentada» → «abrazo»; si parpadea, paso de cámara tras el poste.  → hecho en código
- [ ] det: HUD repite el ícono que flota en 3D (dejar uno o que el 3D viaje al HUD); 10-14.8 acercarse un 15-20 % menos.
T7 — IMPIDE
- [ ] 1. 31.6-48 D: usar `fotos/d_juego.png` (de frente, máscara dorada, dos piernas), resolver la espada cortada; T8 a juego.
- [ ] 2. 43.6-46 la daga acaba en la palma, iluminada, hasta ~45.5; si no, alargar el clip real y avisar.  → hecho en código
- [ ] 3. 22.0-24.4 daga entera y centrada (alejar ~20 %), luz cálida de frente, fragmentos casi sin grosor.  → hecho en código
- [ ] det: D entra hacia 29.5; daga 0-5.2 más pequeña, en la mano y con sombra; pies y punta de la espada dentro (34-46); quitar la silla bajo la capa (36.4-38.8).

**15:00 · corregido en código, falta VERLO en cuadros (fila de turno):** láminas nuevas por `fotos/_rev1.py` (`d_entero.png` = D del juego con la espada entera y su faldón de escamas; `fia_sentada.png` sin la tira, original en `fotos/_antes_rev1/`; `pintura_arbol.jpg` con el marco del juego; `daga_nucleo.png`). Cuarto: pintura, almohadas, sábana sin trama, brasas con corteza. T1: pareja en z .84 con giro limitado (`yaw`), se deshace en ascuas y queda ella sola; la cámara sale de espaldas en línea recta por el arco y sigue hasta la mesa (sin latigazo). T2: la cámara se hunde en la capa y al salir ya son dos; bendición con fondo oscuro y bordes suaves; el HUD es marcador, sin ícono repetido. T7: D nuevo, clip real alargado hasta 505.44 global (44.98 de la toma; tope aprobado por Tlacuache: scene-059 acaba en 505.47) → la daga ya no tiene que caer en la palma. Antes de los cambios: `_medir/{tomas.py,escenarios_fi.js,capas_fi.js}`. Atlas = 24 %, 21.9 % a la vista, 0 ERROR.

**15:40 · hojas miradas:** T4 ✔ (Rogier sin agujero) · T5 ✔ · T8 ✔ (D muerto, el mismo modelo del juego; Fia delante) · T6: bien, salvo la cuadrícula en las telas de la cama y el cuerpo bajo la manta, que parecía una sierra → telas lisas y silueta nueva (cabeza, vientre, rodillas, pies); se repiten los cuadros de la cama. `abrazo.jpg` de `_mini/` se repite.

## Revisión 2 (28-dic ~15:45; T3, T4, T5, T8: las cuatro ✘)   ([ ] pendiente · [x] corregido y visto)
DECISIONES DE TLACUACHE: T5 = clip real corrido desde 279.12 («contra Margit») hasta el fin (el hilo nace en T5b). T8 = empieza en 514.0, puerta YA entreabierta (508.6-514.0 = scene-060); suelo del cuarto de D de tablas (scene-061), sin alfombra roja. Cuota ≥ 20 % a la vista. T1b: su hoja nueva vuelve al revisor ANTES del render entero.
- [ ] T3-1 velas crema se vuelven negras 22.4-31.2 → relleno cálido desde cámara, crema apagada.
- [ ] T3-2 HUD «Los campeones» ~8 s y «Un noble muerto» ~14 s junto a su vela.
- [ ] T3 det: borde facetado (18-20.2); estela en cuentas y humo en manchas (9.2, 13.6); cuadrito blanco en la silla del fondo (7-13.6).
- [ ] T4-1 lámina del Trono: borde recto a la izquierda y rectángulo semitransparente (28.45) → difuminar izquierdo e inferior, raíces/orilla/niebla, bajarla al agua.
- [ ] T4-2 Rogier congelado en un pie 22.4-26.7 → de cintura arriba (sombrero y estoque), deriva y balanceo.
- [ ] T4 det: dos sombreros 26.7-27.3 (destello azul); agua como pintura; triángulo naranja en el bloque (13.6-15.8); ramitas sobre Lionel (13.6); trozos negros en manga y guarda (22.4-24.6).
- [ ] T5 det: luz azul cortada en vertical (4.8, 7.0); muralla tapa a Rogier (4.8, cámara más alta); castillo de cuento (2.6).
- [ ] T8-1 D flota → rodilla, pecho, cabeza y mano tocan, sombra de contacto pegada a la silueta.
- [ ] T8-2 charco oscuro y brillante bajo el cuerpo («sobre su propia sangre»), sin arma ni manera.
- [ ] T8-3 `d_muerto_x3.png`: borrón claro en la espalda y pedacito dorado suelto → rehacer con tela roja.
- [ ] T8 det: argolla en primer plano al final; varas detrás de Fia; sombra pareja en la capucha.

### Avance Revisión 2 (28-dic, ~16:20): TODO en código, falta VER
- Láminas nuevas con `fotos/_rev2.py` (originales en `fotos/_antes_rev2/`): `d_yace.png`, trono con bordes desvanecidos, campeones con piso azul, sombra de la capucha de Fia.
- `yace_fi` (capas_fi.js): cuerpo tumbado que toca el piso en todo su borde + sombra de contacto + charco. Portón se pliega contra el muro, sin varas ni alfombra en el cuarto de D.
- T3: relleno cálido desde cámara, HUD «Los campeones»/«Un noble muerto», velas suaves, estela y humo finos, sin la silla 4. T4: trono pegado al terreno/agua, raíces y bruma delante, agua oscura con reflejo y orilla difusa, Rogier de cintura arriba con balanceo.
- T5: ventana desde 279.12, torres altas. T5b: el hilo nace en la gracia. T8: empieza en 514.0 con la puerta entreabierta.
- `cuadros.py` ya pinta el HUD en la hoja. Cuota: 23 % total, 21.2 % a la vista. chequeo 0 ERROR, repetidos 0.

### Fila (28-dic, 19:10) · decisión de Tlacuache
- Se respeta la fila (Edson la acomodó 18:26; Radio Yermo primero). NO relanzar mientras los turnos vivan. Si la PC se suspende/apaga y un turno está muerto, relanzar por turno.py, en este orden:
  1. `cuadros.py T1_recibo --t …`, `T2_pasillo --t …`, `T7_daga --t …`, `T1b_ascua --t …` (si se perdió la lista: `--cada 1`)
  2. `cuadros.py T6_padre --cada 2.2` + `mini.py`
  3. `cuadros.py T8_porton`, `T4_salen`, `T3_velas`, `T5_velo` (`--cada 1.5`)
  4. `cuadros.py T5b_hilo --t .4 1.2 2 3.6 5.2 6.8 8.4 9.4 9.8 10.2 10.5 10.83` (hilo a la mano + gotas grandes, sin ver)
- Al salir las diez: mirarlas, corregir lo que impida y mandar la lista al director para el revisor. Sin render entero hasta su ✔.

### 28-dic ~20:00 · hojas de T1, T1b, T2, T7 y T6 miradas (cuadros de 19:43-19:46)
- T1b ✔ mía (pasa al revisor). T1: la pareja ya no choca con la cama; corregido lo que quedaba: a 20.5-21.8 una losa tapaba un tercio (cámara al centro del arco), piel y brasas quemadas en rosa.
- T2: Bendición muy lavada → fondo más oscuro y más luz; a 23.0 quedaban tres manos de Fia en el fundido → la sentada sale antes.
- T7: D flotaba (pies y espada sin apoyo) → `pisa` en `figura_fi` (sombra en el piso justo detrás de cada pie, sirve en cualquier figura) y cámara a la altura de los ojos.
- T6: rótulo encima de Lionel (le tapaba la cara), pies de la manta más bajos, la madera ya no atraviesa la cobija.
- Castillo de T5: 7 torres interiores más gruesas (13 finas parecían tubos de órgano).
- En fila: `bfmjrjku7` = T1, T2, T7, T6 otra vez.

### 28-dic 19:55 · hojas de T8, T4, T3, T5 y T5b miradas (cuadros de 19:47-19:50)
- T5 ✔ y T5b ✔ mías (pasan al revisor).
- T8 salió NEGRA: `velas=.42` (número suelto) lo toma el conversor como un TIEMPO global y quedó en -513. OJO: `t0, t1, vela, velas, pasadas, tajos` y `tX…` siempre se restan; un valor fijo va como claves `[[t, v]]`. Corregido; falta verla.
- T4: trono, agua y Rogier bien; quedaba el doble sombrero a 26.9 → el cambio pasa ahora en 2 cuadros dentro del destello. T3: las velas ya no son negras, pero se veían grises → relleno más cálido.
- En fila: `bfmjrjku7` (T1, T2, T7, T6), `bpt60fo8p` (T8, T4, T3) y `mini.py` (castillo nuevo).

## Revisión 3 (28-dic ~20:00; hojas 19:45-19:50): T1b ✔ · T5 ✘ · T5b ✘   ([ ] pendiente · [x] corregido y visto)
- [ ] T1b ✔ → retoques (brasa ~1/3 menos luz al tocar el mapa, 2.3/2.8; letrero un poco más arriba 5.5-7.0 sin tapar el listón) → 4 cuadros 2.3 2.8 3.1 6.0 → si bien, RENDER ENTERO por turno.py; medir min por s de toma y total de las diez. Confirmar que lo de las 19:51 no le cambió nada.
- [ ] T5 IMPIDE: Rogier metido en la muralla del fondo 4.8-5.7 → al centro del puente, dos pies sobre la señal (achicar o ensanchar). Cuadros 4.6 4.8 5.3 5.7.
- [ ] T5 det: señal con menos radio; luz de frente a Rogier y cámara más cerca; letrero a un lado de la torre mayor; cono liso → teja o remate roto.
- [ ] T5b IMPIDE: 6.8-10.83 Fia sentada en el aire (espejo) → cadera apoyada, falda por fuera, sombra de contacto, sábana hundida, hilo a la mano; mirar 3.6-6.8 desde arriba.
- [ ] T5b det: gotas ×2-3 y menos, una junto a la mano en 9.5; el hilo llega más tarde (3.6-5.2); libros fuera o con lomo y hojas; punta del poste fuera de cuadro; bruma en el vacío azul; hilo por la puerta y no el muro (2.0-3.6); sin tirón de láminas 5.2-6.8. Esquina superior izquierda LIBRE en 0.2-1.9 (retrato 2D de Rogier).
- [ ] Misma lección (figura apoyada, nada dentro de un muro) en T1, T2, T4, T6, T7, T8. Avisar por tandas, hoja a hoja.
- 20:05 · TODO lo de la Revisión 3 en código (`_medir/ed9.py`), falta VER: T1b luz de la brasa por claves + letrero; T5 puente con pretil bajo (.13), torres del puente .27, Rogier .95 en [.3560,.7240], señal .21, remate roto por hiladas; T5b Fia SIN espejo (el asiento de la foto queda a la derecha: solo vale con cámara desde el oeste/norte), `asiento` (sombra en el colchón), colchón hundido, sin libros, `bruma_fi`, techo del pasillo se quita con `techo=0` (el hilo se ve cruzar la puerta), gotas grandes solo en el último 12 % (`gotaDesde`, `cae`, `tGota`).
- Lo de las 19:51 en capas_fi.js fue solo el color de dos luces de `rito_fi` (T3); en tomas.py, líneas de T4 y T8. T1b no usa nada de eso.
- 20:10 · hojas de T1, T2, T7, T6 (20:03) miradas. T1 ✔ mía (pasa al revisor). T2: la Bendición salía NEGRA (el `fondo` se pintaba encima: ya va detrás). T7/T6/T8/T5: la mancha genérica bajo la figura caía delante de los pies y hacía flotar → `mancha=0` y `pisa` bajo cada pie; letrero de la daga más lejos. Se repiten T2, T7 y T6.
- 20:10 · T3 ✔ mía (velas crema). T8 ya se ve: D apoya y el charco asoma; falta el costado derecho de D (se estiraba en vertical → `finDer`) y que Fia no pierda la cabeza a 6-8 s. T4: el relevo de Rogier ya sin solape (un cuadro). Se repiten T8 y el tramo 26.6-27.2 de T4.

## Retoques de T1 (revisor ✔, 28-dic ~20:15). Tras verlos: T1 a calidad final por turno.py SIN volver al revisor, salvo cambio de composición o cámara
- [ ] 1. 24.4-26.1: las CINCO brasas se tienen que poder contar: mesa más oscura en ese tramo, brasas más grandes, otro tono, halo que se queda.  → hecho en código
- [ ] 2. 0.4-12.4: mano de abajo de Fia en `fia_abrazo_x3b.png` acaba en punta dentada → pliegue de la capa encima (o dedos si quedan bien). Vale también para T2.  → hecho en código
- [ ] 3. 10.0-12.8: luz de la brasa a la mitad hasta 12.47.  → hecho en código
- [ ] 4. 14.5-21.8: más luz sobre Fia y la cama, fondo frío igual; se le ve la cara en un celular.  → hecho en código
- [ ] Si sale rápido: vaina marrón fuera, libros con lomo y hojas o fuera, cantos amarillos de la puerta más apagados, chimenea solo brasas tenues.  → hecho en código (el amarillo de la puerta era la luz de la gracia; vaina fuera, pila de libros fuera)
- [ ] Cuadros 1 5.2 10.5 12 12.6 13 13.4 16 19 21.5 24.4 25.2 26 → si bien, render entero.
- T5b: si mi asiento no convence, copiar el de T1 (sin espejo, u .6045, v .51139).
- 20:12 · T1b: 4 cuadros mirados (2.3 2.8 3.1 6.0) ✔; brasa aún más baja al tocar (34→24) y **T1b A RENDER ENTERO** (`renderiza.py T1b_ascua`, en turno). T5: Rogier de pie en el puente, los dos pies en la señal ✔; el punto del letrero quedaba en el aire → bajado a la esquina de la muralla.
- 20:20 · T5b vista: Fia apoyada en la cama, hilo hasta la mano, gotas grandes y una junto a la mano (9.5-10.2) ✔; el hilo cruza por el pasillo y la puerta ✔. Solo la cámara rozaba el muro a los 6 s: ahora baja por dentro del cuarto. Repetir 4.6-7.4 de T5b y T5 1.6-3.8.

## Retoques de T3 (revisor ✔, hoja 20:06). OBLIGATORIOS antes del render; la hoja VUELVE al revisor solo por 22-34
- [ ] 1. 24.0-31.2 algo atado a la voz: las mechas sueltan su último humo una por una; al decir «dos cosas» dos huecos se encienden junto al cirio y se llenan con «un muerto» (32.0) y «campeones» (33.1), con rótulos.
- [ ] 2. 13.5-14.6 «Un noble muerto» al lado IZQUIERDO del cirio; 8.4-9.2 «Los campeones» sobre la fila, sin pisar la vela del frente.
- [ ] 3. 22.4-29.0 velas chicas chocolate con charco crema → luz de frente hasta que sean del mismo material.
- [ ] 4. Estela (9.2 13.6 17.0) y humo: más partículas, más chicas y encimadas. Llamas de punta afilada y difusa (0.4-9.2).
- [ ] Si sale rápido: mecha y borde del cirio sin rosa neón (19-21, 33); borde del medallón suavizado; hombro del cirio redondeado.
- [ ] Cuadros 5 8.2 9.2 13.8 17 20 22 24 26 28 30 32.2 33.4. No soltar el turno de T1b.
- 20:25 · T2 ✔ mía · T7 ✔ mía · T8 ✔ mía (hojas 20:10-20:12). T6: la sombra a contraluz nacía separada de los pies → `sombraPie` (la proyecta una copia que arranca en cada pie); se repite. T4: queda un cuadro (26.87) con los dos Rogier → el relevo cae justo entre dos cuadros; se repite. T1: retoques vistos ✔ (cara con luz, brasa menos fuerte, mano tapada); dos de las cinco brasas quedaban tras las armas → en abanico del lado de la cámara; se mira 24.4-26 y a render.
- T3: huecos + últimos humos + letreros + estela/llamas finas escritos (`rito_fi`: huecos, tHumo, tAbre); en fila `br30277v8`.
- 20:16 · T1b entera FALLÓ al arrancar: una prueba mía reescribía los JSON justo entonces. Arreglado: `renderiza.py` genera sus JSON definitivos aparte (`tomas_def/`) y `tomas.py` guarda atómico. Relanzada con un solo mando: `renderiza.py T1b_ascua` (ya no hace falta correr tomas.py antes).
- 20:18 · T5 ✔ mía y T5b ✔ mía (hojas 20:16): letrero en la muralla, cámara por dentro del cuarto. Al revisor.
- 20:21 · T3/T6 fallaron por una función mal llamada en `rito_fi` (lienzo); corregida y repetidas.

## Revisión 3, cuarta tanda (28-dic ~20:23): T2 ✔ · T5b ✔ · T7 ✔ · T8 ✔ · T5 ✘
UNA pasada de retoques en las ✔, cuadros de lo tocado, los miro yo y a render entero sin volver al revisor (salvo cambio de composición o cámara a fondo). Fila: T1b entera → las listas → el resto. Tras cambiar un .js: chequeo.py + sintaxis.
- [ ] **T5 ✘** torres perdidas: comentario `//` a media línea en escenarios_fi.js ~232 anula el TT.forEach. Buscar otros iguales en los dos .js. Torres sin tapar a Rogier (4.6-5.7) ni el letrero. Destello en la señal al brotar (4.6-4.8). Hoja → revisor.
- [ ] T2: la luz cambia en «vulgar» y en «sagrado»; fundido 22.7-23.4 acabado antes de 23.0 con la capa llenando el cuadro; si es rápido: 21.8-22.4 sin cortar la cabeza y bulto de sábana de 6.5-7.6.
- [ ] T5b: hilo delgado desde 5.2; gotas más chicas, alargadas y a destiempo.
- [ ] T7: 0.4-2.5 daga dentro de los dedos y con sombra; 34.5-38.8 separada de la cintura de D, halo tenue, avanza hacia él; canto suavizado 22.8-24.4.
- [ ] T8: 7.0-8.4 charco legible en un celular (rojo más vivo, borde húmedo, sin exagerar); 8.0-13.8 acercamiento lento a Fia en «tranquila, está Fia»; sombra de ojos que siga la capucha; falda separada de los pies de D.
- 20:35 · T1 ✔ (cinco brasas se cuentan 24.4-26): a render definitivo tras T3/T6. T4: 26.87 aún mezcla dos Rogier porque el obturador va centrado en el cuadro → relevo a MEDIO cuadro.
- 20:28 · Retoques de la cuarta tanda ESCRITOS (ed20.py) en T2, T5, T5b, T7, T8 y el relevo de T4; cuadros en cola. T1b ENTERA ✔ `final/T1b_ascua.mp4` (258 cuadros: 3D 70 s + HUD 36 s = 12 s de máquina por segundo de mapa). T1 definitiva en cola. Hojas nuevas de T3 y T6 miradas ✔ mías → revisor (T3 solo 22-34).
  Láminas nuevas: fotos/fia_dedos.png, fotos/fia_sombra_daga.png; fia_pie.png con la sombra de ojos en arco (original en _antes_rev3/).

## Quinta tanda (28-dic ~20:30): T3 ✔ · T4 ✔ · T6 ✔ (hojas 20:19-20:24) · T1b FINAL ✔ (mirada por Tlacuache). Solo falta el ✔ de T5 con torres.
UNA pasada, cuadros de lo tocado, los miro yo y a render entero, cada una en cuanto esté lista. Cada final: duración exacta, 1920x1080 a 30, sin negros al inicio/final, `_sfx.json`; avisar con minutos.
- [ ] T4: agua que se lea como agua (reflejo + borde claro en la orilla, sin rayas moradas) 9.2-15.8; pies del campeón de la izquierda difuminados; relevo 26.866/26.867 en el mismo instante, sin cuadro vacío; bajar verdes de neón (7.0, 20.6, 28.4).
- [ ] T6: ala del sombrero de Lionel (lionel_pie2.png) y pedacito suelto del pie; vestido con fundido .4 s (26.44); luz o gesto en «él sería su padre» (4.3-9.6); barrido de luz en «uniforme de su oficio» (28-33.7); corpiño entero 29-33.4; abanico naranja de 11.4 fuera.
- [ ] T3: humo 26-28 en hilos continuos; «Un muerto» a la izquierda de su hueco (32.2-34.7); aro sin cuadritos blancos.
- 20:36 · Retoques de la quinta tanda ESCRITOS (ed21.py): fosa+reflejo del agua en raigambre, figura_fi.reflejo, humo, aro, vestido, luz de «padre» y «uniforme», cámara de T6 fuera del candelabro (el abanico naranja era la pata del candelabro cortada por la cámara). Cuadros en cola.
- 20:31 · **T1 FINAL ✔** final/T1_recibo.mp4 (786 cuadros = 26,2 s; 6,2 min: 3D 263 s + HUD 108 s = 14 s por segundo). Total de las diez ≈ 1 h. Comprobar cada final con entrega.py.
- 20:35 · T2, T5b, T7 y T8: retoques vistos y buenos. T2 y T7 encolados a render (bmdfx3s37); T8 y T5b detrás. T8: borde del charco más suave (ed22.py). T5: torres de vuelta; letrero pasado a la DERECHA de la torre (la tapaba); hoja rehecha, falta el ✔ del revisor.
- 20:37 · T6: retoques vistos y buenos → render encolado. T4: la luz azul se cortaba en recta contra el agua y el agua seguía parda → aura que se desvanece en la orilla + mancha de luz sobre el agua + reflejo frío (ed23.py); campeon3 con pies difuminados. T3: humo en hilo delgado (ed23.py). T5: quitado el destello de Margit (lo tapaba el clip y contaba como repetido). Cuadros de T4 y T3 en cola.
- 20:42 · T5 ✔ del revisor (las diez aprobadas). ed24.py: ventanas del puente apagadas y corte del torso de Rogier deshecho en grano. T5 encolada: 4 cuadros + render. Al quedar buenas T3 y T4 se CIERRAN los .js: solo renders. Al final: entrega.py a las diez, chequeo, repetidos y tabla.
- 20:55 · FINALES T2_pasillo (217+119 s = 5,6 min) y T7_daga (361+193 s = 9,2 min): entrega.py bien, hojas miradas. T2 lleva un corte dentro de la tela oscura en 22.67 (a propósito). Sfx recalculados: sin cambios.
- 20:59 · FINALES T8_porton (104+58 s = 2,7 min) y T5b_hilo (85+43 s = 2,1 min): bien, hojas miradas. Van 6 de 10: T1 T1b T2 T5b T7 T8. Faltan T6 y T5 (en fila) y T4, T3 (cuadros en fila).
- 21:08 · T6: el 3D salió bien (320 s, render/T6_padre.mp4) pero el HUD falló: el rótulo de zona venía con «nombre» y hud.py leía «texto». Arreglado (ed25/ed26): placa negra legible, dura 5 s y se va; Lionel con fijo=True (si no, el letrero se iba a su cara). SOLO falta repetir hud.py de T6, no el 3D. T4 y T3: cuadros vistos y BUENOS → .js CERRADOS, solo renders. chequeo 0 ERROR, repetidos 0.
- 21:10 · Tlacuache: los rótulos de lugar de T4 y T6 se QUEDAN. En T6 él pone 2D abajo al centro en ~368-372 y ~400-409,6: nada mío ahí (Lionel va arriba 366,4-373,2; Vestido 390,5-397,0). Al salir T3 T4 T5 T6 → tabla final.
- 21:12 · FINAL T5_velo (86+91 s = 3 min): bien, hoja mirada. _mini/velo_levantado.jpg rehecho CON torres. Van 7 de 10; en fila bd1gw4zgv: HUD de T6, renders T4 y T3.
- 21:36 · FINALES T6, T4, T3 (21:15, 21:25, 21:32). T3: «Los campeones» se había bajado encima de una llama → fijo=True y se repite SOLO su HUD. Después, tabla final.
- 21:42 · T3 con el letrero arriba: comprobada. LAS DIEZ ENTREGADAS (final/ + render/*_sfx.json). Nada en la fila. chequeo 0 ERROR, repetidos 0, cuota 23 % (21,2 % a la vista).

## Kit de escenarios, 29-dic (Ajolote)
- Capturas de Edson localizadas por correlación: Fia = `T2_pasillo` 17,100 s (r .997) · Lionel = `T6_padre` 8,967 s (r .986). Los «antes» salen de `final/*.mp4`: no hace falta renderizarlos. Quedan en `videos/_kit_atlas3d/ajolote/2026-12-29_runa_escenarios/antes_{fia,lionel}.png`.
- DECISIÓN: escenario modelado en Blender 4.2 con piezas densas (telas simuladas, sillares con relieve), luz horneada en Cycles por GRUPO (chimenea, cada candelabro, ambiente frío…) y three.js suma los grupos con las claves de siempre (`fuego`, `velas`, `frio`, `apaga`…). Mismas coordenadas que `escenarios_fi.js`, así cámaras y capas de las tomas no cambian.
- Archivos: código en `nucleo/atlas3d/runa/`; texturas, GLB y luz horneada en `videos/_kit_atlas3d/runa/`.
- (17:30) TERCERA captura de Edson: Fia de pie junto a D = `T8_porton` 12,367 s → `antes_d.png`. Vara: el cuarto al nivel de los personajes y del propio juego.
- Tubería: `texturas_runa.py` → `escenas_runa.py <escena>` (geometría) → `hornear.py <escena>` (Blender, por turno; 31-40 s por grupo de luz) → módulo `escenario_runa.js` (capas `mesa_redonda_er`, `iglesia_er`, `figura_er`, `sangre_er`). `previa.py` = vista rápida por CPU sin turno. `lote.py` = varios pasos en un solo turno.
- `atlas/tomas_v2.py` convierte `tomas/*.json` en `tomas_v2/*.json` (mismas cámaras, anclas y tiempos; solo cambian las capas de escenario). Escenas armadas: alcoba, cuarto_d, iglesia, salon, armas, sillon, porton. Tras rearmar una escena hay que volver a hornearla.
- (17:55) Las texturas de piedra se rehicieron mirando las capturas del juego (mortero claro, revoco; nunca junta negra). Salón, armas, sillones y portón armados. Ojo: un `filter: blur` por trazo en el lienzo del cielo se comió 24 GB; ya va una sola vez por capa.
- **18:15 (Ajolote).** Iglesia vista con malla (T6 1, 8,97, 25 y 40 s: funciona); patio rehecho (tejado, cielo con el Árbol, sin fugas de sol). Libros con nervios y tejuelo dorado. **Pedido de Edson 18:08, «métele SSAO para que se vean mejor las orillas»:** oclusión HORNEADA en Cycles a dos escalas (13 y 75 cm) en `luz_ao.jpg` de cada escena (`hornear.py`, paso `ao`; `lote.py hornear:<esc>:ao` = solo ella) + SSAO del módulo final `ao .70, aoRadio .12` para personajes y sillas; `ambientacion.ao` = 0 (era el ancho y débil). Opción `ao: [contacto, ancha]` en `mesa_redonda_er`/`iglesia_er` ([0,0] = apagada). Falta: hojas antes/después, crítico aparte, luego renders de `final_v2/`.

- **29-dic 19:30 (Ajolote):** primera vuelta del crítico a ciegas: los tres «después» ganan por mucho (3 → 6.5, 3 → 6, 3 → 7) pero pidió arreglar vasijas rotas, manta contra el poste, losa aserrada en el arco, sangre plana y sombras muy negras. TODO arreglado y rehorneado (alcoba, cuarto_d, iglesia); opción nueva `ambiente`. Falta su segunda vuelta. T8 completo con el kit: 209 s de 3D para 421 cuadros.
- **Para hacer las tomas:** `python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/entrega_v2.py T2_pasillo T8_porton …"` → `final_v2/` (3D + rótulos + sonido + comprobación contra la vieja). Antes, el ✔ del revisor en cada una.
- **29-dic 20:05 (Ajolote):** segunda vuelta del crítico (otro Opus, a ciegas): ganan los tres «después» (3→7, 4→8, 3→7.5). Marcó y quedó arreglado y rehorneado: sábana contra el poste de la cama (alcoba), vela superior suelta del candelabro (iglesia) y pierna de Lionel translúcida en el PRIMER cuadro que se pinta (`escenario_runa.js`, `pisar`: ahora se vuelve a apoyar tras cada salto de cámara). Sombra del cuerpo de D .75. Comparativos en `videos/_kit_atlas3d/ajolote/2026-12-29_runa_escenarios/` (hoja_antes_despues, contra_el_juego, oclusion_*, sin_parpadeo_iglesia). Oclusión final: horneada `aoK` [2.0, .5] en la Mesa Redonda y [2.5, .5] en la iglesia; módulo final `ao .90, aoRadio .15`. SIGUE: respuesta de Edson → vista de cuatro lados → revisor por toma → `entrega_v2.py` (orden T2, T1, T6, T8, T7, T3, T5b; ~62 min de máquina). Corte mié 30 a las 17:00.

**29-dic 21:05 (hito).** Revisor aparte por toma (Opus, sin contexto, `docs/revisor_atlas.md`): revisión pre-render ✔ T2 · ✔ T8 · ✔ T1 · ✔ T7; T6 ✗ dos veces (1.ª: puños sueltos del vestido y almohadas en el aire; 2.ª: la cabeza del difunto era una bola) → corregido, falta la 3.ª mirada; T3 y T5b por revisar.
- Arreglado tras las revisiones: almohadas y cojines asentados; mortero = una tira por junta (la caja entera horneaba negro); escalón de piedra en el portón; papeles menos blancos, piedritas menores; `fotos/vestido_limpio.png` (sin puños ni sombra pintada); la manta de Lionel tapa la cabeza y la sábana nunca asoma por encima; sin biombo tras la cabecera; mecha con brasa solo en la punta; la sombra del asiento ya no pisa al personaje; `vacio_er` = mar de bruma bajo la maqueta de T5b.
- Orden de render formado: T2, T1, (hojas T6 y T5b), T8, T7. Retomar: `python nucleo/atlas3d/turno.py --yo er_fia_atrocidades "python -X utf8 videos/er_fia_atrocidades/atlas/entrega_v2.py <toma>"`; está hecha si `final_v2/<toma>.mp4` es posterior a las 20:58 del 29-dic.

**29-dic 21:25 (hito).** ENTREGADAS en `final_v2/`: T2 (873 cuadros, temblor 1,38 contra 1,37 de la vieja) y T1 (786, 1,60 contra 1,69), iguales en cuadros y anclas. Revisión pre-render ✔ T3 y ✔ T6 (a la 3.ª). En la fila: T8, T7, T3, T6. Falta la revisión de T5b.

**29-dic 21:45 (hito).** ENTREGADA T7 (1445 cuadros, anclas 0,0). T8 quedó escrita en `final_v2/` pero SE REPITE: al cruzar el portón (4,8-5,5 s) salían parches blancos en las jambas (la cara del arco de `cuarto_d` coincidía con la del salón); arco ensanchado a 2,06 × 3,08 y `cuarto_d` rearmado. Falta ver `previews/_camara_v2/T8_cruce` y volver a pasar `entrega_v2.py T8_porton`.

**29-dic 22:12 (hito).** ENTREGADAS T3 (1046) y T6 (1396), iguales en cuadros y anclas. T5b ✔ del revisor y renderizando. T3 sirve como está; se prueba una cera más clara (`previews/_camara_v2/T3_cera`) y solo se repite si gana.

**29-dic 22:35 (hito).** ENTREGADA T5b (328). Revisión pre-render ✔ T8 (arco de `cuarto_d` ensanchado y hojas con tope a 82°) y ✔ T3 (cera marfil, escurridos fundidos): las dos se están repitiendo; si no llegan, las de `final_v2/` son: T3 = versión de cera naranja, válida; T8 = versión con parches blancos a los 4,8-5,5 s, NO usarla (tomar la vieja).

**29-dic 22:42.** T8 con parches → `final_v2/_rechazadas/T8_porton_parches.mp4` (NO integrar). Copia de la T3 de cera naranja en `final_v2/_anterior/` hasta comprobar la nueva. Origen de los parches: el arco del salón y el de `cuarto_d` medían lo mismo (1,90 × 3,00) y sus jambas ocupaban el mismo plano; dos caras coincidentes, una con la luz horneada fría de `cuarto_d` y otra con la cálida del salón, se peleaban píxel a píxel. Además las hojas giraban 169° y se metían en la piedra. Arreglo: arco de `cuarto_d` a 2,06 × 3,08 y tope de 82° en las hojas.

**30-dic 09:50 · CERRADO.** Las siete en `final_v2/` con ✔ y mismos cuadros que la vieja: T1 786 · T2 873 · T3 1046 · T5b 328 · T6 1396 · T7 1445 · T8 421. La T8 se hizo tres veces: parches blancos (dos arcos en el mismo plano) → argolla asomada en la orilla de 6,5 a 13 s (hojas frenadas a 82°) → buena (frenan mientras cruza la cámara y se abren del todo al final). Los dos fallos solo se vieron en el mp4 completo, no en los cuadros sueltos. T3 repetida con cera marfil. Avisada la sesión de Runa.
