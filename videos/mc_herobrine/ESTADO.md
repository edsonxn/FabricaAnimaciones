# Herobrine The Minecraft GHOST That Never Existed — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: mapped_in_blocks · meta: sin fecha (NADA se publica sin el sí del usuario, 15-dic); primer video del canal, EN INGLÉS
- estilo: Kit Atlas VOXEL ≥ 50 % (§C22, enmienda 15-dic) + secuencia_yt (gameplay puro §R71) → docs/estilo_atlas3d.md §11 · docs/estilo_secuencia_yt.md · demo videos/_atlas_minecraft/
- etapa: tomas Atlas (8 escritas, 263 s = 60 %) + efectos.py (2D + SFX del juego) · clips de los streams reales
- siguiente: revisar cuadros T2-T8 → render de las 8 tomas en turno → montar streams reales (019/020/025/026/043) → fx hoja → chequeo → música → mezcla → video → final → verificar → miniatura Flow → avisar (NO subir sin su sí)


## Sesiones (plan de tramos · «continúa el video <alias>» retoma aquí · protocolo docs/sesiones.md)
- alias: <frases con las que el usuario nombra este video>
- vista previa: <¿ver el principio antes de seguir? p. ej. «tras el min 1», «cada tramo», «solo al final»; render: `python fab.py <v> video --hasta <s>`>
- leer al empezar: <archivos además de este ESTADO.md: guía del kit, plan de tomas…>
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | <guion, voz, tiempo + kit + escenas …> | ⏳ siguiente | <plan propuesto al usuario y elegido por él> |
| 2 | <cierre: sfx → mezcla → render → final → verificar → miniatura → youtube.json> | pendiente | |

## Decisiones del episodio
- 15-dic, el usuario: «el tema lo eliges tú… el que pegue más y más rápido; no publiques nada sin mi sí».
- Tema = HEROBRINE (medido 15-dic con la API, `canales/formula/mapped_in_blocks.md`): demanda enorme del término (top-15 de 2 años = 456 M vistas, casi todo Shorts) y documentales largos escasos y flojos (el mejor 1,4 M en 178 d) = hueco. Far Lands: poca demanda reciente en largo (0,86 M en 90 d). Removidos: el que mejor rinde en largo pero lo copan Skip the Tutorial/Block Facts, y sus mobs no tienen modelo en el jar (Herobrine = modelo del jugador + ojos blancos, barato en voxel).
- Atlas ≥ 50 % del video (el usuario 15-dic, reemplaza 35 %/30 %; `cuota.py` mapped_in_blocks piso 50, sin techo). Ritmo medido del kit ≈ 35-40 s de Atlas por hora de dirección → duración ~9 min (≈ 270 s de Atlas ≈ 7-8 h de sesión Atlas).
- Voz Alex `yl2ZDV1MzN4HbQJbMihG` (eleven_v4_turbo, language_code en). Música propia sin reclamos (nada de C418/Lena Raine). Comentarios: canal en 0, sin comentarios que leer.
- duración total: · puestos de la lista: · vía de Overgear (M+/raids/PvP/leveling):
- Runa/Tamriel: campaña de suscripción en el guion (cifra real, meta, ~75 %): docs/estilo_secuencia_yt.md § CAMPAÑA
- REGLA DE ORO: leer docs/estilo_secuencia_yt.md § REGLA DE ORO antes de `efectos.py` (todas las capas suman); `fab.py <v> chequeo` antes de renderizar

## En curso (checkpoint por si la cuenta se agota: docs/sesiones.md §6; bórralo al cerrar el tramo)
- ● **15-dic 20:40 · v2 ENTREGADA:** MASTER 11:21.2 (CER 0,09 %, desfase 0, candados OK, Atlas 54 %; aviso aceptado: 41 % del Atlas en el primer 35 %, §C22) · subida `1QC6hfh2y0s` privada, programada sáb 19-dic 14:00 UTC, título/descr. ES + srt + miniatura EN · v1 `rcPwVvpoLAs` = privado SIN fecha (NO borrada: espera el sí del usuario) · PENDIENTE: miniatura ES en Studio > Idiomas > Español (el permiso de subir archivo no se aprobó a tiempo por Remote Control) y luego `python fab.py yt miniatura_idioma 1QC6hfh2y0s`. Detectores: banda 229.5-231 s = clip de partida con chat, aceptada; textos en clips = HUD/versión del juego.
- ◐ **15-dic 20:05 · v2 checkpoint 5:** T6 rehecho 3 veces (túnel/diamante: cámara alta 55-62°, sin pasto delante), hojas Atlas y fx revisadas y limpias · MASTER v1 movido a `salida/_v1/` · EN FILA (turno, `_master_v2.log`): `fx` → `mezcla` → `video` → `final` → `verificar` → `chequeo`. Después: hoja de promesas, reemplazo del programado (v1 `rcPwVvpoLAs` → despublicar a privado sin fecha, NO borrar sin OK; v2 sube private --publicar 2026-12-19T14:00:00Z), miniatura ES en Studio, `publicados`.
- ◐ **15-dic 19:45 · v2 checkpoint 4 (revisión de hojas):** Atlas: T6 bosque despejado al sur + túnel en terrazas + cámaras; T2 Steve en la galería (le faltaba `y`: salía en la cima del cerro) y matas fuera de la boca; T3/T7 cámaras a la cara de Herobrine (T7: pisa una loma 3 bloques más alta); `cuadro_mc` (atlas.js) con lienzo + marco (antes se leía como otro Herobrine) · mg_mc: toast se ensancha (texto cortado), changelog con columna según la versión (1.RV encimado), «1 TIME», encuesta sin taparse, chat y subtítulos de `titulo`/`cara8` sobre placa opaca (§R72) · efectos: contador del gancho 0→33 (paraba en 5), «1.2.5 pre-release · Mar 2012» (decía 12w), «3 quiet years» · EN FILA: re-render T1 T2 T3 T4 T6 T7 T8 + fx hoja.
- ◐ **15-dic 19:20 · v2 checkpoint 3:** clips revisados (§R71): 14 rechazados, 8 tapados al 100 % por Atlas (sin cambio), 10 rehechos y mirados en 3 cuadros (013 030 037 040 043 046 062 065 066 067); canales vetados en `guion.py` yt.evitar_canales (Ossy Flawol, kwproductions4all, SkitlessQ, LowLevelNoob, BoxBlair, GrammaCrackers, Replaying Classics, ducethecat, FurtherSecrets, notgracelive) · música v2 = 6 tramos de biblioteca (`audio/musica.wav` 681.25 s; cierre = mismo tema que el inicio) · falta: renders Atlas (en fila) → mirar hojas → turno `fx` → `mezcla` → `video` → `final` → `verificar` → `chequeo`.
- ◐ **15-dic 18:55 · v2 checkpoint 2:** voz v2 lista (11:21.2, 79 beats; notch_1 = toma de v1 reutilizada, mismo texto) · `_v2_remap.py` aplicado (43 clips heredados + 36 nuevos bajados, 79/79; streams reales re-montados) · Atlas T1-T10 escritas, `chequeo` 0 ERROR en las 10, cuota 54 % (aviso «60 % en el primer 35 %» aceptado: §C22 ≥ 50 % sin techo) · `fx --seco` limpio (112 efectos) · capítulos de `youtube.json` (en + es) con tiempos v2 · EN FILA (turno): render T1-T10 + `FAB_FX_FINAL=1 fx hoja` · subagente revisando los 35 clips nuevos (§R71). Sigue: rechazados → `--rehacer`, mirar hojas Atlas y fx, luego turno `fx` → `mezcla` → `video` → `final` → `verificar` → `chequeo` → reemplazo del programado.
- ◐ **15-dic noche · v2 (~12 min, pedido del usuario «Alárgalo a 12 minutos»; queda programado sáb 19-dic 8:00, si no llega con calidad avisar ANTES del viernes noche):** guion v2 = 1 733 palabras, 82 frases (escenas nuevas `him` y `mods`; v1 completo en `voz/_v1/`). Voz v2 por API (cuenta 4) en `_voz2.log`/`_voz2b.log`. Tomas Atlas v2 ESCRITAS (sin render): claves remapeadas v1→v2, `TOMAS` amarradas a frases (`tomas_def.py`), T2 + beat de la rocola (ojos_2, historia de 4chan), T4 sigue hasta «doors of wood and iron», **T6 = mods** (altar «I Love You», teletransporte detrás de tu Steve, antorchas por el claro, túnel de escalones a diamantes + grava), T7 sigue hasta el parche «removed Herobrine», **T9 nueva** = mundo de Copeland de noche (hallado_5), **T10 nueva** = plaza MINECON (oficial_0-4: se asoma tras la columna, estatua, fan, «4J… not too sure», skin pack). Mundos nuevos: `Expo`, `Altar` con túnel/grava, `Cueva` con rocola. Estimado ≈ 54 % Atlas. Fila de la noche (turno, tras Yermo): seleccionar → tiempo → `atlas/mundos.py` + `atlas/tomas.py` + chequeo/repetidos/cuota → render T1-T10 → efectos re-anclados → fx → mezcla → video → final → verificar → reemplazar `rcPwVvpoLAs` (despro­gramar v1, subir v2 con `--publicar 2026-12-19T14:00:00Z`; NO borrar v1 sin su OK).
- ✅ 15-dic: PROGRAMADO para el sáb 19-dic-2026 14:00 UTC (8:00 CDMX), hora elegida por Claude a pedido del usuario (competencia: picos 13-14 UTC, sáb/lun). Antes: SUBIDO EN PRIVADO, SIN PROGRAMAR (pedido del usuario: él elige el horario tras verlo): https://youtu.be/rcPwVvpoLAs · Studio https://studio.youtube.com/video/rcPwVvpoLAs/edit. Miniatura EN (salida/miniatura.jpg) + ES (salida/miniatura_es.jpg, Studio > Idiomas) puestas; título/descripción ES por API; .srt cargado. Canal verificado por SMS el 15-dic. Los idiomas del doblaje automático aún no salen en Studio (se generan tras procesar): cuando aparezcan, ponerles miniatura (`fab.py canales` los recuerda). Falta: programar cuando él diga la hora → `yt publicar`/`--publicar`, y registrar en publicados.
- ✅ 15-dic 16:22: MASTER `salida/mc_herobrine_MASTER.mp4` (7:18.8, 663 MB) + `.srt`; `verificar` limpio (desfase 0, Whisper CER 0,09 %, franjas 55 s/202-205 s = pasillo oscuro y chat del stream, a propósito); chequeo: Atlas 263 s = 60 % OK, promesas + hoja `previews/promesas_01-02.jpg` OK. Arreglos: 005 sin franjas, 024/025 sin congelados, placas opacas en Now Playing / línea de tiempo / semilla (§R72), sin doble contador en 1.6.6, cartel del desarrollador ya no pisa a «DOESN'T EXIST». `youtube.json` BORRADOR (EN). **NO SUBIDO: espera el sí del usuario.** Pendiente al subir: bajar la miniatura de Flow + miniaturas de idioma (§R70).
- 15-dic: MINIATURA hecha en Flow (Nano Banana 3, 16:9, cuenta Edsonxn): proyecto https://labs.google/fx/tools/flow/project/04ee9969-16cc-43be-973e-3b9d8e340d2f «Minecraft Alpha Foggy Forest Sighting»; la buena = primer plano de Herobrine con ojos blancos + «REMOVED 33 TIMES» (la de arriba en la Biblioteca). Sin bajar aún: el navegador integrado no deja mandar a localhost; bajarla al subir. Título: «Herobrine Was Removed 33 Times. He Never EXISTED» (revisar_titulo OK).
- 15-dic: STREAMS REALES de 2010 montados en 019/020/025/026/043 (`_streams/montar.py`, hoja `previews/streams_reales.jpg`); T2-T7 pasaron revisión y su render completo está en la fila; T8 rehecha (claro al sur, cámaras fuera del follaje) con los cuadros en la fila; promesas.md + escenas.md escritos. Música: tramo1 = christa_pike lyria_tramo3, tramo2 = satoshi_nakamoto lyria_tramo3, tramo3 = voynich lyria_2 (biblioteca, sin C418/Lena Raine).
- ✅ 15-dic: investigacion.md (subagente Opus): 33 changelogs Java verificados, el cuadro de Copeland, White Eyes = ella, streams recuperados 15-jul-2024, semilla. Cita de Jeb comprobada con los subtítulos del video oficial ZY34OTV30Ck (5:29-5:32 «is Herobrine real or not? Well, who knows?»).
- ✅ guion v1 EN (1 096 palabras ≈ 7-7,5 min), `yt repetidos` OK. Voz: cuenta 4 (10 826 créditos al 15-dic; 1-3 en 0).
- ✅ voz Alex 52/52 (402,7 s de voz; video 438,8 s = 7:19), idioma «en» OK (idioma_voz.py ahora lee VOZ["idioma"] del guion), timeline.json.
- ✅ beats (51) + busquedas.json; bajar + medios (`_bajar.log`, `_bajar2.log`: 005/006/017/026/027/028 rehechos). Pendiente: 019/020/025/026/043 = STREAMS REALES de Copeland (qRzX7CDxQsI, 384×208) y Patimuss (-YNi0yE8Q5w); `_streams/hoja.py` saca la hoja para elegir el tramo.
- ✅ T1 renderizada con voz (`atlas/render/T1_voz.mp4`, 38 s en ~1,5 min de GPU); halo de los ojos reducido.
- ◐ T2-T8 escritas, chequeo 0 ERROR de toma; Atlas = 263 s = 60 %. Arreglos tras la 1.ª hoja: T2 sala con antorcha + menas y puntos dentro de cuadro; T3 pirámide rápida y Herobrine a un lado en «STOP»; T4 claro al sur (la cámara cruzaba copas); T5 claro al sur + pasto ralo + cámaras más altas. Cuadros de revisión en turno (`atlas/_cuadros_b.log`).
- ✅ `nucleo/mg_mc.py` (kit 2D con la interfaz del juego) + `efectos.py` (74 FX anclados, tomas como FX video, 22 SFX ORIGINALES del juego en `sfx/`, sin C418).
- ✅ kit: Steve/Herobrine en `ente_mc` (ojos que brillan, `ojos`, `aplana`), `destellos_mc` (bug de las juntas), `cuadro_mc` (el cuadro de Copeland), MC_PACK=programmer_art (texturas de 2010), cuadros del juego extraídos; chequeo.py acepta el rasante sobre la zona voxel.
- ✅ `atlas/mundos.py`: niebla · costa (túnel 2×2, pirámide, arboleda pelada) · cueva · casa a medio hacer · altar (pruebas `_prueba_*`, hoja `voxel/_hoja_mapas.jpg` mirada).
- Plan de tomas (≈ 50 % de ~450 s): T1 gancho (niebla + Herobrine) · T2 cueva White Eyes · T3 señales (costa) · T4 casa + cuadro · T5 «Removed Herobrine» ×33 (poof) · T6 altar · T7 semilla (la colina se reconstruye) · T8 cierre (arboleda pelada).

## Animaciones nuevas (R48, ≥ 3)
1. `destellos_mc`: puntos blancos de un texel que parpadean por las juntas de los bloques y se quedan quietos como un par de ojos (White Eyes / «two white pixels»).
2. `cuadro_mc`: el cuadro del juego retexturizado con la figura de ojos blancos (el truco de Copeland); se abre como puerta y enseña que es de papel.
3. Herobrine `materializa`/`disuelve` + «poof»: aparece y se esfuma por el mundo, una vez por cada «Removed Herobrine» (contador 2D hasta 33).
4. Tu Steve se arma al lado de Herobrine («looks exactly like YOU») y se esfuma en «except for the eyes».
5. `mg_mc.cara8`: la cara 8×8 de la piel en rejilla; los 4 píxeles de los ojos se vuelven blancos uno a uno.
6. `mg_mc.changelog` + `cuenta_marcas`: cada «Removed Herobrine» entra con su marca y el marcador salta (1→5, luego 5→33).
7. `mg_mc.libro` / `cartel`: correos y citas escritos letra a letra en el libro y en un cartel de madera del juego.
8. túnel 2×2 que se cava solo, pirámide de arena que sale del mar, arboleda que pierde las hojas; la colina de la foto reconstruida columna a columna.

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
- ...

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO en el hueco del canal sin preguntar (regla 20-oct), miniatura y registrado (`canales/<alias>.json`, BITACORA)
- [ ] HALLAZGOS y mejoras documentados en el manual/estilo (ver CLAUDE.md «CIERRE DE VIDEO»)
