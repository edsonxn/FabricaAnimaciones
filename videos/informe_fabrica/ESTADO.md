# Por qué tarda tanto un video (informe interno, 90 s) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: NINGUNO — informe para el usuario (no se sube a YouTube) · pedido el 3-dic-2026
- estilo: infografía de fábrica plana por código (kit `pix.py` copiado de `mods_ia_fusion/` + `fabrica.py`) · horizontal 1920x1080
- etapa: ENTREGADO ✅ 3-dic 16:50 · `salida/informe_fabrica_MASTER.mp4` (1:49, 25 MB) + `.srt` · verificar OK
- siguiente: nada (solo si él pide cambios: `escenas.py` → `fab.py informe_fabrica video --tramo a-b` → `final`)

## Sesiones (UNA sesión directo al MASTER)
- 3-dic: el usuario pidió un video sencillo en 2D (~90 s), muy visual y con poco texto, que explique con el último Warcraft cuántos procesos hay, cuántos hace Claude, cuántos tokens gasta cada parte, qué hace el procesador y cuánto tarda, como línea de tiempo. «Cuando acaben las producciones actuales… o si ya puedes arrancar con los datos que tienes, adelante.» → se arranca ya; el render espera a que la PC esté libre.
- alias: «el informe», «el de por qué tarda un video», «el informe de la fábrica»
- leer al empezar: este ESTADO.md · `guion.py` (docstring = fuentes de los datos) · `datos_tokens.json`

## Datos (caso `wow_ajustes_macros`, 30-nov-2026, 08:25 → 16:46 = 8 h 21 min)
- Tú: 3 mensajes (08:25, 08:30, 14:33 «mejor en español»).
- Claude jefe 291 pasos · ayudantes: investigación 08:34-08:50 · pegatinas 08:58-09:03 · clips 09:12-12:05 (190 clips) · animaciones 09:13-09:28 · efectos 10:17-11:34. Compactó 2 veces (09:04 y 13:42).
- Tokens (escritos / procesados / USD API): jefe 172 k / 57,0 M / 20,75 · clips 190 k / 50,5 M / 20,58 · efectos 156 k / 26,8 M / 12,10 · investigación 56 k / 8,8 M / 4,04 · animaciones 77 k / 6,8 M / 3,83 · pegatinas 21 k / 4,2 M / 1,84 · TOTAL 673 k / 154,2 M / 63,13.
- PC: voz Applio 08:57-10:15 (186 frases) · descarga de clips 10:23-10:36 (239 archivos, 1,2 GB) · chequeo 12:41-12:47 · música+sfx 12:47-12:49 · efectos 12:49-13:43 · mezcla 13:43-13:47 · render 13:47-14:01 FALLÓ (RAM) · fila 14:02-15:18 · render 15:18-16:13 (49 012 cuadros) · final 16:13-16:17 · verificar 16:17-16:21 · subir 16:21-16:28 · monetización (Claude en Studio) 16:28-16:46.

## Hecho (antes «En curso»)
- 3-dic 16:33-16:47: video + final + verificar en la fila (`turno.py` → `_render.log`; render ~14 min). Cuadros del MASTER revisados (6 escenas OK). Entregado en el chat + aviso por voz. Duró 1:49 y no 90 s: la voz sola son 97 s.
- Lección: este informe (código 2D, sin Flow ni clips) tardó ~2 h de punta a punta (14:58 → 16:50); lo largo fue escribir las escenas y la hoja, no la PC.
- 3-dic: voz ElevenLabs ✅ (Alberto, 138 créditos, 91,3 s) · idioma_voz OK · `seleccionar` rechazó `cierre_0` solo por «Claude»→«Cloud» (CER 0,03) → `CER_MAX_POR_FRASE` + seleccionar/tiempo otra vez en la fila (`turno.py` → `_sel2.log`).
- ◐ `fabrica.py` (kit: personajes TÚ/CLAUDE/PC, carriles del día, íconos) + `escenas.py` (cuadro(t) de las 6 escenas, anclas `A()` a palabras, `eventos_sfx`) escritos; `_hoja.py --prov` = hoja con línea de tiempo provisional (sin Whisper). Material real: `img/miniatura.jpg`, `img/clips_tiles.png` (180 clips reales, sin Overgear), `datos_contexto.json` (cuaderno por paso).
- 3-dic ~16:30: `timeline.json` real (109,5 s; todas las anclas encontradas) · hoja revisada y corregida · música = biblioteca `sopa_instantanea__lyria_tramo4` · sfx (5 biblioteca + 13 ElevenLabs, 87 créditos) · mezcla −14 LUFS ✅ · video/final/verificar EN LA FILA (`turno.py` → `_render.log`).

## Falta
- [x] voz · seleccionar · idioma_voz · tiempo · fabrica.py + escenas.py · hoja · música · sfx · mezcla · video · final · verificar · entregar
