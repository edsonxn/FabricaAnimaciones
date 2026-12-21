# Revisión de hojas fx_01-08 + promesas_01-11 — wow_hardcore_reglas (16-dic)

Celda = fila×columna de la hoja (r1c1 = arriba izquierda). Tiempos en s del video. Coordenadas en 1080p.
Revisado a escala de espectador (celdas de 480 px ≈ 640×360). Solo lectura; nada se tocó salvo este archivo.

## A. Texto cortado por el borde (5)
- fx_02 r1c2 · 171.0 s · `sello AUTOSUFICIENTE: LO QUE NO FABRICAS, NO LO TIENES` (1380,760) tam .7 → «NO LO TIENES» se sale por la derecha (también promesas_02 #19). Arreglo: xy (1060,760) o partir el texto en «AUTOSUFICIENTE» + dato aparte «LO QUE NO FABRICAS, NO LO TIENES».
- fx_02 r4c3-c4 · 271.6-272.9 s · `dato RISTRA DE OREJAS: NIVEL 19+ · ≤ 5 NIVELES` (1250,860) → sale «…≤ 5 NIV». Arreglo: xy (330,860) lado izq. de pantalla, o texto «OREJAS: NIVEL 19+ · ±5 NIVELES» con x=1000.
- fx_04 r1c4, r2c1, r2c2 · 620-623 s · `dato PRIMEROS AUXILIOS DESDE EL PRINCIPIO` (1250,860) → «…DESDE EL PRIN» (también promesas_06 #66). Arreglo: xy (330,860) o texto «PRIMEROS AUXILIOS DESDE EL NIVEL 1» con x=1050.
- fx_07 r5c2 · 1150.0 s · `dato CIELONATO: CAÍDA LENTA 10 S / 2 MIN` (1250,860) → «…/ 2 MI» (también promesas_11 #121). Arreglo: x=1000 o (330,860) (el ASCENSORES de 330,860 ya salió a esa hora).
- fx_08 r1c4 · 1180.2 s · `dato QUÉ CLASE LLEVAS AL HARDCORE` (1350,760) → «…AL HARDCO». Arreglo: x=1080.
- CAUSA COMÚN: `icono_dato` lado der ocupa x-50 … x+790; con x ≥ 1150 todo texto largo se corta. Arreglo general en `dato()` de efectos.py: `x = min(x, 1880 - 60 - A.texto_ancho(fuente, texto))` o pasar `lado="izq"` con x=1870.
- fx_01 r2c2 · 35.1 s · capa `anclas G1`: la etiqueta de Los Baldíos («83 434») queda medio fuera por la izquierda (se lee «3 434»). Arreglo en `_g1`: `q[0] = max(q[0], 20 + w/2)` antes de `A.pegar`.
- promesas_03 #33 · 4:52.3 · toma 3D P12: el marcador «MURIÓ A NIVEL 40 / DUELOS GANADOS 15» cortado por arriba. Arreglo en la toma P12 (atlas/tomas.py): bajar ese HUD ~60 px.

## B. Efectos que se pisan entre sí (6)
- fx_02 r5c1 · 347.7 s · `veredicto un día perdido… o una vida` (1320,880) encima de `dato EL TANQUE VALE MÁS QUE NUNCA` (1250,860): se leen cruzados. Arreglo: dato a (330,860) o veredicto con en=+1.0 s y dato dur 2.6.
- fx_03 r5c3 · 579.9 s · `sello ENEMIGOS +20 %` (700,420) monta sobre el panel `rangos aguante` (centro). Arreglo: sello a (1500,820) o dur 2.6 empezando cuando el panel ya salió.
- fx_06 r2c4 / promesas_09 #97 · 915.3 s · `sello DESCONEXIÓN BAJO EL AGUA` (1300,860) roza la esquina inferior del panel `respiración y fatiga` (960,520). Arreglo: sello a (1450,950) tam .75 o panel xy (960,470).
- fx_07 r4c2 · 1114.2 s · `dato ASCENSORES: CIMA DEL TRUENO · ENTRAÑAS` (330,860) choca con el panel `altura: caída` (1400,540). Arreglo: panel xy (1500,520) o dato texto «ASCENSORES: TRUENO · ENTRAÑAS».
- fx_01 r2c2 / promesas_01 #5 · 35.1 s · rótulo «15 REGLAS · UNA SOLA VIDA» (y=.16) tapa el sello «≈ 3 000 000 MUERTOS» de `_g1` (960,170) y la etiqueta «68 005». Arreglo: sello ≈3 M a (960,330) o rótulo en y=.10 y que el sello salga 0,3 s antes de que entre el rótulo.
- promesas_03 #32 · 4:46.1 · toma P12: tablero «40 / 15» pegado a la esfera del reloj. Arreglo en la toma: separar 80 px a la izquierda.

## C. Sellos sobre la cara/cabeza del personaje (5) — todos en (1300,520), justo donde suele ir el PJ
- fx_02 r3c4, r4c1 · 262 s · `sello EL QUE PIERDE, MUERE` (1300,520) sobre la cabeza del PJ verde. Arreglo: (1400,300).
- fx_05 r5c4 · 842.9 s · `sello UNA MONEDA AL AIRE` (1300,520) sobre la cabeza de la elfa. Arreglo: (1450,330).
- fx_07 r1c3 · 1033.9 s · `sello MINERO KÓBOLD ≈ 68 000` (1300,520) sobre el PJ. Arreglo: (1400,330) y ver punto E (tiempo).
- fx_08 r2c1 · 1189.9 s · `sello NO POR UN ASCENSOR` (1300,520) sobre la cabeza del tauren. Arreglo: (1450,300).
- fx_04 r1c2 · 591.6 s · `sello 2 SEGUNDOS PARA ESCAPAR` monta sobre el PJ y su montura. Arreglo: subir a y=300.

## D. Legibilidad (7)
- fx_02 r3c3 / promesas_03 #28 · 251.9 s / 4:08.6 · `placa Mak'gora` (960,300): sale como letra ROJA de ~10 px sin placa (placa_nombre friz 30) sobre el clip; parece el nombre del PNJ del clip y casi no se ve → la promesa #11 «el duelo a muerte» no se cumple a la vista. Arreglo: cambiar a `dato(T("Se llama Mak'gora"), "inv_misc_ear_human_01"…, "MAK'GORA: DUELO A MUERTE", (330,760), dur=6)` o sello oro grande (1400,300).
- Todos los `veredicto` (cinzel 24 = ~8 px a 640×360): 98.3, 157.2, 347.7, 389.7, 547.1, 643.8, 800.5, 869.2, 1000.1, 1072.3, 1159.9 s → no se leen en la hoja. Arreglo: en `veredicto()` de efectos.py usar `dato(..., tam=78)` sin ícono o sello gris tam .7, o subir la fuente a ≥ 40 en una copia local de la pieza.
- fx_01 r2c2 y fx_08 r1c3 · ROTULOS «15 REGLAS · UNA SOLA VIDA» / «SUSCRÍBETE · COMPÁRTELA»: amarillo con sombra suave, sin contorno; el primero va sobre el pergamino amarillo (bajo contraste, §R72). Arreglo: contorno negro ≥ 6 px o placa oscura detrás; o color blanco con contorno.
- promesas_03 #35 · 5:12.8 · toma P11 «Bloqueo»: el pergamino tiene texto gris de ~6 px, ilegible; es la promesa #14 «el bloqueo de 24 h». Arreglo: el `lev(H.bloqueo…)` está dentro del hueco de la toma y se cae → pasarlo a capa anclada (`fx_anclas("P11", …)`) o poner «24 H» grande en el pergamino de la toma.
- promesas_02 #14-#16 · 2:00-2:19 · toma P14, tooltip «Autosuficiente / Sin correo / Sin casa de subastas / Sin comercio»: rojo oscuro de ~7 px sobre placa negra; en #16 aún más chico. Arreglo en la toma: fuente ×2 y crema/blanco en vez de rojo.
- promesas_08 #95-#96 · 14:52-15:03 · `respiración y fatiga`: «VIDA» crema sobre verde vivo (40,170,50) apenas contrasta. Arreglo: en `_barra` (mg_hardcore.py) borde=4 o letra negra cuando la barra es verde.
- fx_03 r5c2-c4 / promesas_06 #62 · panel `rangos aguante`: «vida por cada punto» gris chico y «+50 %» blanco pisado por el verde. Arreglo: subtítulo crema ≥ 30 px; «+50 %» fuera de la barra, a la derecha.

## E. Promesas que no se ven en su cuadro (8 filas FALTA de promesas.md + 2)
- promesas_04 #43, promesas_05 #52, promesas_03 #34 · 6:34.9 / 8:00.1 / 5:05.0 · rótulos N.º 10, N.º 9 y N.º 11 (`rotN`, en E0+0,5) caen DENTRO de la toma (P10 empieza 392.9, P9 478.4, P11 303.0) → `_libre()` los borra: el espectador no ve el número. Arreglo: dibujar el «N.º n» en la capa anclada de cada toma (`fx_anclas("P10", …)`, como `_p9`), o arrancar la toma 3,9 s más tarde.
- promesas_02 #23 · 3:26.0 · «el comando /pvp» (promesa #9): el `dato /PVP` (330,760) cae dentro de la toma P13 (204-237.6) y se borra; en el mapa no aparece «/pvp». Arreglo: meterlo en `fx_anclas("P13", …)` o caja de chat «/pvp» dentro de la toma.
- promesas_07 #80-#82 · 12:37-12:55 · «el élite con su nombre» (promesas #31-#33): las `placa Hogger / Hijo de Arugal / Mor'Ladim · Tiritas` caen dentro de la toma P6 (755-784.9) y se borran; el mapa enseña un gnoll y dos manchas rojas SIN nombre. Arreglo: placas en la capa `fx_anclas("P6", …)` ancladas al modelo, o placas dentro de la toma.
- fx_03 r3c3 / promesas_05 #54-#55 · 510.6 s, 8:14.7, 8:27.7 · capa `anclas P9 cifras de muertes`: solo X y la ruta; el sello «≈ 45 000 MUERTOS» (_p9) dura 4 s en T("casi cuarenta y cinco mil") y ningún cuadro lo atrapa. Arreglo: dur 6.0 y comprobarlo con `FAB_FX_FINAL=1 fab.py <v> fx hoja` en T45+1 s; si el ancla «cifra» no existe en P9.anclas.json no sale nunca.
- promesas_02 #13 · 1:50.8 · «el modo autosuficiente» (promesa #5): a +2 s es clip de Ventormenta; el `sello AUTOSUFICIENTE` (1300,380) también cae en la toma P14 (112.2) y se borra. Arreglo: el tooltip de la toma debe entrar en el primer segundo de P14.
- fx_02 r3c3 / promesas_03 #28 · Mak'gora casi invisible (ver D).
- promesas_09 #98 / fx_06 r3c1 · 15:23.2 · p4_5 «aguas profundas»: el panel sigue en RESPIRACIÓN + VIDA, la barra FATIGA no ha entrado (marca 0 = T("aparece otra barra, la de fatiga")). Arreglo: comprobar que esa frase existe tal cual en el guion; si no, el `T()` cae lejos → usar T("Y ojo con las aguas profundas")+2.

## F. Clip que no cuadra con la voz / dato (4)
- fx_07 r1c3-r2c1 / promesas_10 #110 · 1033.9-1044.2 s · `sello MINERO KÓBOLD` y `dato TRAMPERO DEFIAS: 40 000+` salen sobre el clip de WENDIGOS (Guarida Grisácea), y `dato WENDIGO: 35 000` sale sobre el clip de Teldrassil (Lord Melenas). Arreglo: sello minero dur 4.4 → 3.6 (que acabe antes del corte a scene-121); en scene-121 poner primero un tramo de Trampero Defias (Páramos de Poniente) y luego el wendigo (§R69).
- fx_07 r4c1 · 1104.6 s · `sello EL SUELO` sobre un clip cuyo aviso dice «… slain by Southsea Cannoneer» (muerte por PNJ, no caída). Arreglo: otro tramo de scene-129 sin ese aviso, o una caída real.
- fx_06 r5c1-c2 · 999-1000 s · `veredicto sesenta niveles por culpa del router` sobre un clip con «…the Tauren Warrior drowned at lvl 25» (ahogado, punto anterior). Arreglo: tramo sin el aviso de ahogado.
- promesas_11 #124 vs fx_08 r1c4 · `dato QUÉ CLASE LLEVAS AL HARDCORE` entra en 19:40 (durante «suscríbete», junto al rótulo SUSCRÍBETE) y no en cierre_1 «Cuéntame en los comentarios…» (19:31.5). Arreglo: en=T("Cuéntame en los comentarios").

## G. No-gameplay / defectos del clip (7)
- promesas_02 #17 (2:28.1, scene-018) y promesas_06 #64 (9:54.3, scene-070): en el centro del clip hay una NOTA ADHESIVA de Windows («Simply find 1 linen cloth to craft 1 linen bandage.»). Arreglo: otro tramo del mismo video o recortar/purgar ese clip (§R71).
- fx_07 r1c1-c2 / promesas_10 #109 · 1019-1024 s (scene-119/120): barra de título blanca de Windows «World of Warcraft» con botón X arriba. Arreglo: recorte de 12 px arriba (crop) o reescalar 1.02.
- fx_05 r4c4 (818.1 s, scene-096/098), promesas_11 #124 (19:33.5, scene-137), fx_01 r3c1 (55.7 s, scene-007): mapa del mundo con franjas negras laterales (detector: 12,5 % izq/der también en scene-013, 021, 126). Arreglo: zoom 1.15 o tramo sin franjas; en 19:33.5 además no hay barra de lista.
- detectores.json: CONGELADO scene-021 0-4.3 s (fx_02 r1c3-c4, 176 s, mapa quieto), scene-097 6.0-8.2 s, scene-013 desde 5.6 s. Arreglo: recortar esos tramos o cambiar `desde`.
- fx_06 r4c1 · 966.4 s (scene-113): nombre azul enorme «Etechwizlive» en el centro (marca de streamer). Arreglo: otro tramo.
- fx_01 r3c2 · 65.7 s · `pegatina o_reencarnacion` entrando: rectángulo amarillo con manchas negras (la revelación parece imagen rota); fx_05 r1c1 · 693.9 s la carta de `o_escudo_divino` entra en bloques tipo glitch. Arreglo: entrada sin el efecto de bloques (peg_anim «rebote» o «sello»).
- fx_02 r1c3 / promesas_02 #19 · scene-021: el clip enseña el mapa de Kalimdor con UI ajena encima, a mitad de la respuesta a Javier; además congelado (ver arriba).

## Comprobado y BIEN
- Las 7 tarjetas de comentario muestran al autor que nombra la voz: javierfuentesrodriguez7045, Tu.gnomo.favorito, Binchilling575, ValentinCabreraDelgado, shukenzeleider, Rykant, Maironqt. Ninguna tapa la barra de la lista ni una cara.
- Sin tofu (cajas de glifo) en ningún texto; «≤», «≈», «·», «…», «ª», «º» salen bien.
- Ningún clip de WoW moderno/retail evidente; HUD clásico en todos. Ningún cuadro negro.
- Pegatinas por identidad: Pisotón de guerra (pezuña) y Escudo divino (spell_holy_divineintervention, ícono de Classic) son los correctos aunque a 640 px el de Escudo divino parece una lupa.

## Conteo
Cortes de borde 8 · solapes 6 · sellos sobre caras 5 · legibilidad 7 · promesas no visibles 7 (cubren las 10 FALTA de promesas.md) · clip ≠ voz 4 · no-gameplay/defectos de clip 7 → **44 líneas**.
