# El BORRATINTAS nunca borró tu tinta: la verdad — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: kuriox · largo horizontal 5:03 · sale vie 18-dic 20:00 UTC (14:00 CDMX)
- estilo: acuarela del cachalote + vara §R75 (mano = MITÓN + pulgar, 15-dic) → docs/estilo_kuriox_caricatura.md · piezas de videos/chile_dentro/ · ejemplo chicle_dentro/
- etapa: guion ✅ (765 palabras, ~4,9 min; respuesta en la frase 5 del gancho) · voz Marto ✅ 32/32 (idioma ✓) · tiempo ✅ 302,7 s · planos a-g ✅ · SFX/música/mezcla ✅ · MASTER ✅ · miniaturas ES+4 idiomas ✅ · SUBIDO l6UyI2pFVv4 (privado, programado 18-dic 20:00 UTC) ✅
- siguiente: subir en Studio las 4 miniaturas por idioma (https://studio.youtube.com/video/l6UyI2pFVv4/translations; archivos en salida/miniatura_{en,pt-BR,ru,ar}.jpg) → `python fab.py yt miniatura_idioma l6UyI2pFVv4` · luego métricas a 48 h

## Sesiones
- alias: «el borratintas», «el siguiente de Kuriox»
- pedido (15-dic): «analiza qué tema podría funcionar… lo del borrador funcionó bien… vamos creando el siguiente video para levantar el canal y agarrar la monetización».
- por qué este tema (métricas 14-dic): la goma azul (BXen_8Px3-4, 4:06, UN objeto escolar + «te mintieron») = 228 k vistas, 56 % visto; su secuela de lista (útiles, 15 min) = 255 vistas, 14 % visto y la cocina 67 → lo que pegó fue UN objeto nostálgico y corto, no la lista. Borratintas = lo piden @ManuelJordan317 ♥8 y @jdas8513; público 45+ España/Argentina/México.
- monetización: 651 subs de 1 000; horas válidas 1 828 de 4 000 (Studio al 7-dic, falta sumar el pico de la goma).
- la prueba del chile (chile_dentro) puede usarse después como video propio.
- 18-dic: CERRADO por la sesión Tlacuache: MASTER, subido y programado, panel (`yt subir` lo refrescó), publicados y BITACORA. Para retomar: «continúa el video borratintas».

## Animaciones nuevas (≥ 3, §R48)
- [x] plano_c: molécula triarilmetano en acuarela que se «dobla» con la bolita de azufre (plana → pirámide, el color se apaga) + luz que se abre en colores
- [x] plano_e: tira de papel que la cámara recorre (y regresa a 1918; rota en 1936-66), años que se SELLAN, plumones con cara (Kreuzer malo, tigre, rayo, pirata), O₂ que apaga el azufre y cubos de azúcar
- [x] plano_f: cuaderno viejo: calor/ácido/años mandan ondas, la molécula se endereza y «asul» REAPARECE; la maestra ARRANCA la hoja (warp con anticipación)

## En curso (18-dic, sesión Tlacuache lateral del hilo de Runa)
- ✅ seleccionar → idioma_voz → tiempo (5:03) → planos a-g escritos; hojas `previews/hoja_[a-g].jpg` y tiras `movimiento_{levanta,arranca,boton,sello}.jpg` revisadas (§R72: rótulos oscuros cambiados a color claro con contorno). FONETICA jdas = «jota das» (salía «Jotas»).
- clips reales (§R48/§R71) en `clips/`: `_EEIbcE9wpc` (OdE, borrado macro 340-372 s y 470-480 s, pluma 85-95 s), `kN8sCj93VVc` (garabato y borrado desde arriba); 3-vb descartado (texto)
- tarjetas de comentarios: `pegatinas/com_<id>.png` (ids en el docstring de guion.py)

- ✅ SFX `sonidos_borra.py` (98 eventos, anclados a los planos; `python sfx_proc.py`) · música biblioteca: tramo 1 ← `ia_como_ve__lyria_tramo1`, tramo 2 ← `sextob_ciencias__lyria_tramo3` · mezcla −14,18 LUFS, pico −1,05 dBTP, voz/resto 13,8 dB
- ✅ `promesas.md` (22 promesas) + `previews/promesas_01.jpg` · MASTER `salida/borratintas_MASTER.mp4` (5:03, 230 MB) · `verificar`: CER 0,0036 (mitos_4 «Rawlings» = Whisper, la voz dice Rollins), desfase 0 ms, sin negros/congelados/franjas · hoja `previews/final_hoja.jpg` mirada
- ✅ miniaturas Flow Nano Banana 3 (`prompt_miniatura.md`): ES «NUNCA LO BORRÓ / SIGUE AHÍ» + en-US, pt-BR, ru, ar
- ojo técnico: `efectos.py` del video reexporta el de `nucleo/` (render.py hace `import efectos as E` y llegaba aquí: «no attribute acabado»)

## Decisiones sin el usuario (§R79)
- 18-dic: la prueba `chile_dentro` (esperaba su OK desde el 14-dic) se da por APROBADA por §R79; su mitón y piezas se usan aquí.
- 18-dic: duración ~4,5-5 min (no 6-8): la goma (4:06) retuvo 56 % y la lista larga 14 %.
- 18-dic: @ManuelJordan317 NO entra (7-dic = 11 días, §R18 ≤ 10); sí @jdas8513 (8-dic). `yt repetidos` marca a ambos «citados en cocina_oculta», pero allí solo están en el docstring («se GUARDAN para tinta borrable»), no en la voz.
- 18-dic: FONETICA vacía para los nombres alemanes (docs/voz.md: con ElevenLabs gana el texto tal cual); se oyen en `seleccionar`.
- 18-dic: chequeo `fab.py chequeo` pide beats.json (motor de secuencia); este video es acuarela por código sin beats → se cubrió con `candados_entrega.py` (promesas, citas, comentarios §R74: OK) + hojas a-g + `verificar`.
- 18-dic: música de la biblioteca sin `chicle_dentro` (mismo canal, video reciente).
- 18-dic: sin monetización: `canales/kuriox.json` no lleva `"monetizado": true` (651/1 000 subs).
- 18-dic: hueco = hoy vie 18-dic 20:00 UTC (horario mié/jue/vie 14:00 CDMX; el canal iba atrasado desde el 17-dic).
- ✅ 18-dic ~11:40: miniaturas por idioma en Studio (en-US, pt-BR, ru, ar) → `yt miniatura_idioma l6UyI2pFVv4` 0 pendientes. OJO: Studio añadió doblaje automático a INDONESIO sin miniatura (no hay miniatura_id.jpg): falta hacerla en Flow si se quiere §R70 completo.
- ✅ 18-dic ~11:25: miniatura INDONESIO en Flow (Nano Banana 3, ES como ingrediente, «TAK PERNAH TERHAPUS» / «MASIH DI SANA», bien a la primera) → salida/miniatura_id.jpg 1280x720 → subida en Studio > Idiomas > Indonesio; 5/5 idiomas con miniatura.
- ✅ 18-dic ~12:30 (análisis §R77, con el OK de Edson): la goma azul BXen_8Px3-4 (15-18 k vistas/día) ahora manda AQUÍ: tarjeta 1:30 «El borratintas tampoco borraba» / teaser «¿Y el borratintas?» (antes útiles) + pantalla final «video específico = borratintas» (antes «último subido»). Mientras sea privado YouTube muestra otro; comprobar tras las 14:00 que ya sale. Medir a 7 días cuántas vistas llegan por END_SCREEN/tarjeta.
