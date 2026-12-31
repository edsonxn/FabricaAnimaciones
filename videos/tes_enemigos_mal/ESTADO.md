# 15 enemigos de Skyrim que llevas AÑOS matando MAL — ESTADO
- canal: cronicas_tamriel · meta: jue 31-dic-2026 12:06 CDMX (18:06Z; ≥ 72 h desde tes_seguidores_nunca). Si no llega bien hecho, vie 1-ene
- estilo: secuencia_yt + Kit Atlas 20-30 % al inicio → doc: docs/estilo_secuencia_yt.md § Tamriel
- etapa: guion escrito, voz generándose
- siguiente: seleccionar → idioma_voz → tiempo → beats; en paralelo Gavilán con las tomas Atlas

## Sesiones
- alias: «continúa el video enemigos de Skyrim» / «enemigos mal»
- vista previa: no; directo al MASTER (§R79)
- leer al empezar: guion.py (encabezado), investigacion.md, atlas/PLAN.md
- lo abrió la sesión coordinadora local_b2947d08 (29-dic; Edson: «arranca expediente tambien y tamriel»)

## Decisiones sin el usuario (§R79)
- 29-dic · TEMA «matando MAL»: haces MAL 21,4 mil y nivel MAL 28,9 mil en 4 d; fuera, «You're Fighting Draugr WRONG» ×4,7; lo pidió @pablo1245. No es la tercera lista seguida de personajes NUNCA. Descartados: edades, límites, hechizos, voces por raza (siguen en la fila).
- 29-dic · N.º 1 el dragón: el enemigo que todos han matado muchas veces, y casi siempre de frente.
- 29-dic · en el n.º 11 se desmiente el rayo contra los enanos: la esfera tiene 0 de resistencia al rayo y 0 al fuego, 25 a la magia, 100 al hielo y al veneno.
- 29-dic · promo final Radio Yermo (el anterior llevó Runa Caída). Sin patrocinador.
- 29-dic · tomas Atlas con UN subagente Opus (Gavilán) y revisor aparte.
- Comentarios: 6 gracias + 3 críticas con burla (Gotik, Gavy, Ozzymandiaz), `yt repetidos` OK. Queja repetida: la voz; no se cambia sin preguntar.

## Animaciones nuevas
Nueve en `nucleo/mg_tes.py` § tes_enemigos_mal, probadas en `_prueba_mg.py` (`previews/_mg_*.jpg`):
`bestiario` (firma: una página por puesto con la criatura saliéndose del papel) · `tablon` (gancho) · `una_de_diez` (p8) · `oido` (p7) · `vuelve` (p4) · `escaner` (p3) · `rebote` (p2) · `desde_arriba` (p1) · `cazados` (cierre, para captura)

## En curso
- ✔ 09:10 VOZ CERRADA (100/100, idioma limpio), `timeline.json` DEFINITIVO 814,4 s (13:34), `beats.json` 107 beats con cortes en «Número N» (`_cortes.py`; NO volver a correr `beats`), `busquedas.json`, música OST armada, `fx --seco` 83 efectos anclados
- ◐ bajando 107 clips (`previews/_bajar.log`; seguir con `fab.py tes_enemigos_mal bajar`) → `nucleo/texto_clips.py` + hojas de 3 cuadros
- ✔ `efectos.py` escrito (83 FX), `_promesas.py` (63), `_lista_busq.py` (100), `_youtube.py`, música `audio/ost` + `armar_musica_ost.py` (faltan correr con el timeline)
- ✔ 08:50 MINIATURAS (Flow, Nano Banana 3, cuenta Edsonxn, proyecto 2f23660a; ingredientes sueltos en `miniatura_ing/subir/`): `salida/miniatura{,_en,_pt,_ar}.jpg` y A/B con Atlas a la vista `miniatura_ing/atlas5/1_falmer.jpg` + `2_centurion.jpg`
- ✔ 6 frases regrabadas (p11_3 p1_2 p2_2 p8_5 p9_3 p7_1: sonaban a otro idioma o mal dichas; tomas viejas en `voz/_v1/`)
- ◐ Gavilán: reparto 3D listo (`pegatinas/*_3d.png`, `dragon_cenital.png`); tomas en `atlas/` esperan el timeline; pedidas `dragon_boca_3d` y `tu_espaldas_3d` para la miniatura

## Hecho
- investigación (investigacion.md, _uesp/), FÓRMULA VIGENTE 29-dic, guion

## Cierre
- miniatura: ingredientes sueltos en Flow; principal = Atlas a la vista
- [x] clips revisados · [x] fx hoja · [x] promesas.md · [x] chequeo · [x] MASTER + verificar
- [x] miniaturas ES/EN/PT/AR/ID · [x] subido y programado · [x] monetización + mid-roll · [x] pantalla final · [x] miniaturas por idioma · [x] prueba A/B
- [x] canales/cronicas_tamriel.json, BITACORA, lecciones

## Lecciones
- Pantalla final en segundos: plantilla «Importar del último vídeo» trae los 4 elementos en su sitio; solo cambiar el canal hermano y su mensaje. A/B: los file-input 3.º y 4.º de `find` son las miniaturas 2 y 3; luego «Ver experimento» → Guardar.
- El canal ya se traduce también a INDONESIO: hacer su texto y su miniatura junto con las demás (el candado lo pide al final y cuesta otra vuelta a Flow).
- Editar la miniatura EN en Flow pidiendo «change ONLY the text» conserva la escena: 40 s por idioma y 0 puntos. Revisar que el formato siga en 16:9 (vuelve a 9:16 al reabrir el proyecto).
- Miniatura por idioma en Studio SIN abrir ventanas: pulsar el NOMBRE del idioma → `find type="file"` → el ÚLTIMO de la lista es el de la imagen → `file_upload` → Actualizar. No hace falta pulsar «Añadir».
- Clip de personaje = leer el nombre que sale en el juego: el del vampiro decía Garan Marethi y la tarjeta Feran Sadri.
- Los golpes de las tomas Atlas llegan al nivel de la voz: `_VOL_BASE = .45`.
- La tarjeta de un comentario largo se recorta con «…» a la frase que lee la voz; si no, el ojo lee otra cosa.

### Checkpoint 10:00 (29-dic) · clips a mano
- `_fijos.txt` y `_fijos2.txt` (beat video segundo) = clips escogidos por storyboard; se bajan con `bash _fija.sh <lista>`. Luego: hojas de 3 cuadros de los 107 → OCR `nucleo/texto_clips.py` en turno → `fx hoja`.
- `tablon` fuera del gancho: tapaba la entrada de los 15 en `at_gancho`.
- Decisiones sin el usuario (§R79): madre fatua nunca de frente en 3D; tanda musical distinta a los 2 videos previos; miniatura principal = dragón, las de Atlas al A/B; media lista de clips automáticos cambiada a mano (algunos en 720p, porque son del enemigo exacto).

### Checkpoint 10:45 (29-dic) · clips cerrados
- Los 107 clips mirados en 3 cuadros. Listas `_fijos.txt` a `_fijos5.txt` = qué video y segundo. `scene-001` (falmer 4K) = 5,45 s limpios alargados ×1,45, porque a los 6 s sale un panel del mod: NO volver a bajarlo.
- at_p14 = toma de prueba con ✔ del revisor (2.ª ronda), en render. El resto va por la misma vía.
- En fila: OCR de clips + `fx hoja` (estado final). Sigue: arreglar lo que salga, `_base.sh`.
- ◐ **Checkpoint efectos (29-dic, tras la hoja `previews/fx_01-05`):** las fichas «bestiario» de 15, 14, 13, 12, 11, 9 y 5 pasaron al clip que sigue a su toma 3D (encima tapaban al guerrero); rótulos de número más abajo para no pisar la brújula del juego; `_QUITA` lleno (p13, p12, p8, p7: la toma ya dice lo mismo). `at_p14` aprobada y puesta. Sigue: `_base.sh` en turno.
- ◐ **11:20 base armada** (`salida/video_sin_audio.mp4`, con at_p14) y revisada entera en hojas. Clips cambiados a mano (`_fijos6.txt`): 33 (salía una gárgola en el vampiro), 77 (Farkas en el trol), 47 y 59 (menús abiertos). SFX nuevos del juego: oso y Fuerza implacable. **Tramos por rehacer** (además de las tomas que lleguen): 116-142 · 192-218.5 · 246-262 · 351-361 · 405-418 · 440-447 · 582-588.5 · 728-745 · 790-800. Comando: `bash _cierre.sh <rangos>`.
- ◐ **12:55 las 10 tomas LISTAS y aprobadas** (`APROBADAS` = todas); empalmes con los clips revisados. Sigue: `_choques.py` → `_cierre.sh` con todos los tramos.
- ◐ **13:00 cierre lanzado** (`_cierre.sh` con 14 tramos, log `previews/_cierre.log`): sale el MASTER. Si se cortó, repetirlo igual.
- ✔ **13:22 MASTER** (`salida/tes_enemigos_mal_MASTER.mp4`, 13:53 con pantalla final; CER .28 %, −14,3 LUFS). Sigue: verlo completo en hojas (`previews/_mas`), promesas, youtube.json, subir.
- ◐ 13:45 MASTER visto completo; 3 arreglos en camino (`_cierre.sh 190.5-196 245.5-258 362-375`): Feran Sadri real en el clip 33, bastón con fondo claro, tarjeta de Gotik con la frase que se lee.
- ✔ 13:44 MASTER con los 3 arreglos, comprobado. YouTube ya pide también **indonesio (id)**: textos ✔ en `_youtube.py`; falta `salida/miniatura_id.jpg` (Flow, proyecto 2f23660a, editar la EN: «JANGAN BEGINI» / «BERTAHUN-TAHUN SALAH»).
- ✔ 14:05 SUBIDO y PROGRAMADO jue 31-dic 12:06 CDMX: https://youtu.be/QHBtibHHAWU (títulos/descr. en-US, pt-BR, ar, id, .srt y miniatura ES puestos por la API). Studio: ✔ anuncios activados y cuestionario («Adecuado»), ✔ miniaturas id/en-US/pt-BR/ar (recargado). ✔ 14:20 mid-roll, pantalla final (desde 13:35; mejor opción, último, suscribirse, Radio Yermo) y A/B de 3 miniaturas, todo comprobado al recargar. **TERMINADO.** Al salir público (31-dic): comentario fijado y ver que la A/B diga «En curso…». Con la A/B armada, NO correr `yt aplicar` ni cambiar la miniatura.
- ✔ 31-dic 12:28 (solo lectura en Studio): público, A/B de miniaturas «En curso…», anuncios «Activada» con mid-roll marcado. **Comentario fijado: SIN publicar.** No había ningún texto anotado, solo el pendiente. Propuesta sin aprobar (espera a Edson): «Confiesen: ¿con cuál de los 15 llevaban AÑOS haciéndolo mal? Yo empiezo: apagaba la antorcha con los falmer. Que son ciegos. 🔦 Los leo todos, uno por uno.» Al publicarlo, cambiar antes al canal Crónicas de Tamriel: Studio abre con otro canal activo.

- ✔ 31-dic 12:35 COMENTARIO publicado y fijado como Crónicas de Tamriel (texto aprobado por Edson): «Confiesen: ¿con cuál de los 15 llevaban AÑOS haciéndolo mal? Yo empiezo: apagaba la antorcha con los falmer. Que son ciegos.» Público 12:06; A/B «En curso…». Nada pendiente.
