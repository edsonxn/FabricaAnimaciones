# Qué pasa DENTRO de la botella al volar el CORCHO — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: kuriox · largo horizontal ~5:30 · meta: sáb 26-dic 20:00 UTC (14:00 CDMX)
- estilo: ACUARELA 2.5D (estreno del kit: nucleo/acuarela25d.py + nucleo/ambientes25d.py) + vara §R75 → docs/estilo_kuriox_caricatura.md § 2.5D
- etapa: ◐ voz generada, 10 planos pintados y mirados en hojas, SFX listos; falta tiempo definitivo (en la fila), música, render, miniatura y subida
- siguiente: `seleccionar`+`tiempo` (turno en fila) → música (3 `biblioteca usar`) → mezcla → video → final → verificar → subir

## Sesiones
- alias: «el corcho», «la botella», «corcho_botella»
- pedido (22-dic, vía Tlacuache): «Dale, estrénalo» = estrenar el kit 2.5D en el video del 26-dic, corrigiendo la sombra (las piezas flotaban) y los fondos (vacíos).
- por qué este tema (datos 22-dic): `yt metricas kuriox 90` → UNA pregunta «¿qué pasa dentro…?» retiene (chicle 43,5 %, oxígeno 57,7 %) y las listas no (23-37 %). Fuera: el mito de la cucharita en el cava, 111 302 vistas en DO_Cava (sus otros videos 200-1 350). Público 45+ de MX/ES/AR: sidra y cava en casa.

## En curso
- ✔ kit 2.5D corregido: sombra de contacto (`piso=`), ambientes en capas (`ambientes25d.py`), orden de tapado (`prof=`), letreros de frente (`mira=`)
- ✔ voz 36/36 (992 créditos) · ✔ planos a-j (`previews/hoja_*.jpg`) · ✔ `sonidos_corcho.py` (229 sonidos) · ✔ `promesas.md`
- ritmo REAL (22-dic, cuadros seguidos, `_ritmo.py`): 1,46 s/cuadro con 1 proceso y 0,40 efectivos con 6 → 7 650 cuadros ≈ 51 min de render (el 2.5D del Ajolote iba a 1,2-3 s con ~15 hojas; aquí van 35-60)
- música: tramo 1 `mariquitas_casa__lyria_tramo1` · 2 `doce_animales__lyria_tramo6` · 3 `arana_techo__lyria_tramo4_con_silencio`

- 21:00: voz 35/35 en español (CER 0); `cuchara_1` se repite en la fila (umbral de cola: remata fuerte, no está cortada). Música armada. Hojas de todo el video cada 3 s miradas con tiempos reales; 5 letreros recolocados.
- 22:30: voz 36/36 aceptada y en español, `tiempo` definitivo (328,64 s), `fx.wav`, música, `youtube.json` y MEZCLA hechos (−14,3 LUFS, −1,05 dBTP). ¡POP! principal subido hasta el nivel de la voz; copa rota y troncho también (medido por ventana en `final.wav`).
- 23-dic 09:52: primer MASTER (5:28, sin negros ni congelados, desfase 0 ms, CER 0,4 %). Mirado entero y promesas ✔ (`previews/promesas_01/02.jpg`, `_promesas.py`). Dos letreros por rehacer (1 MILLÓN, FRÍA/TIBIA: segmentos 61, 62, 75, 76) y el ¡POP! tapaba la palabra «pop» de la voz.
- ¡POP!: falsa alarma de Whisper en la pasada larga; en un tramo de 7 s la palabra «pop» se entiende en los 5 niveles (prob. 0,77-0,80). Se queda −0,02 s / 2,3 y `audio/final.wav` ya es ese.
- ✔ 23-dic 10:18 MASTER definitivo `salida/corcho_botella_MASTER.mp4` (5:29, −14,3 LUFS, sin negros ni congelados, promesas ✔, candados ✔). «1 MILLÓN» sigue a la cámara.
- ✔ 23-dic 10:22 SUBIDO privado y PROGRAMADO sáb 26-dic 14:00 CDMX (2026-12-26T20:00:00Z): https://youtu.be/gjWa3MS5Y7c · idiomas en-US, pt-BR, ru, ar, id (título y descripción).
- PENDIENTE en Studio (necesita el clic del usuario): miniaturas en-US, pt-BR, ru, ar, id (`salida/miniatura_*.jpg`) + A/B con `salida/miniatura_B_sirve.jpg`; después `python fab.py yt miniatura_idioma gjWa3MS5Y7c`.
- `chequeo` se detiene en `beats.json` (es del motor secuencia; este video es por código, igual que chile_picante): candados corridos aparte: citas, comentarios, patrocinio, idiomas y repetidos ✔; falta `previews/promesas_01.jpg` con cuadros del MASTER.
- 23:30: el render tronó en 225 s (la copa nace de tamaño 0 y `burbujas` dividía entre su altura): arreglado, y los 7 887 cuadros evaluados sin fallas antes de relanzar. Corregidos letreros cortados (CARETA, CÁMARA LENTA, HUECA) y la manga que terminaba en el aire; 50 segmentos conservados con `cache_escenas.conservar`, 8 se rehacen.

## Comentarios (22-dic; ≤ 10 días, ninguno usado)
- agradecer: Koki, Miguel Ángel, Rhinox, Charlie · críticas con burla: Braulio, Raúl (tapar «joder»), Fate. Ids en guion.py y efectos.py.

## Animaciones nuevas (≥ 3, §R48)
1. Botella en vista explosionada: vidrio, líquido y gas se separan en capas y la cámara pasa entre ellas.
2. Siete botellas de puro gas que se apretujan dentro de una.
3. Viaje por el cuello: las bolitas de gas salen, se estiran y se congelan mientras cae el termómetro.
4. Fibra que fabrica burbujas (bolsita que crece y suelta, hasta 30 por segundo).
5. Experimento de 1994 con cuatro botellas y manómetros vivos.
6. Chorro con rombos de choque al lado de un cohete con los mismos rombos.

## Decisiones sin el usuario (§R79)
- 22-dic: protagonistas ADULTOS (es una bebida con alcohol): nada de la niña de otros videos.
- 22-dic: 2.5D en CASI TODO el video, no solo gancho y «dentro»: el encargo lo limitaba por costo (1,2-3 s/cuadro) y ya cuesta menos de la mitad.
- 22-dic: sobre agitar la botella solo se dice que reparte burbujitas (puntos de salida); nada de si sube la presión (sin fuente firme).
- 22-dic: el 2.5D va en TODO el video (51 min de render se pueden pagar de noche).
- 22-dic: sin clips de YouTube: los de stock traían marca de agua, caras o pedían sesión; en su lugar, secuencia y fotos REALES del estudio (Sci Rep 2017, CC BY 4.0, crédito en pantalla).
- 22-dic: «joder» tapado en la tarjeta de Raúl.
- 23-dic: indonesio agregado (título, descripción, miniatura): YouTube ya dobla el canal a ese idioma y el candado lo exige.
- 23-dic: el ¡POP! se queda al nivel de la voz; la palabra «pop» se entiende (5 niveles comparados).

## Lecciones
- Barrer TODOS los cuadros sin pintarlos antes de renderizar (`_barre.py`); letreros: mirar primer y último cuadro. Detalle en `docs/estilo_kuriox_caricatura.md` § 2.5D.
