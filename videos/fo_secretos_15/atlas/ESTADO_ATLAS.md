# ESTADO_ATLAS · fo_secretos_15 (Gavilán, 24-dic-2026)
- ✔ Inventario: coordenadas del .esm, trajes y clips de cada PNJ (`npc.py`, `interior.py`). Refs en `bethesda_crudo/fo/*_wl.json`.
- ✔ `pueblos.py terreno`: 10 relieves en `diorama/` a dos escalas (zona y persona, k .004).
- ✔ Extracción (`_extraer.py`): `personas.py` (personajes ANIMADOS `vivo_*.glb`), `sacar_modelos.py`, `pueblos.py ciudad` (`sec_*.glb`). Registro: `_extraer.log`.
- ✔ `tomas.py` T1-T6 (se edita por piezas `_t*.txt` y se ensambla con `python _arma.py`; luego `python -X utf8 tomas.py`). Con tiempos provisionales: 202.8 s = 23.7 %, ~23.4 % a la vista; `repetidos` 0 ERROR; `chequeo` solo faltan los GLB. Al llegar `timeline.json`: volver a correr y `bash _chq.sh`.
- ✔ HUD: 14 piezas nuevas (`previews/_camara/hud_piezas.jpg`). ✔ Sonidos: `sonidos.py` → `sonidos/at_*.mp3` + `tomas/_sonidos.json` (del BSA de New Vegas; volver a correr con el timeline real).
- ✔ 1.ª tanda de cuadros mirada (24-dic tarde) y T1-T6 corregidas en código. Visor sin GPU: `python -X utf8 _cpu.py T5 --t 3 4 5` (tiempos locales; sin luces ni 2D). `bash _v.sh` = ensamblar + chequeo.
- ◐ 2.ª tanda de cuadros EN LA FILA (`_segunda.log`, acaba en LISTO): saca `ficha_platino`, `lucky38_torre` y `vivo_drifter` (clip `sentado`) y pinta T1-T6. Mirar `previews/_camara/T*_hud_N.jpg`.
- Sigue: mirar esas hojas (luces, chorro de fuego T2, Drifter sentado, torre, sombra del Forastero, cohete), corregir, repetir → con `timeline.json`: `tomas.py`, `sonidos.py`, `_chq.sh`, `cuota.py` → informe. NO renderizar sin el ✔ del revisor.
## Decisiones
- Las tomas se cuentan con ACTORES a escala real del sitio, no con objetos girando sobre el mapa (así no repite fo_armas_nunca).
- No hay flamenco en el juego: las 4 prohibiciones van como sellos 2D del Pip-Boy.
- Núcleo tocado (aditivo): `atlas.js` acepta `yAbs` (altura absoluta de un modelo aunque camine).
- Mejoras AAA: SÍ (prueba con/sin en `previews/_camara/T4_aaa_compara.jpg`).
- `_parcha_drifter.py`: el cartel del Drifter es el de Sunset Sarsaparilla (textura alterna del .esm). `_parcha_lone.py`: las pintadas reales («Everyone is gone», «I am all alone», «Let it all end») van en la pared de ADENTRO; la exportación las dejaba afuera. Si se regeneran esos GLB, volver a correrlos.
- T1: ocultas las láminas de la cerca (`stripwall`) que tapaban la fachada. T6: ocultos toldos y puesto de control de la presa.

## 24-dic, 18:30 · 3.ª tanda
- Tiempos REALES de voz: `_tl_prov.py` ya lee `voz/palabras.json` (solo faltan las frases regrabadas, estimadas). T1-T6 reajustadas: 0 huecos > 6 s, 3D grande ≤ 14 s.
- 2.ª tanda mirada entera. Corregido: años de T1 (2020/2022/2023, fechas de los correos de H&H), fajos más grandes; T2: Chance agarra el cañón (`vivo_chance_manos`), llama con partículas (`lanzallamas` en `capas_s15.js`), cazador fuera de la lente; T3: se ve al dueño solo en «completamente solo»; T4: V.A.T.S. se apaga al salir el Forastero; T5: rancho sin cerro pelón, poste fuera de la tumba; T6: menos oscuro, explosión de fuego, RNC visible.
- En la fila: `_tercera.py` (saca `vivo_chance_manos` + cuadros T1-T6) → `_tercera.log`. Sigue: mirarla; con `timeline.json` → `tomas.py`, `sonidos.py`, `_chq.sh`, `cuota.py`.

## 24-dic 19:26 · 3.ª tanda mirada → 4.ª en la fila
- La capa `lanzallamas` no salía (la clave `abre` se convertía como si fuera un tiempo) → ahora `cono` (T2 y T6).
- «Curvas de nivel» en la arena (altura de 8 bits + sol raso) → `diorama/*_alt16.png` (`_alt16.py`) y opción ADITIVA `alturaFina` en `nucleo/atlas3d/atlas.js` (capaDiorama).
- T3: pintadas enteras y de un color (`_parcha_lone2.py`; correr después de `_parcha_lone.py` si se regenera el GLB). T5: cinco velas que se prenden una a una. T6: luz sobre la RNC y la Legión. T4: «Su padre» se va con la sombra.
- `chequeo.py` 0 ERROR · `repetidos.py` 0 ERROR. Falta: mirar la 4.ª tanda (`_cuarta.log`) y recalcular con `timeline.json`.

## 24-dic 22:45 · redirección «A» (Tlacuache) + 4.ª tanda mirada → 5.ª EN LA FILA (`_quinta.log`, acaba en LISTO)
- **DECISIÓN DE TLACUACHE (24-dic noche): opción A.** Se cumple el tope de 8 % de 3D grande sin tocar el umbral ni etiquetar relieve como otra cosa; total ≤ 76 s; a ras SOLO el momento fuerte de cada toma (T1 herencia/Lucky 38, T2 Chance y el lanzallamas, T3 dueño y pintadas, T4 el Forastero, T5 tumba y velas, T6 cohete en la presa); lo demás baja al mapa plano con el modelo apoyado, sombra, etiqueta y algo cada ≤ 6 s.
- Queda: T1 9.9 · T2 12.7 · T3 10.0 · T4 15.6 (la sombra del padre 4.9 + V.A.T.S.) · T5 12.0 · T6 12.9 = **73.1 s = 7.3 %** (medido por `chequeo.py`).
- `EN_MAPA` = sitio real de pie sobre el mapa plano, con el suelo REAL del juego a ras (`tierra_s15` en `capas_s15.js`; texturas de `Fallout - Textures2.bsa` en `texturas/`, `_suelos.py`). `_pin2.py`: esos mismos suelos en los relieves. `_aplana.py`: `sec_*_llano.glb`.
- 4.ª tanda mirada, corregido: velo verde y carreteras bajo el campamento; sin llamas en la fogata y las velas (→ `llama_s15` + candeleros del juego); poste, andamio y roca delante de la tumba (T5); la choza se iba antes que los personajes; Helios Uno: la pelea estaba DENTRO del edificio → frente sur (T6); 2.º disparo del Forastero en el hueco tras «ti».
- Sigue: mirar la 5.ª tanda → hojas al revisor. NO renderizar sin el ✔ de Tlacuache.
- Tiempos (globales, s): T1 36.5→75.2 · T2 117.1→163.1 · T3 172.1→194.3 · T4 242.1→292.9 · T5 308.9→359.2 · T6 387.2→418.0. Cuota (`cuota.py`): 239 s = **24 %**, **23.5 %** a la vista, nada tras el 70 %.

### Sonidos medidos uno por uno contra la voz real (`sonidos.py` + `_mide_sonidos.py`; simulan `mezcla.py`)
Cada disparo es su propio mp3 (`sonidos/at_NN_*.mp3`), ya agachado bajo la palabra que pisa y entero en los huecos. «margen» = dB de la voz por encima del sonido en la palabra PEOR (300-4000 Hz). El guion todavía no trae `MEZCLA`: si se pone `fx_bajo_voz=(9, 140)` (regla del canal), volver a correr `sonidos.py` (él descuenta esos 9 dB).

| # | sonido | entra (s) | pico dB (voz ≈ -13.5) | margen peor | en |
|---|---|---|---|---|---|
| 0 | billetes | 48.67 | -21.2 | 18.1 | robó (p15_1) |
| 1 | luz_off | 50.35 | -30.0 | 8.4 | herencia. (p15_1) |
| 2 | tabla_1 | 54.32 | -26.4 | 6.1 | los (p15_2) |
| 3 | tabla_2 | 55.23 | -28.2 | 8.9 | baños, (p15_2) |
| 4 | torreta | 56.95 | -21.1 | 7.0 | y (p15_2) |
| 5 | menu | 62.77 | -27.7 | 6.8 | gen (p15_2) |
| 6 | marca | 66.39 | -32.2 | 5.0 | los (p15_3) |
| 7 | marca | 68.05 | -27.7 | 5.8 | con (p15_3) |
| 8 | marca | 69.15 | -34.7 | 12.7 | carpinteros, (p15_3) |
| 9 | marca | 70.51 | -33.9 | 14.4 | extraterrestres, (p15_3) |
| 10 | laser | 70.95 | -25.2 | 12.3 | extraterrestres, (p15_3) |
| 11 | cae | 71.54 | -21.6 | 8.5 | o (p15_3) |
| 12 | marca | 72.07 | -29.7 | 5.2 | con (p15_3) |
| 13 | rifle_1 | 127.21 | -23.5 | 11.5 | Bitter (p14_2) |
| 14 | rifle_2 | 127.38 | -22.6 | 10.0 | Springs. (p14_2) |
| 15 | rifle_2 | 127.72 | -27.0 | 16.9 | Su (p14_2) |
| 16 | flama | 138.61 | -21.4 | 9.6 | Chance (p14_3) |
| 17 | metal | 141.93 | -24.2 | 7.6 | las (p14_3) |
| 18 | jeringa | 148.38 | -20.6 | 14.8 | mano (p14_3) |
| 19 | pala | 152.76 | -24.4 | 8.0 | pala, (p14_4) |
| 20 | cazadores | 154.41 | -35.0 | 10.6 | a (p14_4) |
| 21 | cazadores | 155.21 | -28.2 | 9.9 | que (p14_4) |
| 22 | pala | 157.36 | -26.7 | 8.7 | su (p14_4) |
| 23 | estatica | 177.02 | -24.1 | 6.8 | y (p13_1) |
| 24 | metal | 181.24 | -24.2 | 7.9 | adentro (p13_1) |
| 25 | botellas | 183.52 | -31.0 | 11.7 | botellas (p13_1) |
| 26 | viento | 186.07 | -29.1 | 6.1 | Que (p13_2) |
| 27 | luz_off | 192.99 | -30.1 | 10.1 | termine. (p13_2) |
| 28 | viento | 242.54 | -28.0 | 7.5 | hay (p12_1) |
| 29 | forastero | 259.18 | -23.9 | 6.1 | a (p12_2) |
| 30 | magnum | 274.66 | -21.7 | 5.4 | vida (p12_3) |
| 31 | vats | 285.06 | -23.5 | 7.0 | en (p12_4) |
| 32 | vats_sel | 285.48 | -24.8 | 12.1 | V.A.T.S., (p12_4) |
| 33 | magnum | 289.25 | -23.9 | 8.8 | matara (p12_4) |
| 34 | magnum | 290.10 | -25.1 | 10.2 | No (p12_4) |
| 35 | metal | 312.70 | -25.1 | 8.0 | con (p11_1) |
| 36 | billetes | 314.65 | -27.4 | 10.8 | saqueas, (p11_1) |
| 37 | ficha | 324.65 | -28.4 | 7.5 | el (p11_2) |
| 38 | ficha | 326.88 | -29.9 | 10.2 | tocó (p11_2) |
| 39 | menu | 336.21 | -26.5 | 9.5 | dice (p11_3) |
| 40 | tumba | 344.46 | -24.2 | 4.9 | y (p11_4) |
| 41 | luz_off | 352.50 | -26.3 | 14.9 | cortaron (p11_4) |
| 42 | viento | 387.13 | -26.5 | 7.3 | Mojave. (p10_3) |
| 43 | rifle_1 | 395.59 | -23.3 | 13.1 | fantasmas (p10_3) |
| 44 | rifle_2 | 396.31 | -24.6 | 6.8 | que (p10_3) |
| 45 | rifle_1 | 397.03 | -25.5 | 8.0 | hacen (p10_3) |
| 46 | paneles | 398.74 | -25.3 | 7.8 | y (p10_3) |
| 47 | turbina | 399.50 | -23.1 | 10.7 | Uno. (p10_3) |
| 48 | despegue | 402.95 | -21.5 | 10.4 | un (p10_4) |
| 49 | bomba | 405.55 | -17.6 | 10.2 | presa (p10_4) |

## 25-dic 09:25 · 5.ª tanda mirada, arreglos aplicados, 6.ª en la fila
- **5.ª tanda:** T1-T5 completas; T6 la mató `turno.py` por memoria (22.9 GB). Causa probable: `tierra_s15` filtraba 456 piezas de textura una por una; ahora filtra una sola y la repite.
- **Arreglos (`_c28.py`…`_c32.py`, no volver a correr; respaldo `_resp_25dic/`):** relieve sin manchas verdes (`pinturaK` a 1) · suelo `tierra_s15` detrás de lo translúcido · T1 fajos que se apilan junto a Anthony y cámara que baja a ellos · T2 chorro más fino y denso, llamas `llama_s15`, etiqueta de Bitter Springs más corta, jeringa mayor · T4 sombra del padre = capa nueva `sombra_s15` con la silueta real del Forastero (`_silueta.py` → `texturas/sombra_forastero.png`), Casino The Tops dentro de cuadro, salida de la Mágnum · T5 la choza crece desde el rancho, velas encendidas.
- **Chequeos:** `chequeo.py` 0 ERROR (207 AVISO) · `repetidos.py` 0 · cuota 24 % / 23.4 % a la vista · 3D grande 73.1 s = 7.3 %.
- **En la fila:** `_tercera.py T6 T1 T2 T4 T5 T3` → `_sexta.log`. Sigue: mirar las seis hojas y entregarlas al revisor.

## 25-dic 09:40 · HOJAS LISTAS para el revisor aparte (§R78)
- **Hojas** (`previews/_camara/`): `T1_hud_1..3` · `T2_hud_1..4` · `T3_hud_1..2` · `T4_hud_1..4` · `T5_hud_1..4` · `T6_hud_1..3`. Un cuadro cada 2 s y en cada ancla, con la capa 2D.
- 6.ª tanda (09:28): T1-T6 completas; T6 ya carga (memoria resuelta con la pieza única de `tierra_s15`). 7.ª (09:34): luz al dinero de T1, etiqueta «Su padre», cinco velas a la vista, «0» debajo de la barra. 8.ª: solo T2, fuego del suelo (`junta` en `llama_s15`).
- **Chequeos:** 0 ERROR (207 AVISO) · 0 reciclajes · 24 % / 23.4 % a la vista · 3D grande 73.1 s = 7.3 %.
- **Sigue:** notas del revisor → corregir → con el ✔ de Tlacuache, render final + `hud.py` → `atlas/final/Tn.mp4`. NO renderizar antes.

## 25-dic · notas del revisor aplicadas (10:15)
- **T3 ✔ y RENDERIZADA**: `atlas/final/T3.mp4` (668 cuadros, 22.27 s, 1080p30). Mirada en `previews/_camara/T3_final.jpg`; sin negros ni congelados.
- T1, T2, T4, T5, T6 corregidas (`_c35.py`-`_c37.py`, ya aplicados: NO volver a correr). Comprobadas sin GPU con `_cpu.py` (ahora posa a los actores). Falta: cuadros con GPU de los tramos (`_sueltas.py`, lista en `_sueltos.json`, log `_sueltas.log`), revisor y ✔ de cada una.
- Modelos parchados (respaldo en `atlas/_resp_25dic/`): `_parcha_vivos.py` (guitarra en las manos, clip «tira» del RNC, «muere» del saqueador) y DESPUÉS `_ojos.py` (ojos en su cuenca en los 19 `vivo_*`); `_parcha_sitios.py 60` (molino único con aspas, túmulos con borde fundido, lápida girada, `fajo_verde`).
- Sonidos rehechos: 51 (nuevo `at_31_cae`; el resto se recorrió un número). `_mide_sonidos.py` ya simula `fx_bajo_voz`: la voz queda siempre ≥ 5 dB por encima.
- Render final de una toma con ✔: `python nucleo/atlas3d/turno.py --yo fo_secretos_15 "python -X utf8 videos/fo_secretos_15/atlas/_final.py Tn"`.
- **10:10 · hojas nuevas:** T2 (`T2_hud_1..2`), T5 (`T5_hud_1..2`), T6 (`T6_hud_1..2`) LISTAS para el revisor. T1 y T4 en la fila (`_sueltas3.log`): T1 = montones que colgaban de la losa quitados del .glb (`_parcha_hh.py`), T4 = destello del tiro más corto. Tras `_c38.py` (no volver a correr) la luz del dinero bajó, el chorro de T2 se corta antes de que corra Chance y el Forastero se desvanece en 0.2 s. `sonidos.py` vuelto a correr (flama 1.4 s).

## 25-dic 10:20 · tras el revisor nuevo
- **T6 ✔**: rótulo «Helios Uno» adelantado a 12.56 (completo a 13.0); render final formado (`_final_T6.log`). No tocar `T6.json`.
- **T5**: Ulises con brazos y manos del tono de su cuello (copia propia `atlas/modelos/vivo_ulises_s15.glb`, `_parcha_ulises.py`); láminas del Pitt fuera; caja más adelante y ruta que la rodea; velas corridas a la izquierda; chapa y lata a menos de la mitad; `pintado=True` en el 37.
- **Traje del `empleado_2`** (víctima de T4, empleados de T1): salía color piel porque su .nif trae dos mallas «Arms» y `nucleo/atlas3d/bethesda/nif.py` `difusas()` guarda por nombre y la segunda pisa a la primera. Copia propia `vivo_empleado_2_s15.glb` (`_parcha_empleado2.py`). El núcleo NO se tocó.
- **`sueloSuave`** en los relieves de T1, T2, T4 y T5: sin él, lo apoyado se enterraba ~.5 s mientras el suelo subía (tocón y manta de T4 15.4; Mensajero de T5 37.6).
- HUD año 2281 en T1/T2. Demás pieles: cara, brazos y manos parejos.
- En fila: `_final_T6` → `_piel.log` (T5_piel, T4_b, T1_b) → `_verde2.log` (T5_verde, T2_b).
- **T6 RENDERIZADA** (10:22, 923 cuadros, 30.77 s, sin negros ni congelados). La presa sube bien, no necesita `sueloSuave`. Los rótulos «Elijah» y «Tú» tapaban las caras (27.5-29.3): bajados a los pies en `_t6.txt` + `hud.py` (`sube` acepta claves); capa 2D rehecha en `_hud_T6.log`. La versión anterior está en `final/_v1/T6.mp4`.

## 25-dic 10:35 · T4 ✔, T1 ✗ (dos bloqueos), T5 y T2 por mandar
- **T6 LISTA para montar**: `final/T6.mp4` con los rótulos a los pies (923 cuadros, 10:30).
- **T4 ✔ con 4 ajustes puestos** (`_c39.py`, ya aplicado): músico sentado entra .35 s después (el tocón ya está), destello del tiro se corta a los .3 s, Forastero fuera al llegar a 0, músico de pie sin revólver (`oculta`). Render en `_final_T4.log`.
- **T1 letrero doble 4.5-5.3**: en `_t1.txt` lo apoyado (`EN_MAPA`) iba ANTES que el relieve (`ESCENARIO`) y usaba la altura del instante anterior al promediar las 24 muestras → la pared salía repetida sobre el letrero. REGLA: `ESCENARIO` siempre antes que `EN_MAPA`. También en T5.
- **T1 antebrazo de Anthony**: la textura está bien; lo quemaba la lámpara del letrero. Bajada a .6 desde que él aparece y la del dinero a .5 (14.0). La nave se funde en .2 s.
- **T5**: `ESCENARIO(cruce=True)` funde la colina plana con la del relieve (la caja y las piedras parpadeaban en 37.55). **T2**: Chance se va en .06 s (antes perdía la ropa primero).
- En fila: `_t1c.log` (T1_c) → `_t5d.log` (T5_d y juego completo de T2) → `_final_T4.log`.
- **10:40 · T1_c mirada**: letrero limpio en 4.4-5.6 y antebrazo de Anthony bien en 7-8 y 14. Retocado después (`_c41.py`): luz del dinero más baja (14.0 seguía quemado), sombra de la nave fuera con ella (14.6), y sin la bola naranja sobre el extraterrestre (35.0). Falta ver eso en `T1_d.jpg` (`_t1d.log`).

## 25-dic 10:50 · T1 ✔ condicionado, T5_d y T2 mirados
- **T1** (`_c42`, `_c43`): fuera la rejilla `utlcat` y su caja; polvo del tapiado más chico; Anthony entero en 18-19.3; «(los de Flandes)» desde 37.1 y lista hasta 38.4; luz del dinero más baja (14.0). Se ve en `T1_d` (+ 16-20, 31.5-33.5, 37.1-38; `_mas_T1_d.txt`). Si 14.0/14.6/35.0 y 31-34 están bien → `_final.py T1`.
- **T5** (`_c42`, `_c44`): 37.4-37.7 ya sin parpadeo (`T5_d`). Defecto encontrado: el Mensajero cruzaba el canto de la losa y salía doble (31.0) o con las piernas dentro (25, 33) → el corredor va por fuera y el parado, entero sobre la losa; nota del traductor a la izquierda. Por ver en `T5_e`.
- **T2** (`_c42`): juego completo mirado (`T2_hud_1..4`); polvo de la pala más bajo (tapaba la barriga en 41.5). Por ver en `T2_d` (41-41.8, 33.4-33.5).
- **T4**: render final corriendo.

## 25-dic 11:20 · T4 lista, T1 y T5 en render, T2 a revisor
- T4 ✔ `final/T4.mp4` (1525 cuadros, sin negros ni congelados). T1 (`T1_d` mirada) y T5 (`T5_e` mirada) formadas para render final: `_final_T1.log`, `_final_T5.log`.
- T2 ✗ del revisor → `_c46`-`_c50`: Chance rubio, melena larga (`_pelo_largo.py`) y sin barba; ojos en su cuenca (`_ojos.py modelos/…`: correrlo tras CADA `personas.py`); clip `dobla` (`_agarra.py`: dos manos en el cañón); Mensajero con la pala de The Pitt (`_cava.py`, clip `hoyo`); cuchillo con sangre de cara a cámara (`_cuchillo.py -55`); sin montículo en 17.9-33.3; tabla en la cabecera; jeringa fuera de la bota. Falta ver `T2_e.jpg` (`_t2e.log`) y mandarla al revisor; NO renderizar sin ✔.
- Si se rehacen los modelos: personas.py → _ojos.py → _pelo_largo.py → _agarra.py (manos) → _cava.py (Mensajero).

## 25-dic 11:42 · checkpoint
- T1, T3, T4, T5 y T6: LISTAS en `final/Tn.mp4` (miradas, sin negros ni congelados).
- T2: todas las notas del revisor aplicadas; hoja vigente `previews/_camara/T2_f.jpg` (32 cuadros; sustituye a T2_e). Espera el ✔ del revisor → luego `_final.py T2` en turno.
- Decisiones T2: espectro con `vivo_chance_esp_s15.glb` (cráneo bajo el pelo, si no salía calvo) · Chance gira y cae de lado (giro 270→180) en vez de quedar hecho bola · fierros de The Pitt fuera de la pala (`_chance_esp.py`, YA corrido) · Benny sale antes de 33.2.
- Trampa del motor: un modelo que se dibuja primero con op=1 no se funde después (falta recompilar el material) → en T2 las op van con tope .998. `atlas.js` sin tocar.
- chequeo 0 ERROR / 244 AVISO, repetidos 0, cuota 24 % (23.4 % a la vista). `_c1`…`_c56.py` ya aplicados.
- 25-dic: T2 ✔ del revisor sobre T2_f. Retoques pedidos y hechos: caída de Chance a 0.66 s (`fundido=.66`), luz roja del cuchillo a la mitad. Render final de T2 EN LA FILA (`_final_t2.log`); al salir: mirar 27.9-29, 24-25.2, 0-6, 9-18 y 34-40 s. Respaldo previo: `_t2_antes_c58.txt`.
- 25-dic 12:05: T2 LISTA `final/T2.mp4` (1380 cuadros, 46.0 s, sin negros ni congelados; mirada en `previews/_camara/T2v_*.jpg`). LAS SEIS TOMAS ESTÁN RENDERIZADAS. Menores que quedan en T2: 24.93→24.97 paso de correr a agarrar en un cuadro; 39.05-39.4 la tabla sale antes que el montículo.
