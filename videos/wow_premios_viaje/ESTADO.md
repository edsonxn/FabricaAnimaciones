# 10 PREMIOS de WoW Forever que valen el VIAJE — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_warcraft · sáb 26-dic-2026 09:00 CDMX (tope dom 27)
- atlas: 45-55 % hasta 90 % (el usuario, 2026-12-21)
- estilo: secuencia_yt (gameplay de YouTube por beat + apoyos + 3 MG ; SIN campaña Overgear) + Kit ATLAS 3D con capas PRO al ~50 % → docs/estilo_secuencia_yt.md · docs/estilo_atlas3d.md · docs/atlas3d_capas.md §13
- etapa: guion ✔ · voz 82/82 ✔ · miniaturas ✔ · efectos escritos ✔ → clips 96/96 ✔ → faltan las tomas Atlas
- siguiente: tomas de Gavilán (✔ del revisor + render) → `_promesas.py` → `chequeo` → `fx --sin-montaje` → mezcla → video → final


## Sesiones (plan de tramos · «continúa el video <alias>» retoma aquí · protocolo docs/sesiones.md)
- alias: «premios», «los 10 premios de Warcraft», «el del 50 % de Atlas»
- vista previa: no; directo al MASTER
- leer al empezar: `premios.md` · «FÓRMULA VIGENTE» 21-dic en canales/formula/cronicas_warcraft.md · videos/_kit_pro/PREPARACION_ATLAS.md
- sesión del Atlas (Gavilán): local_a7dba50e-2f55-4ab7-b26c-b01cbb1694b5; espera guion y timeline.json
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | <guion, voz, tiempo + kit + escenas …> | ⏳ siguiente | <plan propuesto al usuario y elegido por él> |
| 2 | <cierre: sfx → mezcla → render → final → verificar → miniatura → youtube.json> | pendiente | |

## Decisiones del episodio (preguntadas al usuario al empezar)
- Pedido del usuario (21-dic): «hagamos video nuevo para warcraft con ese nuevo kit 50% que sea atlas del kit» y «que sea de 12 a 14 minutos».
- Decisiones sin el usuario (§R79): tema A de la investigación (premios que valen el viaje); se vende el PREMIO, no las misiones ni la caminata.
- Abre con gameplay + promesa; el Atlas entra a los 20-30 s; nunca > 20 s de Atlas sin clip; desde el 90 % solo clips.
- Voz: UNA, el Profeta (acuerdo del usuario del 9-dic, desde oro_60; la tabla de CLAUDE.md dice Remy y está vieja).
- Los 10 premios y lo descartado, con motivo: `premios.md`. Orden: dos facciones primero, los de una sola facción alternados, Hyjal n.º 1.
- La línea de @edgarescalante8552 (p1_6) solo vale si sale el 26: si se pasa al 27, quitarla (§R18, ≤ 10 días).
- Luz de Elune: se dice que en el original era de UN uso; en Forever sin comprobar.
- REGLA DE ORO: leer docs/estilo_secuencia_yt.md § REGLA DE ORO antes de `efectos.py` (todas las capas suman); `fab.py <v> chequeo` antes de renderizar

## En curso (checkpoint por si la cuenta se agota: docs/sesiones.md §6; bórralo al cerrar el tramo)
- ◐ 21-dic noche: ✅ voz 82/82 (12:43 sin pausas; cuenta 4, 2 287 créditos) · ✅ música: 11 temas de la OST en `audio/wow/` (`musica_wow.py`; YouTube pidió comprobar que no es un robot al bajar Winterspring, Tuercespina, Teldrassil y Cima del Trueno: no se forzó, van otros temas) · ✅ 1.ª revisión de voz: 63/82 bien; 9 frases reescritas y regeneradas (viejas en `voz/_v1/`), 12 falsas alarmas de nombres en `CER_MAX_POR_FRASE` · ⏳ `seleccionar` + `idioma_voz` + `tiempo` en la fila · ⏳ subagente Opus → `_clips_por_escena.json` · ⏳ Gavilán: toma de prueba del n.º 5
- SIGUE: `tiempo` → avisar a Gavilán del timeline → `beats`/`busquedas.json` → bajar → `efectos.py` (≥ 3 animaciones nuevas) → promesas

## Hecho
- ✅ 21-dic: premios_A/B (20 fichas) → premios.md · guion v1 · kit PRO en git (0a56e71) · cuota 45-55 % en `cuota.py`

## Falta
- [ ] ...

## Cómo retomar (comandos)
```
python fab.py estado <video>
python fab.py <video> bajar           baja lo que falte (rehacer: bajar 12,15 --rehacer | --q "otra búsqueda")
python fab.py <video> medios          hojas previews/medios_NN.jpg (MÍRALAS)
```

## Archivos clave
- `guion.py`, `beats.json`, `busquedas.json`, `fuentes.json` (de dónde sale cada clip), `medios/`, `salida/creditos.txt`

## Lecciones de este video (solo lo no obvio)
- ...

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO en el hueco del canal sin preguntar (regla 20-oct), miniatura y registrado (`canales/<alias>.json`, BITACORA)
- [ ] HALLAZGOS y mejoras documentados en el manual/estilo (ver CLAUDE.md «CIERRE DE VIDEO»)

## Animaciones nuevas
- (capa Atlas) etiqueta de equipaje con cordel que sigue al objeto 3D · nombre de zona estilo juego · contador que brinca con cada pieza que cae · reloj de cuenta atrás · barra de cansancio (§R48)
- `nucleo/mg_viaje.py`: ficha (etiqueta de equipaje, título de cada parada) · pasaporte (sello por zona) · mochila (casillas que brotan) · boleto (talón «sáltatela si…» que se arranca) · espera (reloj 30 → 6 min) · sellos (14 zonas, cierre) · premio y renglon (objeto y dato legibles).

## Avance 21-dic noche
- ✅ `timeline.json` 13:45.6 PROVISIONAL: gancho_2, p1_2, p6_3 y p5_6 llevan marcas de palabra aproximadas (`"provisional": true` en `voz/palabras.json`); la fila corre `seleccionar` + `tiempo` + `idioma_voz`, que las sustituye. Si alguna se rechaza: reescribir y regenerar solo esa.
- ✅ `beats` · ✅ `efectos.py` (anclado a palabras; respeta los huecos de `atlas/reparto.py`) · ✅ 7 tarjetas de comentario · ✅ `_iconos.json` (íconos oficiales de los tooltips) · hojas `previews/mgs_01-03.jpg` y `mgs_rev.jpg` miradas.
- ⏳ `_iconos_x4.py` en la fila (íconos ×4; `fx_comun.pil` los toma solos).
- Atlas: 417 s = 51 % planeado; P5B con 12 cuadros vistos, 2.ª tanda en la fila. Sigue: clips, `musica`, `promesas.md`, `youtube.json`.
- ✅ `_clips_por_escena.json` (55 tramos revisados) → `_busquedas.py --escribe` → `busquedas.json` (75 clips a bajar + 21 rellenos `_copia`, tapados por Atlas: copiar el archivo del vecino). ◐ `bajar` en segundo plano. YouTube da 403 por https: `secuencia_yt._bajar_tramo` reintenta por HLS (1080p).
- Tras bajar: volver a correr `_busquedas.py --escribe` (scene-026/027 cambiaron: la Luz de Elune va en el hueco largo) y rebajar esas dos; luego `medios` y mirar hojas.
- ✅ `_promesas.py --md` → `promesas.md`, sin FALTA (cuenta las tomas Atlas planeadas; repetir cuando estén renderizadas).
- ✅ 21-dic 21:06 · Voz: 2.ª pasada de `seleccionar` 82/82 (Whisper oyó bien gancho_2, p1_2, p5_6 y p6_3). OJO: el selector reutiliza las marcas de `palabras.json` si la toma y el texto no cambian, así que mis marcas aproximadas se quedaban: `_realinear.py` las borra y se vuelve a correr `seleccionar` + `tiempo` + `beats` (en la fila). `idioma_voz` lo mató el tope de memoria (5.7 GB libres): repetido en la fila.
- ✅ Miniatura «SÍRVELE LA CENA» y versiones en-US, pt-BR y ar: `salida/miniatura*.jpg` (Flow, Nano Banana 3, proyecto a6c0eb17-9eeb-420c-97e3-9abb73dae5cc; logo con `_logo_mini.py`); hoja mirada `previews/miniatura_check.jpg`. `youtube.json` listo con los 4 idiomas.
- ◐ 21:17 gancho_2 reescrita («diez premios de World of Warcraft Forever que valen el viaje») y regrabada: idioma_voz marcó la oración suelta «Todos de World of Warcraft Forever» como inglés (p 0.60); las otras 81 bien. Toma vieja en `voz/_v1/`. Tras el recálculo, repetir `efectos.py`, `_busquedas.py`, `_youtube.py` y avisar a Gavilán si se movió el gancho (toma G).
- ◐ Clips: `_bajar_calma.py` bajó 3 más (002, 007, 014) y YouTube volvió a pedir verificación: se paró. Reintentar más tarde; no se esquiva.
- ✅ Íconos ×4 en `pegatinas/o_*.png` (22).
- ✅ Sebelia (premio 1): retrato de su modelo de Forever hecho por Gavilán (`pegatinas/o_sebelia.png`, aspecto 129087, identificada contra la captura de Method: el cliente no trae su nombre) en la pieza nueva `mg_viaje.retrato` (la figura sale del marco). Hoja `previews/mg_sebelia.jpg`.
- ✅ 21:20 · `timeline.json` y `beats.json` DEFINITIVOS (825.62 s, sin marcas provisionales; el gancho se movió ≤ 0.8 s, el resto igual). `efectos.py`, `busquedas.json` y `youtube.json` rehechos.
- ◐ 21:45 · idioma_voz: gancho_2 subió a 0.72 (pide 0.80); reescrita otra vez como oración larga («Hoy te traigo diez premios de World of Warcraft Forever que valen el viaje, escondidos en misiones…») y regrabada. En la fila: seleccionar + tiempo + beats + idioma_voz. Al salir: efectos/_busquedas/_youtube y avisar a Gavilán (toma G).
- ✅ 21-dic ~21:55 · CLIPS 96/96: `_bajar_calma.py` bajó los 16 que faltaban sin que YouTube pidiera más; `_rellena.py` puso 24 (tapadas por Atlas y retazos; lista en `_relleno.json`; `--todo` si cambian los beats); `_franjas.py` recortó las franjas negras de 090 y 091. Hojas miradas `previews/clips_n1-n3.jpg` (gameplay puro; cada uno es su zona/PNJ).
- ✅ 22:05 · VOZ CERRADA: 82/82 e `idioma_voz` OK (gancho_2 final 20.10-31.74 s). `timeline`/`beats` de las 21:59 = los buenos (los de las 21:20 ya no). Gavilán avisado: G = 32.23-48.77.
- ✅ 22:05 · MÚSICA: `audio/musica.wav` 825.62 s, OST original por zona (créditos en `audio/creditos_musica.txt`). `fx --seco` y `fx hoja` en la fila.
- ✅ 22:20 · `fx --seco` y `fx hoja` mirados (`previews/fx_01-03.jpg`, 56 efectos, 12 sonidos, 0 SFX faltantes): todo se lee; las fichas 6, 5, 4, 3 y 2 salen en la hoja sobre el clip del premio anterior solo porque faltan las tomas Atlas (las tapan a los 0.12 s). Corregido: la tarjeta de Edgar baja para no tapar a los gigantes.

- revisión pre-render ✔ P5B (revisor aparte en Opus, 2026-12-21 22:51, hoja `atlas/previews/tomas/P5B/c8_hoja.jpg`; sin fallos F)
- revisión pre-render ✔ P4E, P8C (revisor aparte en Opus, 2026-12-21 22:4x, hojas `atlas/previews/tomas/P4E` y `P8C`; sin fallos F)
- revisión pre-render ✔ P4D (revisor aparte en Opus, 2026-12-21 23:3x, hoja `atlas/previews/tomas/P4D/c5_hoja.jpg`; sin fallos F)
- ✅ 21-dic ~23:55 · CAPA 2D DEL ATLAS: `capa2d.py` = 89 letreros/contadores/íconos para las 33 tomas (siguen el ancla del 3D; si no se ve, van fijos arriba). `efectos.py` los mete solos en cuanto existe `atlas/render/<toma>.mp4` + `.anclas.json`. Prueba sin render: `python capa2d.py [tomas]` → `previews/capa2d_NN.jpg` (miradas las 6 hojas). Piezas nuevas en `nucleo/mg_viaje.py`: `etiqueta`, `zona`, `cuenta`, `reloj`, `barra`.
- P5B renderizada y mirada en movimiento (`previews/p5b_mov.jpg`): bien. Ritmo 17,8 s de render por segundo → 416 s ≈ 2 h de GPU sin fila. Estreno: sábado 26 a las 09:00 sigue siendo realista.
- 22-dic 08:40 · P4E renderizada y mirada en movimiento con su capa 2D (`previews/p4e_capa.jpg`): bien; «ALIANZA» pasó encima de la runa azul (estaba sobre la roja). `fx_comun.py`: una toma entra al montaje solo cuando existe su `.anclas.json` (sale al terminar), no a medio render. La PC estuvo suspendida de 23:57 a 08:13 (botón/tapa): la fila de la GPU no avanzó esas 8 h.
- 22-dic · P8C renderizada y mirada en movimiento con su letrero (`previews/p8c_capa.jpg`): bien, sin negros ni congelados. Van 3/33 (P5B, P4E, P8C). Para revisar cada toma que llegue: `python _capa_video.py <toma>`.
- revisión pre-render ✔ P3D (revisor Opus grupo B, 22-dic, hoja `atlas/previews/tomas/P3D/c2_hoja.jpg`)
- revisión pre-render ✔ P3E (revisor Opus grupo B, 22-dic, hoja `atlas/previews/tomas/P3E/c3_hoja.jpg`)
- revisión pre-render ✔ P2D (revisor Opus grupo B, 22-dic, hoja `atlas/previews/tomas/P2D/c3_hoja.jpg`)
- revisión pre-render ✔ P7B (revisor Opus grupo C, 22-dic, hoja `atlas/previews/tomas/P7B/c4_hoja.jpg`)
- revisión pre-render ✔ G (revisor Opus grupo A, 22-dic, hoja `atlas/previews/tomas/G/c6_hoja.jpg`)
- revisión pre-render ✔ P6A (revisor Opus grupo A, 22-dic, hoja `atlas/previews/tomas/P6A/c6_hoja.jpg`)
- revisión pre-render ✔ P5C (revisor Opus grupo A, 22-dic, hoja `atlas/previews/tomas/P5C/c6_hoja.jpg`)
- revisión pre-render ✔ P6B (revisor Opus grupo A, 22-dic, hoja `atlas/previews/tomas/P6B/c3_hoja.jpg`)
- revisión pre-render ✔ P8A (revisor Opus grupo D, 22-dic, hoja `atlas/previews/tomas/P8A/c7_hoja.jpg`)
- revisión pre-render ✔ P6C (revisor Opus grupo G, 22-dic, hoja `atlas/previews/tomas/P6C/c8_hoja.jpg`)
- revisión pre-render ✔ P7C (revisor Opus grupo G, 22-dic, hoja `atlas/previews/tomas/P7C/c7_hoja.jpg`)
- revisión pre-render ✔ P2B (revisor Opus grupo G, 22-dic, hoja `atlas/previews/tomas/P2B/c7_hoja.jpg`)
- revisión pre-render ✔ P4C (revisor Opus grupo G, 22-dic, hoja `atlas/previews/tomas/P4C/c6_hoja.jpg`)
- revisión pre-render ✔ P4A (revisor Opus grupo G, 22-dic, hoja `atlas/previews/tomas/P4A/c6_hoja.jpg`)
- revisión pre-render ✔ P10A (revisor Opus grupo G, 22-dic, hoja `atlas/previews/tomas/P10A/c6_hoja.jpg`)
- revisión pre-render ✔ P9B (revisor Opus grupo F, 22-dic, hoja `atlas/previews/tomas/P9B/c6_hoja.jpg`)
- revisión pre-render ✔ P5A (revisor Opus grupo F, 22-dic, hoja `atlas/previews/tomas/P5A/c10_hoja.jpg`)
- revisión pre-render ✔ P2A (revisor Opus grupo F, 22-dic, hoja `atlas/previews/tomas/P2A/c7_hoja.jpg`)
- revisión pre-render ✔ P9A (revisor Opus grupo F, 22-dic, hoja `atlas/previews/tomas/P9A/c6_hoja.jpg`)
- revisión pre-render ✔ P2C (revisor Opus grupo F, 22-dic, hoja `atlas/previews/tomas/P2C/c8_hoja.jpg`)
- revisión pre-render ✔ P4B (revisor Opus grupo D, 22-dic, hojas `atlas/previews/tomas/P4B/c6_hoja.jpg` y `c7_hoja.jpg`: los cuadros 11.0 y 11.8 que pidió, vistos)
- revisión pre-render ✔ P3C (revisor Opus grupo D, 22-dic, hoja `atlas/previews/tomas/P3C/c7_hoja.jpg`)
- revisión pre-render ✔ P7A (revisor Opus grupo E, 22-dic, hoja `atlas/previews/tomas/P7A/c7_hoja.jpg`)
- revisión pre-render ✔ P8B (revisor Opus grupo E, 22-dic, hoja `atlas/previews/tomas/P8B/c5_hoja.jpg`)
- revisión pre-render ✔ P6D (revisor Opus grupo E, 22-dic, hoja `atlas/previews/tomas/P6D/c7_hoja.jpg`)
- revisión pre-render ✔ P3A (revisor Opus grupo H, 22-dic, hojas `atlas/previews/revisor_P3A_1.jpg` y `_2`)
- revisión pre-render ✔ P10B (revisor Opus grupo H, 22-dic, hojas `atlas/previews/revisor_P10B_1.jpg` y `_2`)
- revisión pre-render ✔ P3B (revisor Opus grupo I, 22-dic, hoja `atlas/previews/revisor_P3B_c9.jpg`; después solo se repartió la subida de luz bajo la nube, 4,74-5,10 s, como pidió)
- revisión pre-render ✔ P1A (revisor Opus grupo J, 22-dic, hoja `atlas/previews/revisor_P1A_c11.jpg`; confirmar en el render 12,10-12,17 s y 17,35-17,75 s)
- 22-dic · Gavilán: 12/33 con ✔ (3 renderizadas; en fila P4D, P3D, P3E, P2D, P7B, G, P6A, P5C, P6B); 21 corregidas esperan cuadros y ✔. P5B se REPITE al final (volver a mirarla). `capa2d.py`: el reloj 3:00 de P6D llega a cero en 11,1 s, cuando vuelve a ser humano.
- 22-dic · P4D renderizada y mirada en movimiento con su capa 2D (`previews/p4d_capa.jpg`): bien. «MISMOS NÚMEROS» pasó abajo de la moneda (tapaba el nombre de la runa) y sin ícono. Van 4/33 (P5B, P4E, P8C, P4D); 8 con ✔ en fila, 16 con revisores, 5 esperan cuadros.
- 22-dic · P3D, P3E y P2D renderizadas y miradas en movimiento con su capa 2D (`previews/p3d_capa.jpg`, `p3e_capa.jpg`, `p2d_capa.jpg`): bien, sin negros ni congelados. Letreros corregidos: P3D dice «DEL NIVEL 35 AL 51» (antes «15 niveles», que no sumaba) y «14 CASILLAS» ya no tapa la mochila. Van 7/33; 10 con ✔ en fila; P4B espera 2 cuadros; 15 corregidas esperan cuadros y revisor.
- 22-dic · G, P7B, P6A, P6B y P5C renderizadas y miradas en movimiento con su capa 2D (`previews/{g,p7b,p6a,p6b,p5c}_capa.jpg`, `tanda2_z.jpg`): bien, sin negros ni congelados. P6B estaba muy oscura (luma 50): ACLARADA con ffmpeg (gamma 1.38 hasta 7,2 s; el mapa final igual); original en `atlas/render/_orig/P6B.mp4` → si se vuelve a renderizar, repetir el aclarado. Letreros movidos: P5C (no tapan el Norte), P6A vara a la izquierda (tapaba a Raene). Van 12/33; 5 con ✔ en fila; 16 esperan cuadros (P4B solo dos). Ritmo ya 6-8 s por segundo.
- 22-dic · P8A, P8B, P7A, P6D y P3C renderizadas y miradas en movimiento con su capa 2D (`previews/{p8a,p8b,p7a,p6d,p3c}_capa.jpg`): bien, sin negros ni congelados. P6D: el reloj se quita a los 11,25 s; P3C: «NO SALTES» a la izquierda (tapaba el barril). Van 17/33; 6 con ✔ en fila (P4B, P9B, P5A, P2A, P9A, P2C); 10 esperan cuadros y revisor.
- 22-dic · P4B renderizada y mirada en movimiento con su capa 2D (`previews/p4b_capa.jpg`, `p4b_z.jpg`): bien, sin negros ni congelados. Los cuatro «20» salen a los 7,65-8,1 s, con «veinte de cada tipo» y junto a «80 TROLS» (antes solo cabían tres y no sumaba). Van 18/33; 11 con ✔ (8 en fila, 3 por mirar segundos sueltos); 4 sin ✔ (P3B, P3A, P10B, P1A).
- 22-dic · P9B, P5A y P2A renderizadas y miradas con su capa 2D (`previews/{P9B,P5A,P2A}_capa.jpg`): bien, sin negros ni congelados (**21 de 33**). Letreros «MOK'RASH» y «PLATAFORMA PETROLÍFERA» en sitio fijo (el ancla caía fuera de cuadro).
- 22-dic · ◐ LETRAS DE LOS MAPAS (pedido de Edson, §R82): textos a mano de 22 mapas en `scratchpad/rot_*.json` → `videos/_kit_atlas3d/mapas/rotulos/`; se pintan y se reemplazan en `atlas/mapas/` (respaldo `_antes_letras/`). REPETIR al final: P5B y P5A (su captura era de ahí).
- 22-dic · P9A renderizada y mirada con su capa 2D (`previews/P9A_capa.jpg`): bien, sin negros ni congelados (**22 de 33**).
- 22-dic · LETRAS: instalados elwynn, estepas, marjal y marjal_pergamino (kit + video, viejos en `_antes_letras/`); el mapa del mundo está limpio y no se toca. Los otros 20 se pintan a `scratchpad/pin2/` → mirar `rot_<zona>_antes_despues.jpg` → `python scratchpad/instala.py <zonas>`. Gavilán ya sabe qué REPETIR al final de la fila: P5B, P5A, P5C, P8B, P8A, P4E, P4B (las demás no enseñan letras viejas de cerca).
- 22-dic · LETRAS ✔: 22 mapas nítidos instalados en el kit y en `atlas/mapas/` (viejos en `_antes_letras/`), comprobados uno por uno; Gavilán avisado. P2C renderizada y mirada con su capa (`previews/P2C_capa.jpg`): bien (**23 de 33**). Faltan 10 + 7 repeticiones (P5B P5A P5C P8B P8A P4E P4B).
- 22-dic · P2B y P4C renderizadas y miradas con su capa 2D (`previews/{P2B,P4C}_capa.jpg`): bien, sin negros ni congelados; en P2B «Estepas Ardientes» se corrió a la izquierda (tapaba el zepelín). Van **25 de 33**.
- 22-dic · P6C renderizada y mirada con su capa 2D (`previews/P6C_capa.jpg`), ya con el mapa nítido: bien, sin negros ni congelados (**26 de 33**).
- 22-dic · P7C y P4A renderizadas y miradas con su capa 2D (`previews/{P7C,P4A}_capa.jpg`): bien, sin negros ni congelados; «+40 % DE VELOCIDAD» pasó a sitio fijo (tapaba al orco). Van **28 de 33**.
- 22-dic · P10A renderizada y mirada con su capa 2D (`previews/P10A_capa.jpg`): bien, sin negros ni congelados; «EQUIPO DE ENTOMOLOGÍA» bajó al suelo (tapaba la red). Van **29 de 33**.
- 22-dic · P3A y P10B renderizadas y miradas con su capa 2D (`previews/{P3A,P10B}_capa.jpg`): bien, sin negros ni congelados ni letreros que mover. Van **31 de 33**; faltan P1A y P3B (cuadros de prueba + revisor). Repeticiones por letras: P5B y P5A ya en la fila (NO montar hasta el aviso de Gavilán); quedan P5C, P8B, P8A, P4E, P4B.
- 22-dic · P5B y P5A REPETIDAS con letras nítidas y miradas con su capa 2D: «Bahía del Botín» y «Mares del Sur» limpias, sin negros ni congelados; en P5A el letrero BAHÍA DEL BOTÍN pasó sobre el puerto (apuntaba a una palmera). Prueba: `previews/letras_nitidas_bahia.jpg`. Quedan por repetir P5C, P8B (en fila), P8A, P4E, P4B; por renderizar P3B (✔, en fila) y P1A (prueba de color).
- 22-dic · P3B renderizada y mirada con su capa 2D (`previews/P3B_capa.jpg`): bien, sin negros ni congelados. Van **32 de 33**; solo falta P1A (2.ª prueba de color del jugador translúcido → hoja → revisor → render). Por repetir: P5C, P8B (en fila), P8A, P4E, P4B.
- 22-dic · P5C y P8B REPETIDAS con letras nítidas y miradas con su capa 2D: bien, sin negros ni congelados, nada que mover. Quedan por repetir P8A y P4E (formadas) y P4B; por renderizar P1A (2.ª prueba de color).
- 22-dic · P8A y P4E REPETIDAS con letras nítidas y miradas con su capa 2D: bien, sin negros ni congelados, nada que mover. Van **6 de 7** repeticiones: queda P4B (en la fila; el `P4B.mp4` actual, de las 11:06, es el viejo). Por renderizar solo P1A (cuadros completos en la fila → revisor → render).
- 22-dic · P1A con ✔ del revisor y render en la fila (con P4B). Capa 2D de P1A: «5 PIELES DE QUIMERA» va de 16.25 a 17.6 s (antes 15.8: la quimera seguía fuera de cuadro; a 17.8 ya salió); al llegar el render, mirar que no choque con «5 PLUMAS DE BÚHO» (17.4 s).
- 22-dic 19:45 · P4B REPETIDA con letras nítidas, mirada con su capa 2D. **7 de 7 repeticiones hechas.** P1A en render.
- 22-dic 19:50 · **P1A renderizada y mirada con su capa 2D: 33 de 33 tomas, 7 de 7 repeticiones.** Botella y quimera bien; sin negros ni congelados. Falta: SFX originales del juego para las tomas (iban mudas) → chequeo → MASTER.
- 22-dic 20:10 · **SFX de las 33 tomas Atlas:** iban MUDAS; ahora 178 sonidos ORIGINALES de WoW (`atlas/_sfx_tomas.py`; 61 archivos sacados con `atlas/_exporta_sfx.py` y el puente de wow.export; fuente en `atlas/sfx/_fuente.txt`) en los segundos de `_eventos2d.json`.
- 22-dic 20:10 · Promesas visuales: 55 de 55 explícitas en «sí» y las 7 hojas miradas, nada cruzado.
- 22-dic 20:10 · ◐ MASTER FORMADO en la fila (`_master_video.sh`: chequeo con candado → fx → mezcla → imagen → final → verificar; log `_master.log` y `_chequeo.log`). Al terminar: mirar hoja del MASTER, oír niveles de los SFX, `yt subir … --publicar 2026-12-26T15:00:00Z`.
- 22-dic 21:35 · **MASTER ✔** `salida/wow_premios_viaje_MASTER.mp4` (846 s con pantalla final, 997 MB, -14.1 LUFS). Verificar: CER 0.0045, 0 negros, único congelado = pantalla final. 211 cuadros mirados (uno cada 4 s) + 15 dudosos: sin errores. SFX a ≥ 6 dB bajo la mezcla salvo en pausas de la voz.
- 22-dic 21:35 · Decisión sin el usuario: los avisos de `chequeo` sobre clips congelados/franjas (scene-007…068) no se ven en los tramos usados; se quedan.
- 22-dic 21:35 · ◐ SUBIENDO a cronicas_warcraft, privado, programado 26-dic 09:00 CDMX (15:00Z). Después: miniaturas en-US/pt-BR/ar y monetización en Studio, BITACORA, commit.
- 22-dic 23:28 · **✅ SUBIDO Y PROGRAMADO** `Hdn0w6qBLNo` · sáb 26-dic 09:00 CDMX · monetización Activada + mid-roll ✔ (cuestionario: Violencia 1.ª, gameplay sin editar tras los 7 s → «Adecuado») · miniaturas en-US/pt-BR/ar ✔ comprobadas al recargar. YouTube dobló también a **indonesio y ruso**: ◐ faltan su título/descripción propios y su miniatura.
- 23-dic 11:40 · ✅ **indonesio y ruso puestos** (título y descripción por API con los nombres oficiales rusos de Wowhead Forever; miniaturas de Flow en `miniaturas_idioma/`, en C: porque E: se desconectó). Los 5 idiomas con miniatura, comprobados tras recargar. Nada pendiente de publicación; siguiente paso = medir la retención desde el 26-dic contra `wow_hardcore_reglas` (¿pagó el Atlas al 50 %?).
- 23-dic 11:47 · ✅ PANTALLA FINAL armada en Studio (estaba vacía): «Último vídeo subido» sobre VIDEO ANTERIOR, «Mejor opción» sobre RECOMENDADO y SUSCRIBIRSE en medio, 13:46-14:06; 7 cortes mid-roll automáticos ✔. MASTER, srt y miniaturas copiados a C: en `_entrega/` (mismo tamaño, leído completo sin errores); previews, voz, audio y clips siguen solo en E:.
- 25-dic 12:48 · **✅ PÚBLICO** `Hdn0w6qBLNo`: Edson lo adelantó un día. Medir la retención desde el 25-dic.

## Miniatura nueva (24-dic, pedida por Edson)
v2 con ingredientes reales sueltos (ver `prompt_miniatura.md`): principal por API y en-US, pt-BR, ar, id y ru en Studio, comprobadas tras recargar.
