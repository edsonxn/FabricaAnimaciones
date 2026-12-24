# 15 cosas que haces MAL al subir de NIVEL en Skyrim — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_tamriel · meta: **vie 25-dic 12:04 CDMX (2026-12-25T18:04:00Z)** (72 h + 1 min tras builds_trampa) · ~15 min
- estilo: secuencia_yt de Tamriel (gameplay Skyrim por beat + MG `nucleo/mg_tes.py` + pegatinas) + KIT ATLAS 3D 20-30 % al inicio · voz SOLO el Profeta · OST oficial sin canto → docs: estilo_secuencia_yt.md § Tamriel · estilo_atlas3d.md
- etapa: **SUBIDO y PROGRAMADO** vie 25-dic 12:04 CDMX · https://youtu.be/lTF6lE1sUmU · MASTER 15:42, Atlas 21 %
- siguiente: nada; medir la prueba A/B y la retención en el análisis semanal del canal

## Sesiones (una sesión, directo al MASTER · «continúa el video tes_nivel_mal» retoma aquí)
- 24-dic mañana: arranque en sesión lateral de Tlacuache a pedido de la sesión principal (local_d69ba2a7). Receta de pasos = `videos/tes_builds_trampa/ESTADO.md`.
- alias: subir de nivel mal, Tamriel del 25-dic, nivel mal

## Decisiones sin el usuario (§R79)
- 24-dic · análisis §R77 hecho: `canales/analisis/cronicas_tamriel/2026-12-24.md` (builds_trampa sin curva: < 48 h). FÓRMULA VIGENTE 24-dic en `canales/formula/cronicas_tamriel.md`.
- 24-dic · título: «15 cosas que haces MAL al subir de NIVEL en Skyrim» (50 car.), la misma forma que HACES MAL (18,9 mil vistas).
- 24-dic · n.º 1 = Destrucción no sube el daño: fuera despega ×13,4 en ~3 días (KiwiKawate) y es el error con más consecuencia.
- 24-dic · p12 corrige a `tes_haces_mal` (legendarias): Abrir cerraduras es la excepción. p4: la idea original («sube las altas») era FALSA al hacer la cuenta (la alta cuesta 33× por 5,7×) → se cuenta al revés.
- 24-dic · comentarios: 6 gracias + 3 críticas con burla (2 en un solo chiste), ninguno repetido (`yt repetidos` OK). Al de @EONJESUS (su gato murió) se le contesta con respeto, sin broma.
- Promo de canal propio al final: Radio Yermo (builds llevó Runa Caída).

## Animaciones nuevas (R48) — `nucleo/mg_tes.py` § tes_nivel_mal
- `inerte` (gancho y n.º 1) · `monton` (p15) · `clases` (p6) · `solo_base` (p5) · `esfuerzo` (p4) · `relleno` (p3). Prueba: `previews/_mg_nuevos.jpg`, `_mg_nuevos2.jpg` ✔

## Mejoras del Atlas (pedido de Edson, 24-dic)
- ✔ Prueba con y sin en `at_p11` (6 cuadros, material de Skyrim): CON se ve mejor (luz natural, sombras suaves, profundidad); 11 s contra 7 s.
- Usado en las 12 tomas: `capas_pro.js` (24 muestras, 32 en at_gancho), `calidad: "aaa"`; según la frase `humo_columna`, `aves`, `nubes_mapa`, `almas`.
- No usado: `viste.py` (no hay escenas de cerca), `capas_novela/accion` (los modelos de Skyrim no traen animación), `agua`, `nieblaBaja`, `horizonteSilueta` (la cámara mira abajo). Detalle: `atlas/PLAN.md`.

## En curso
- **13:19 (24-dic)** MASTER final 13:05: despedida corregida (`scene-107`, brincaba a otra toma el último medio segundo; tramo 906-922 rehecho con `rehacer_tramos`), `verificar` sin ERROR (CER 0,43 %, −14,1 LUFS). Subido lTF6lE1sUmU; anuncios activados y cuestionario enviado; 4 miniaturas puestas; id mandado a «Fabrica».
- **12:58** MASTER v1 armado y mirado entero (un cuadro cada 4 s), `chequeo` y `verificar` sin ERROR. Los mazazos y la lumbre iban a nivel de voz → volúmenes bajados (`_nivel_fx.py` mide cada sonido contra la voz) y audio rehecho con `_audio.sh` (registro `previews/_audio.log`). Siguiente: subir y programar 25-dic 12:04, avisar el id a la sesión «Fabrica» (prueba A/B), Studio, registro y commit.
- **12:00 (24-dic)** ◐ parcial: promesas y hojas de efectos miradas ✔. Render de TODO menos el gigante en la fila: `video_paralelo --n 4 --cortes 0,70,140,200,220,290,360,430,500,570,640,710,780,850`. Al llegar at_p11 con ✔: añadir `"at_p11"` a `APROBADAS`, borrar SOLO `salida/tramo_200_220.mp4` y repetir el mismo comando (reanuda y une); luego `fx --sin-montaje` → `mezcla` → `final` → `verificar`, y repetir `_promesas.py`.
- Clips: 069 = remate a espada (6,2 s) + khajiita; 107 sin el nombre del jugador ni opciones de diálogo; bandido dormido = foto real de UESP (Pinewatch) junto a la ficha.
- ✔ voz 104/104 · ◐ `seleccionar` + `idioma_voz` en turno (`_sel.log`) → si rechaza por nombres: `CER_MAX_POR_FRASE` en guion.py
- ✔ escritos sin GPU: `efectos.py` (falta `--seco` con timeline), `_lista_busq.py`+`_busquedas.py`, pegatinas, tarjetas com_, `armar_musica_ost.py`
- Atlas: sesión `atlas-nivel-mal` (local_656f9031-456c-45b0-952c-600f02cfa4ee) → `APROBADAS` en efectos.py se llena con lo que ella anote en `atlas/PLAN.md`
- ✔ 09:15 miniatura v2 con ingredientes reales (§R85) en 4 idiomas; v1 en `miniatura_ing/_v1_ia/`
- ✔ 09:12 voz CERRADA y tiempo DEFINITIVO (~922 s), beats 107, `fx --seco` 85 limpio · ✔ 107/107 clips bajados · ✔ música OST
- ◐ 09:36 revisor Opus de clips en marcha (→ `previews/_rev_clips.md`) · ◐ `mezcla` + `fx hoja` en turno (`_mezcla.log`) · Gavilán: ronda 4 de hojas en la fila, 0 tomas aprobadas
- ✔ 09:55 `fx hoja` revisada: rojo de letras claro (`SANGRE_LETRA` en mg_tes), anillo/ganzúa/arco/casco/daga aclarados (originales en `pegatinas/_orig/`), panel `inerte` más alto → repetir `fx hoja` con clips nuevos. La `mezcla` va DESPUÉS de `fx --sin-montaje`.
- ✔ 10:58 Atlas: 12/12 tomas con ✔ del revisor aparte, renderizadas y dadas de alta en `efectos.py` (`APROBADAS`). Falta: informe del revisor de clips → `medios` → `chequeo` → en turno `fx --sin-montaje`, `mezcla`, video, final, verificar.
- ✔ 11:15 Clips: 107/107 revisados (76 rehechos; `previews/_rev_clips.md`), hojas miradas; 070 recortado (iconito) y 082 = elección de «Health». Decisión: 030 (bandido despierto, no hallé uno dormido) y 080 (casa de noche) se quedan. En la fila: `fx hoja`, `chequeo` (`previews/_chequeo.txt`), `_promesas.py`.
- ✔ Edson (24-dic): en `at_p11` los brazos del gigante se ven cruzados (maza en el brazo de atrás, puño de adelante al aire) → Gavilán corrige pose y vuelve a renderizar SOLO `at_p11` (`atlas/rev/edson_gigante_*`). Corregida y montada a las 12:27.
- 10:00 Atlas: revisores ✘ 9 de 9 (armaduras huecas) → modelos rearmándose. Tope: 2 rechazos de lo mismo → clip real SOLO si `cuota.py` sigue ≥ 20 % (sobran ~9 s); si no, simplificar o alargar otra; si no llega, 26-dic.

- 24-dic 08:30 ✔ miniaturas ES/en-US/pt-BR/ar en `salida/` (Flow, cuenta Edsonxn, proyecto 7fa0581b; hoja `previews/miniaturas.jpg`). ✔ `_youtube.py` (correr tras `medios` y tras el render) y `_promesas.py` adaptados.
- ✔ 09:00 voz elegida (104), `tiempo` 15:20, `beats` 107, `fx --seco` limpio (85). ◐ p10_5, p6_5 y p6_6 regrabadas en turno (`_sel3.log`) → repetir `tiempo`, `beats`, `_busquedas.py` y AHÍ sí `bajar`/`medios` (los ids de beat pueden correrse). `_choques.py` = mis efectos encima de tomas Atlas.

## Cierre (regla del 12-oct-2026)
- [x] Id enviado para la prueba A/B de miniatura (aviso de la sesión «Fabrica», 24-dic: aprobada por Edson): NO cambiar `salida/miniatura.jpg`; al quedar subido y programado, mandar el id a local_b2947d08-afcf-4b1d-ba83-3690803c8fb5 (ella arma la prueba en Studio). Si no llega al 25-dic 12:04, avisarle con la fecha nueva.
- [x] Prueba A/B ARMADA (24-dic, 13:33, por Tlacuache): guardada en `lTF6lE1sUmU` y comprobada al recargar (marca «Prueba» y las tres miniaturas). Entran solo las NUEVAS, porque Edson dijo «usa las nuevas miniaturas»: `3_dragon.jpg` «NIVEL 100 / MISMO DAÑO» (principal), `2_cien_horas.jpg` «100 HORAS PARA NADA» y `1_gigante.jpg` «¿TE DEJAS PEGAR?» (en `miniatura_ing/atlas5/`). La vieja «LO HACES MAL» quedó fuera. No cambiar la miniatura principal mientras corre.
- [x] subido y PROGRAMADO, miniaturas por idioma, anuncios activados + cuestionario, registrado (`canales/cronicas_tamriel.json`, BITACORA)
- [x] mid-roll marcado y `yt monetizado` sin pendientes · [x] pantalla final puesta (15:23-15:41: mejor opción + último video + suscribirse + Radio Yermo)
- [x] Miniatura nueva por orden de Edson («usa las nuevas miniaturas»): `3_dragon.jpg` en español y su traducción en-US/pt-BR/ar (Flow, puestas en Studio > Idiomas); las anteriores en `miniatura_ing/_v2_lo_haces_mal/`
- Lecciones: (1) las tomas Atlas salen MUDAS: ponerles sus sonidos en `PISTAS` y medirlos contra la voz (`_nivel_fx.py`; mazazos y lumbre se comían al narrador). (2) Mirar la pose de las manos de los modelos con arma en grande: en 640 px los brazos cruzados del gigante se nos fueron a tres. (3) Mirar el último segundo de cada clip: la despedida traía otra toma pegada.
