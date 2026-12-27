# The Spy Who EMPTIED a Guild in Albion Online — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: full_loot_stories (EN) · meta: primer hueco libre a las 12:00 CDMX cuando pase `verificar`
- estilo: Kit Atlas con piezas REALES de Albion (≥ 20 %, meta ~35 %) + clips reales + MG propias → canales/formula/full_loot_stories.md
- etapa: guion v1 (falta la escena `tape` con cifras leídas de la grabación)
- siguiente: leer valores en `_fuentes/eqms_kadpaTqgXf4.mp4` → cerrar `tape` → `python fab.py fls_fricks voz`

## Decisiones sin el usuario (§R79)
- El usuario eligió este tema (25-dic). Los hechos y su atribución: `investigacion.md`.
- Ladrón sin apodo y con «they»; nombres de jugadores tapados en la grabación de EQMS.
- Se suman dos historias al robo (experimento de SwoleBenji y robo grabado de EQMS) porque Fricks solo da ~6 min.
- Sin comentarios en pantalla: los que hay son del público de plastilina (§R18: nunca inventar).
- Atlas en sesión vinculada `gavilan-fricks`; su bitácora: `atlas/ESTADO_ATLAS.md`.

## Sesiones (plan de tramos · «continúa el video <alias>» retoma aquí · protocolo docs/sesiones.md)
- alias: «el robo del gremio», «el de Fricks», «el primero de Albion»
- vista previa: <¿ver el principio antes de seguir? p. ej. «tras el min 1», «cada tramo», «solo al final»; render: `python fab.py <v> video --hasta <s>`>
- leer al empezar: <archivos además de este ESTADO.md: guía del kit, plan de tomas…>
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | <guion, voz, tiempo + kit + escenas …> | ⏳ siguiente | <plan propuesto al usuario y elegido por él> |
| 2 | <cierre: sfx → mezcla → render → final → verificar → miniatura → youtube.json> | pendiente | |

## Decisiones del episodio (preguntadas al usuario al empezar)
- duración total: · puestos de la lista: · vía de Overgear (M+/raids/PvP/leveling):
- Runa/Tamriel: campaña de suscripción en el guion (cifra real, meta, ~75 %): docs/estilo_secuencia_yt.md § CAMPAÑA
- REGLA DE ORO: leer docs/estilo_secuencia_yt.md § REGLA DE ORO antes de `efectos.py` (todas las capas suman); `fab.py <v> chequeo` antes de renderizar

## En curso (26-dic, 15:05)
- ✔ voz 68/68, `idioma_voz` OK, `timeline.json` (502.86 s) y 63 beats · ✔ anclas de `efectos.py` (33 efectos, 26 sonidos) con `fx --seco`
- ✔ grabación de EQMS cortada a la voz con `cinta.py` (tapa nombres: etiquetas, chat, inventario; lee con ffmpeg, el salto de cv2 caía 4 s fuera) → beats 050-059 + `cinta_049.mp4`
- ✔ clips: 63 de 63 puestos y mirados (`monta.py` rearmó 31 con planos limpios; 021, 028 y 060 corregidos el 26-dic). `_fuentes/hls_*` son las descargas sanas de uTWY, 1EvS, 54OB y HKb8; las `of_` dañadas se borraron
- ✔ promesas: `promesas.md` + `previews/promesas_01..06.jpg` miradas SIN las tomas 3D; repetir la hoja cuando existan los renders
- ✔ `cinta.py`: sin las franjas negras de la grabación (imagen útil y=38..1020) y con la ventana «destroy the item» sobre la palabra «destroyed»
- ✔ `efectos.py`: las tomas 3D entran y salen en corte seco cuando su borde cae en un corte de clip o en otra toma
- ☑ al subir: prueba A/B de miniatura en Studio, normal + ≥ 1 con el Atlas a la vista (§R86): normal `salida/miniatura.jpg` contra Atlas `miniatura/atlas_en.jpg`
- ✔ hoja de animaciones `previews/fx_01.jpg` mirada: 20 cuadros finales, todos se leen
- ✔ sonidos de las tomas 3D conectados en `efectos.py` (leen `atlas/render/<T>_sfx.json`, vol ×0.55)
- ◐ cuadros de las 11 tomas VISTOS (26-dic 15:50): buen nivel; 9 notas enviadas a Gavilán (cofres quemados de blanco, saco que tapa al ladrón, hueco 18.9-21.9 s en T1, estandarte CL/AP…). Él corrige, pasa el revisor aparte y forma los renders, T1 primero
- ✔ 13 SFX generados (200 créditos, cuenta 3 de ElevenLabs) y mezcla `audio/final.wav`: -14.2 LUFS, voz 13.3 dB sobre música+efectos. Si cambian los `_sfx.json` de Gavilán: `_mezcla1.sh` otra vez (en turno)
- ✔ música: el tramo 1 empezaba casi mudo 8 s y dejaba el gancho sin música; recortado y pegado (original en `audio/_orig/`). Se rearma con `python ../../nucleo/lyria_tramos.py armar` desde la carpeta del video: `fab.py musica` NO la rearma aquí
- ☑ miniaturas (26-dic 16:27, Flow, Nano Banana 3, ingredientes sueltos con `ladron_cara.png`): normal en `salida/miniatura{,_es,_pt}.jpg`, Atlas en `miniatura/atlas_{en,es,pt}.jpg`; originales 2720 px y alternativas en `miniatura/flow/`
- ◐ renders 3D: T1, T3a, T3b, T4a, T4b, T5b y R hechos y MIRADOS contra la voz por Tlacuache (26-dic 16:45), nada que frene; T4b se repite solo por cabezas del ejército. Faltan T2a (en fila), T5a (aprobada), T2b y T6 (esperan ✔). Último cuadro se congela solo (`_VideoFx`). Los `_sfx.json` cambiaron a las 16:12: borrar `sfx/<T>_*.mp3` y repetir `_mezcla1.sh` cuando estén las 11. Gusto fino que se queda: en T3a (~16 s) DRAMATIZED pisa un momento el estandarte derecho
- ☑ listos `_hoja3d.sh` (promesas + hoja con 3D) y `_master.sh` (chequeo → fx → mezcla → video → final → verificar; exige las 11 tomas), los dos dentro de turno.py
- ◐ T2a se repite: el robado parecía desnudo (calzón color piel), pedida ropa interior oscura (26-dic 17:10); T5a y T4b definitiva vistas y buenas
- ✔ hoja con 3D (26-dic 17:23, `previews/promesas_01..03.jpg` y `fx_01.jpg`): letreros sin choques con las tomas; T2b vista y buena. Las 11 tomas tienen ✔ del revisor; para lanzar `_master.sh` faltan T6 (en fila) y T2a repetida (mp4 posterior a las 17:10; el de 16:54 es el viejo)
- ✔ T6 vista contra la voz (render 17:25) y buena; SOLO falta T2a repetida (mp4 posterior a 17:10) → mirarla y lanzar `_master.sh` en turno.py
- ☑ las 11 tomas 3D vistas y buenas (T2a definitiva 17:37)
- ◐ `_master.sh` en turno.py desde 26-dic 17:40 → `_master.log` (termina con LISTO_MASTER); si se corta, relanzarlo: `video_paralelo` es reanudable
- ☑ MASTER v1 (18:01, 8:23, -14.21 LUFS): imagen vista entera, 1 falla: en 5 salidas de toma 3D el empuje destapaba ~0.3 s del clip viejo → `FUNDIDO` 0 en scene-014/020/023/033/037 (efectos.py)
- ◐ en fila (26-dic ~18:15): `_oir.py` + `idioma_voz` (`_oir.log`) y `_arregla1.sh` (5 tramos → final → verificar; `_arregla1.log`, termina en LISTO_ARREGLO)
- ☑ MASTER v2 (26-dic 18:25): 5 cortes corregidos y vistos; Whisper sobre el MASTER 0.964 (diferencias = números en cifra) e `idioma_voz` OK
- ☑ (los 8 coinciden con el guion) `_oir2.py` (8 trozos dudosos de la mezcla, `_oir2.log`); si sale bien → `yt subir fls_fricks full_loot_stories private --publicar 2026-12-27T18:00:00Z` (dom 12:00 CDMX, primer hueco)
- ☑ SUBIDO 26-dic 18:38: https://youtu.be/D0W9LJIf3PI (privado, sale dom 27-dic 12:00 CDMX); idiomas es/pt aplicados
- ☑ Studio (26-dic 18:43), comprobado tras recargar: miniaturas es/pt, subtítulos en inglés publicados a mano (el token no tiene force-ssl), prueba A/B «1 BILLION GONE» vs «THE SPY TOOK IT ALL» guardada (empieza al salir)
- ☐ Pantalla final: SIN poner; YouTube exige ≥ 1 video o lista junto a «Suscribirse» y este es el único del canal. Ponerla al salir el 2.º video
- ☐ No correr `yt aplicar` ni cambiar la miniatura mientras corra la A/B
- ☑ revisar MASTER → subir y programar → miniaturas por idioma → prueba A/B → BITACORA y commit
- (hecho) renders de Gavilán → promesas con 3D → `chequeo` → `video` → `final` → `verificar`
- ✔ `cinta.py`: también tapa las pestañas con nombre de jugador en el menú del cofre; borrones de sobra sobre objetos quitados
- ✔ música propia de la biblioteca (got_joffrey 1-2, wow_tres_noches 1, 4 y 2) armada en `audio/musica.wav` · ✔ `_promesas.py` escrito, sin correr
- ◐ Gavilán: 11 tomas pasando a tiempos reales, con 5 bordes que pedí mover (T3a, T4a, T4b, T5a, T6); NINGÚN cuadro visto; su lote espera detrás de Tamriel
- Sigue: `medios` → `fx` y `fx hoja` (en `turno.py`) → promesas → tomas 3D → mezcla → `chequeo` → MASTER

## Hecho
- (guion, voz, beats, busquedas, clips bajados, armado... con cifras)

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
- Salir de una toma 3D con empuje (`slideleft`) destapa ~0.3 s del clip viejo: corte seco (`FUNDIDO` = 0) al terminar cada toma.
- Personaje robado = ropa interior OSCURA: el calzón color piel lo hacía parecer desnudo.
- Whisper sobre el MASTER inventa palabras: antes de rehacer voz, volver a oír solo los trozos dudosos.
- Subtítulos por Claude in Chrome: «Subir manualmente» deja un BORRADOR; hay que abrir «Editar subtítulos» → Publicar y confirmar que Studio diga «Se han publicado».
- ...

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO en el hueco del canal sin preguntar (regla 20-oct), miniatura y registrado (`canales/<alias>.json`, BITACORA)
- [ ] HALLAZGOS y mejoras documentados en el manual/estilo (ver CLAUDE.md «CIERRE DE VIDEO»)

## Avance 25-dic (21:40)
- Guion CERRADO (1134 palabras) y voz grabada (68 frases, Zane). `seleccionar`+`tiempo`+`idioma_voz`+`beats` en la fila de la GPU (`_sel.log`).
- Kit propio `nucleo/mg_fls.py` (hoja `previews/mg_fls_hoja.jpg`) y `efectos.py` escrito y anclado a palabras; falta `fx --seco` con `timeline.json`.
- Clips revisados a la vista: `banco_clips.md`. Sigue: `busquedas.json` con {url, desde} por beat y `bajar`.

## Animaciones nuevas
vaciado de cofres (valores medidos) · nota que se desenrolla · balanza de dos versiones · recompensa ×4/×10/×100 → 0 · trato con sellos de lacre

## Fila (26-dic)
- novela_ermitano pasa antes (aviso de la sesión «Novela wow», por orden de Edson). Nuestros trabajos se quedan formados; NO formar renders largos hasta que termine (calculan 26-dic tarde/noche). Gavilán avisado.
- Pendiente en la fila: `_sel2.log` (seleccionar + tiempo + idioma + beats). Al salir: `fx --seco`, `busquedas.json`, `bajar`, avisar a Gavilán que ya hay `timeline.json`.

## Idiomas y voz en español (26-dic, noche)
- ✔ YouTube dobló solo a de-DE, es-US, fr-FR, hi, id, it y pt-BR. El doblaje vive en «Español (Estados Unidos)» y «Portugués (Brasil)», NO en «Español»/«Portugués»: ahí también van título, descripción y miniatura (puestos y comprobados tras recargar; el título automático decía «VACÍO un gremio»). de/fr/hi/id/it salen con la miniatura inglesa.
- ◐ Pista propia en español (pedido de Edson: «la voz de español hazla con elevenlbs y subela como pista»): `doblaje_es/` (receta de nfl_philly_special), voz Damián, 68/68 frases caben, 1 283 créditos (cuenta 3). Mezcla y Whisper en turno: `doblaje_es/mezcla.log` → `salida/fricks_audio_es.m4a`. Falta: Studio > Idiomas > Español > Audio > Añadir > Publicar; con la nuestra «Publicada», «Dejar de publicar» el automático de es-US (reversible; no eliminar).

## En curso · v2 (26-dic 21:15, pedido de Edson)
- ✔ D0W9LJIf3PI privado y SIN fecha (API tarda ~20 s en reflejarlo). No borrarlo sin su sí.
- ◐ Ajolote (`ajolote-albion`): 2 rondas al kit de Albion → `videos/_kit_atlas3d/ajolote/2026-12-26_albion/COMO_USARLO.md`. Edson aún no dice qué errores vio: si los dice, pasárselos.
- ☐ Míos (edición): letrero «THE DEAL» y panel de préstamo aparecen vacíos (5:42, 5:54); paneles que tapan el clip; clips oscuros 7:18-7:36 y 8:00.
- ☐ Después: rehacer tomas con el kit nuevo → fx, mezcla, MASTER, verificar → voz ES (`doblaje_es/`; repetir `mezclar.py` si cambia `fx.wav`) → subir con enlace nuevo, miniaturas también en es-US y pt-BR, pista ES, A/B nueva.
- ✔ Voz ES: mezcla −14,4 LUFS, 502,86 s, idioma OK 68/68; regrabadas note_0, world_5 y test_7 por dudosas (viejas en `doblaje_es/voz/_v1/`). La mezcla `salida/fricks_audio_es.m4a` es de la v1: repetir `doblaje_es/_todo.sh` en turno con el `fx.wav` de la v2.
- ◐ 26-dic 22:00 · **Kit nuevo listo** (`videos/_kit_atlas3d/ajolote/2026-12-26_albion/COMO_USARLO.md`); Gavilán (sesión local_42b3cf85) rehace las 11 tomas con `vestir.viste`, mismas duraciones; la v1 queda en `atlas/render/_v1/`.
- ✔ **Paneles (`nucleo/mg_fls.py`):** ya no salen vacíos, crecen con cada dato (nota, balanza, trato); `vaciado` = franja arriba que deja ver la grabación; `recompensa` = franja abajo con torres a escala (1 moneda = 1 equipo) y «SETS RETURNED: 0» 1,6 s más.
- ✔ **Clips oscuros:** 014, 025-027, 031, 035, 036, 040, 050-059 y 061 más claros (`monta.py` LUZ, `cinta.py` gamma por tramo DESPUÉS de tapar nombres; comparado contra `medios/_v1/`: nada destapado).
- Sigue: ver esos clips → esperar las 11 tomas → `_master.sh` → `doblaje_es/_todo.sh` → subir con enlace nuevo (D0W9LJIf3PI se queda privado, sin borrar).
- ✔ 22:06 · **Nombre del jugador** que asomaba sobre «Inventory» y «Army Crate» en la grabación (venía así en la v1, nunca pública): borrado con inpaint en `cinta.py`, mirado cada 0,5 s. `scene-047` recortada sin su fundido a negro.
- ✔ 22:44 · 11 tomas v2 de Gavilán (miradas en hojas, revisor aparte ✔) + MASTER v2; 22:51 · remate de T2a/T2b (nombres encimados) con `_remate.sh`; `verificar` y candados OK; doblaje remezclado con el `fx.wav` nuevo (−14,4 LUFS, 502,86 s, 68/68).
- ✔ 23:00 · **SUBIDO CON ENLACE NUEVO: `6VpzjE974oc`**, privado, programado mar 29-dic 12:00 CDMX. Studio: 4 miniaturas de idioma, subtítulos EN «Se han publicado», A/B guardada (arranca al salir), pista ES publicada y PROCESANDO.
- ✔ Pista ES «Publicada» (comprobado 26-dic 23:35). ☐ El doblaje automático de es-US sigue «Procesando…»: cuando salga el doblaje automático en es-US: Audio > ⋮ > «Dejar de publicar» (reversible; no «Eliminar»).
- ☐ Pantalla final: cuando el canal tenga un 2.º video público. ☐ No correr `yt aplicar` ni cambiar la miniatura mientras corra la A/B.

### Decisiones sin el usuario
- Fecha mar 29-dic 12:00 (no dom 3-ene): el hueco del 27 quedó libre y le deja 2 días para verlo; Edson no dijo qué errores vio.
- Flojos aceptados en las tomas: CLAP cortado al borde en T3a, charco claro en T2b s11, brazos dobles un par de cuadros en T4b.
