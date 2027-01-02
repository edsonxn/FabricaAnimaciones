# 20 cosas que NUNCA debes hacer en Fallout — Radio Yermo (`fo_nunca_20`)
Hueco: **mié 6-ene-2027 12:05** (`--publicar 2027-01-06T18:05:00Z`). Estilo: SECUENCIA YT + Kit Atlas Pip-Boy; copiar de `videos/fo_misiones_crueles/`. ~25 min (R91). Bilingüe (R90): voz EN después.

## En curso
- ◐ **1-ene 21:13:** había DOS descargadores a la vez (otra sesión con `mc_mitos_reales`): `_baja_todo.py` ya espera al otro y respeta 80 min tras tres rechazos.
- ◐ **1-ene 20:50 · CLIPS:** YouTube rechaza casi la mitad de los intentos (2-3 videos por hora). La descarga va en cadena con `python -X utf8 videos/_baja_todo.py > videos/_baja_todo.log` (segundo plano; un solo descargador): primero un video por puesto de Tamriel, Yermo y mazmorras, y luego el segundo ángulo (`_tramos2.txt`). Si la PC se suspendió, volver a lanzarla con `--ya` y comprobar antes que no haya otro `_bodega.py` vivo.
- ✔ **1-ene 20:06 · MINIATURAS (agente de Flow):** TERMINADAS, nada subido. `salida/miniatura.jpg` «NO TE SIENTES» (Dean Domino y la silla vacía con la bomba) + `miniatura_{en,pt,ru,id,ar}.jpg` · A/B: `miniatura_ing/atlas_a.jpg` «NO ES UN JUGUETE» (Atlas a la vista) y `miniatura_ing/alterna_b.jpg` «EL CUARTO NO» (Dara Hubbell y el cuarto núcleo). Flow: https://flow.google.com/project/c9c099f5-e666-4be7-9ddd-28577addcc85
- **1-ene 19:40 · EFECTOS ✔** `efectos.py` (0 encimes reales, `fx --seco` limpio, cada pieza vista en `previews/fxs_1-4.jpg`), pegatinas reales ✔ (`_pegatinas.py`), 8 comentarios cotejados ✔. Faltan: cuadros y revisor de las 6 tomas (agente a9997bddc44a75e7d), clips (tras Tamriel), miniaturas, sonidos de `atlas/sonidos/` a `sfx/`, música, mezcla, voz EN, chequeo, MASTER.
- **1-ene 17:46 · Tomas 3D devueltas al director:** 13 ERROR de chequeo (3D grande 20,1 % del video, tramos de hasta 60 s). No hay excepción: fo_misiones_crueles cumplió con 2,9 %. Debe bajar a ≤ 8 % y tramos ≤ 14 s, volviendo al mapa original. Después, revisor aparte.
- **1-ene 16:20 · VOZ EN ✔** (idioma comprobado 17:27; p6_5 «Quema Ruedas» = falsa alarma) 139/139 y `youtube.json` ✔ (6 idiomas); falta mezclarla tras la original. Las citas de New Vegas en inglés son traducción nuestra del español: NO rotularlas como cita literal en la versión inglesa. Al llenar `CREDITOS`, volver a correr `_youtube.py`.
- ◐ [1-ene 15:37] Voz 139/139 ✔ (p4_6 cambió a «Buscó tesoros toda su vida…»), `tiempo` y `beats` ✔ (1 516 s). EN MARCHA: tomas 3D (agente a9997bddc44a75e7d → `atlas/ESTADO_ATLAS.md`), textos y voz EN (agente de doblaje). Sigue: clips (tras Runa y Tamriel) → efectos (≥ 3 nuevas) → miniaturas.
- ◐ (1-ene 14:36) Voz grabada; `_sigue.sh` regraba p20_2 y p4_6 y oye 14 alarmas de idioma (`_sel2.log`). `_tramos.txt` escrito (34 videos), `_bodega.py` y `asignar_clips.py` copiados: bajar DESPUÉS de los de Runa y Tamriel (un solo descargador). Sigue: `tiempo`.
- ◐ 1-ene 13:15: dossier ✔ (`dossier.md`), guion ✔ (23 escenas, 3 495 palabras), `yt repetidos` OK, voz grabándose (`_voz.log`).
- Sigue: `seleccionar` + `idioma_voz` (turno) → `tiempo` → `_tramos.txt` y clips del §3 del dossier (ninguno visto; antes `fab.py banco buscar`; CERO fotos de relleno, R92) → 6 tomas 3D (§7: p20, p18, p16, p14, p12, p10; todas con «# ATLAS:» en `guion.py`) → efectos (≥ 3 animaciones nuevas) → fx, mezcla, chequeo, MASTER.

## Decisiones sin el usuario
- Tema y título con datos (`canales/formula/radio_yermo.md`, bloque 1-ene). Se recortó de 28 a ~25 min.
- Fallout 3 y 4: diálogos contados con traducción nuestra, NUNCA rotulados como cita oficial. New Vegas: cita textual permitida.
- Rachel: solo «murió en Bradberton»; no mostrar el cuerpo.

## Animaciones nuevas
(pendiente)
