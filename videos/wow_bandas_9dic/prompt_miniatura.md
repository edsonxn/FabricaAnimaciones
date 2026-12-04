# Miniatura — wow_bandas_9dic (2-dic-2026, Flow Nano Banana 2.1, Imagen 16:9 x2, Chrome)
Concepto: ONYXIA (ganó la A/B de wow_errores_60 por 10,5 puntos) saliendo de su cueva + el gancho del video (el Amuleto Pirodraco
que deja a medio grupo afuera) + «3 BANDAS» y «9 DIC». Distinta de la B de errores_60 (aquella: «¿LISTO? NIVEL 60» + marcos de banda).
Proyecto Flow: https://flow.google.com/project/e2c946ad-b54a-4f37-8403-e8782e2d0325 · ingrediente: wow_errores_60/miniatura_ing/ing3_onyxia.jpg
(Clipboard.SetImage + Ctrl+V). Descarga: fetch(img.src) → blob → <a download> (con «=s0» da 400).

```
YouTube thumbnail 16:9 for a World of Warcraft Classic video about the three new raids that open on December 9. Keep the exact in-game World of Warcraft Classic graphics of the ingredient (game screenshot look, painted textures, in-game model); NOT a 3D animated movie, NOT Pixar, NOT clay, NOT cinematic CGI, NOT modern retail WoW. MAIN CHARACTER = image 1: the real in-game black dragon Onyxia, exact same in-game model, HUGE, filling the right half of the frame, flying out of a dark volcanic cave mouth toward the camera, wings spread, jaws open, orange fire glowing in her mouth, lava light from below. BACKGROUND: a dark swamp at dusk with a giant cave entrance in a rocky hill, embers in the air. On the left, a glowing World of Warcraft style golden amulet with a red-orange gem, hanging on a chain, with a sparkle. TEXT (...), exact: on the left, huge yellow (#FFE21E) "3 BANDAS" on one line, and under it a red rounded badge with big white text "9 DIC". At the top left, one line of red World of Warcraft error-message text with black outline, exactly: "¡Te falta el amuleto!". No logo, no watermark, no other text...
```
- `opciones/flow_0.jpg` ← **ELEGIDA** (letras grandes estilo WoW, Onyxia grande, amuleto dorado) · `flow_1.jpg` (texto más chico).
- `salida/miniatura.jpg` = flow_0 a 1280x720.

## 4-dic-2026 · v2 (revisar-master #4 y #15: la miniatura repetía «3 BANDAS» y «9 DIC» del título; sin logo)
El usuario: «lo que veas más conveniente» → se queda el TÍTULO (fórmula «Las N … de WoW Forever» + la fecha que se busca) y cambia
el texto de la miniatura. Flow, mismo proyecto, Nano Banana 2.1 16:9 x2, ingrediente = `opciones/flow_0.jpg` (Ctrl+V), EDICIÓN:
```
Edit image 1, this YouTube thumbnail. Keep EVERYTHING else identical: the in-game black dragon Onyxia, the lava cave, the swamp, the golden amulet with the red gem, the red error-style text "¡Te falta el amuleto!" at the top left, the colors, lighting, framing and 16:9 format. Change ONLY the two texts on the left: replace the huge yellow "3 BANDAS" with huge yellow "ONYXIA" in the same World of Warcraft style letters, same size, same yellow (#FFE21E) and same thick black outline; and replace the white text "9 DIC" inside the red rounded badge with white "VUELVE" (same red badge, a bit wider if needed). Exact spelling: ONYXIA and VUELVE. No other text, no logo, no watermark.
```
- `opciones/onyxia_0.webp` ← **ELEGIDA** (placa más grande) · `onyxia_1.webp`. Logo real `pegatinas/logo_wow_forever.png` pegado
  con PIL arriba a la derecha (230 px, sombra suave): el logo SÍ se pega con PIL; el texto lo escribe Nano Banana.
- `salida/miniatura.jpg` = v2 (1280x720). La v1 quedó en `opciones/miniatura_3bandas_9dic_2dic.jpg`.
- Chrome no pudo tomar capturas de Flow (la página nunca llega a «idle» con la CPU llena por otro render): todo se hizo con
  `javascript_tool` (focus del editor, clic en arrow_forward por coordenadas de getBoundingClientRect) + `key ctrl+v` + `type`.
