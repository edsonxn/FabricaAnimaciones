# 20 MAZMORRAS de WoW Forever y lo que ESCONDEN — Crónicas de Warcraft (`wow_mazmorras_secretos`)
Hueco: **jue 7-ene-2027 9:00** (`--publicar 2027-01-07T15:00:00Z`). Estilo SECUENCIA YT + Kit Atlas; copiar de `videos/wow_atajos/`. ~23 min (R91). Bilingüe (R90): voz EN después.

## En curso
- ◐ **1-ene 21:13:** había DOS descargadores a la vez (otra sesión con `mc_mitos_reales`): `_baja_todo.py` ya espera al otro y respeta 80 min tras tres rechazos.
- ◐ **1-ene 20:50 · CLIPS:** YouTube rechaza casi la mitad de los intentos (2-3 videos por hora). La descarga va en cadena con `python -X utf8 videos/_baja_todo.py > videos/_baja_todo.log` (segundo plano; un solo descargador): primero un video por puesto de Tamriel, Yermo y mazmorras, y luego el segundo ángulo (`_tramos2.txt`). Si la PC se suspendió, volver a lanzarla con `--ya` y comprobar antes que no haya otro `_bodega.py` vivo.
- **1-ene 20:19:** miniaturas ✔ miradas (principal «NUNCA LO VISTE», 5 idiomas, 2 alternas). Antorcha de Ribalimpia CONFIRMADA en Wowpedia («using a torch on the wall in the right prayer room behind the altar»); falta solo verla en clip. ◐ Tomas 3D encargadas al director de atajos (agente `a24505eedac83fda1`, `atlas/`); tras sus hojas, revisor aparte antes de dibujar.
- ✔ **1-ene 20:17 · MINIATURAS (agente de Flow):** TERMINADAS, nada subido. `salida/miniatura.jpg` «NUNCA LO VISTE» (Ribalimpia asomado tras la antorcha, p16) + `miniatura_{en,pt,ru,id,ar}.jpg` · A/B solo en español: `miniatura_ing/atlas_a.jpg` «ABRE UN JEFE» (Atlas a la vista, p1) y `miniatura_ing/alterna_b.jpg` «¿LO BORRASTE?» (Arugal y el Tomo oscuro, gancho). Si en el clip la antorcha de p16 NO abre el cuarto, la principal pasa a ser `alterna_b.jpg`. Flow: https://flow.google.com/project/c9c099f5-e666-4be7-9ddd-28577addcc85
- **1-ene 20:05 · EFECTOS ✔ escritos y vistos en hoja** (`efectos.py`, 212; `fx --seco` limpio, sin sonidos por generar; `previews/fxs_1-5.jpg`). Kit nuevo `nucleo/mg_mazmorras.py`. Encimes que quedan: vikingos (747-758) y lista del cierre (1383-1391), a propósito. Huecos de 7-9 s: 136, 570, 622 y 1059 (remates sobre clip). Sigue: clips (tras Tamriel y Yermo) → 6 tomas 3D → `promesas.md` → `fx hoja` → mezcla.
- **1-ene 17:47 · Idioma de la voz EN ✔:** 128 frases, 1 aviso (p4_1 «Gillijam's Isle», p=0,78) = nombre propio, falsa alarma.
- **1-ene 16:20 · VOZ EN ✔** 128/128 y `youtube.json` ✔ (6 idiomas); falta mezclarla. OÍR en inglés p1_5 y p1_8 («Lyn the Ignored» pegado) y p1_3 («Grave Knight»); si suenan mal, regrabar. Si cambia la música o `CREDITOS`, volver a correr `_youtube.py`.
- ◐ [1-ene 15:37] Voz 128/128 ✔, `tiempo` y `beats` ✔ (1 416 s). EN MARCHA: textos y voz EN (agente de doblaje). Sigue: clips (tras Runa, Tamriel y Fallout), 6 tomas 3D (cuando acabe uno de los dos directores), efectos (≥ 3 nuevas), miniaturas.
- ◐ (1-ene 14:36) Voz grabada (128); en la fila `seleccionar` + idioma (`_sel.log`): revisar si trae excepciones CER/TAIL heredadas. `_tramos.txt` escrito (34 videos); faltan por buscar p18 y segundos de p17 y p3. Bajar después de Tamriel y Yermo. Sigue: `tiempo`.
- ◐ 1-ene 13:20: dossier ✔, guion ✔ (23 escenas, ~3 260 palabras), comentarios libres ✔, voz grabándose (`_voz.log`).
- Sigue: `seleccionar` + `idioma_voz` (turno) → `tiempo` → `_tramos.txt` y clips del §3 del dossier (ninguno visto; antes `fab.py banco buscar`; cero fotos de relleno, R92) → 6 tomas 3D («# ATLAS:» en `guion.py`: gancho, p19, p17, p14, p13, p8) → ≥ 3 animaciones nuevas → fx, mezcla, chequeo, MASTER.
- Comprobar EN CLIP antes del MASTER: antorcha de Ribalimpia (p16, heJsemraX9Y 2:50), reja del Bancal (p9), Vaelastrasz (p10). Si no coincide, se corrige la frase.
- El 3-ene releer comentarios: solo hay UNA crítica fresca; si llega otra buena, se agrega una frase.

## Decisiones sin el usuario
- Tema con datos (`canales/formula/cronicas_warcraft.md`, bloque 1-ene). Sin Overgear: no hay campaña activa.
- No se nombra la insignia de Alcaz ni se lee la Nota perfumada.

## Animaciones nuevas
Kit `nucleo/mg_mazmorras.py` (prueba: `python nucleo/mg_mazmorras.py` → `videos/_kit_mazmorras.jpg`):
- `porton` (título de cada puesto en piedra) · `muro` (pared que se abre con antorcha o retrato) · `doce` (12 puertas y estatuas que despiertan) · `planta` (planta que come y suelta premios) · `copias` (las Jandice falsas) · `junta` (piezas que se unen) · `pasillo` (orden de las celdas de Alcaz) · `estatuas` (orden de Atal'Hakkar) · `libro` · `repisa` (botín) · `etiqueta`.
