# Película de ZELDA: lo que REVELA su primer tráiler — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_gaming · meta: mar 22-dic tarde (18:00 CDMX = 2026-12-23T00:00Z) · respaldo mié 23-dic 10:00 (16:00Z); Navi salió sáb 19 16:00Z → ≥ 72 h ✔
- estilo: secuencia_yt + kit de Ocarina (`nucleo/mg_oot.py`, receta `videos/navi_secretos/`) · voz Carlos Aguilar `8MeTTgXVwMEhRVfblXOj` · OST oficial de Zelda → docs/estilo_secuencia_yt.md § Crónicas del gaming
- etapa: guion BASE ✔ (9 escenas, 38 frases, 753 palabras ≈ 5 min; falta la parte del Direct ≈ 3-4 min) · voz base en turno (`_turno_voz.log`) · clips por frase (subagente) · 4 MG nuevos ✔
- siguiente: al acabar el turno de voz, revisar `seleccionar`/`idioma_voz`; el 22-dic, Direct → guion de lo revelado (PENDIENTE_DIRECT en guion.py)

## Por qué este video (19-dic, §R45/§R49; sin visto bueno §R79)
- Radar 19-dic (`canales/metricas/radar/2026-12-19/veredicto.json`): urgencia 7/10 «priorizar». El usuario: «sí, prepara el video de Zelda» (19-dic noche).
- HECHO (Game Informer 18-dic, cita el post de Nintendo of America en X firmado por Miyamoto): Nintendo Direct de la película el **mar 22-dic 6:00 PT = 9:00 ET = 8:00 CDMX**, con imágenes «por primera vez»; sin novedades de juegos.
- Fórmula vigente 18-dic (1 día): Zelda + veredicto + sin bloque de contexto. No se repite `yt metricas` (del 18-dic).

## Plan en dos tiempos
1. sáb-lun: guion base (lo confirmado + lo que esperan los fans, cada expectativa con su veredicto vacío), voz de lo fijo, clips de gameplay puro (§R71), animaciones nuevas (§R48).
2. mar 22, 9:21 (CronCreate de esta sesión): ver el Direct (canal oficial de Nintendo), anotar lo revelado con minuto, escribir veredictos + sección del tráiler, voz, clips, cerrar, subir.

## Decisiones sin el usuario (§R79)
- 22-dic: sin sección de comentarios (canal con 1 comentario en 21 días, ya usado en Navi; §R46 prohíbe repetirlo). Música de intro/d1-d3 de Ocarina/Zelda 1 (el canal oficial de la OST no tiene BotW/TotK). Clip 053 (película de Imagi 2007) se queda con su marca de agua: es la única grabación que existe del ítem (§R69).
- 22-dic Veredictos: Link habla = EN EL AIRE (en el tráiler no dice nada en cámara; las frases van en off) · qué juego = CUMPLIÓ (mezcla BotW/TotK/clásico, como dijo Miyamoto) · Ganondorf = CUMPLIÓ (oficial) · música de Kondo = EN EL AIRE (el Direct no la menciona; el cotejo de acordes con la OST no fue concluyente → no se afirma si suena). Sam Neill: se dice con respeto, solo lo que dijeron Miyamoto y Wes Ball. «según Deadline» fuera (§R22) → «se filtró un nombre». Imágenes del tráiler solo como cuadros fijos en fichas (referencia breve, sin metraje largo de Sony para no arriesgar Content ID); el fondo sigue siendo gameplay del juego equivalente.
- 19-dic Comentarios: 0 nuevos; @GastonBerjano ya usado en Navi → se revisan otra vez el mar 22 (los de Navi, publicado hoy).
- 19-dic Sin Overgear (no es canal de Overgear).
- 19-dic Solo lo OFICIAL se dice como hecho; Latukefu = «según Deadline»; NO se usa a Strahovski (ella lo negó), ni el compositor (solo IMDb), ni a Sam Neill (solo prensa y tema delicado).
- 19-dic Orden: el Direct va primero (lo más reconocible), luego las 4 preguntas de los fans con veredicto, quiénes, equipo, fechas+taquilla, intentos, cierre. Sin bloque de contexto tras el gancho (fórmula 18-dic).
- 19-dic Fotos de Bo Bragason y Ainsworth: Wikipedia no tiene foto libre → cara desde el tráiler oficial el 22-dic (o las fotos oficiales de Nintendo del 16-jul-2025).

## En curso (checkpoint; docs/sesiones.md §6)
- 22-dic 13:40 ✔ MASTER v2 (8:22, recorte_por aplicado: buzón/mosca de Imagi e IGN, flechita TotK, HUD NES) · verificar CER 0,0012, sin negros/barras · citas: gritos de Link en fx.wav 147-150 s, tema de Zelda 1 en pausas (−12 dB), `previews/citas_audio.mp3` · SUBIDO https://youtu.be/mo30gpfOMR8 privado → se publica 23-dic 00:00Z (mar 22 18:00 CDMX) · idiomas ar/en-US/id/pt-BR/ru aplicados · miniaturas por idioma subidas en Studio (5/5, comprobadas tras recargar) · registrado en cronicas_gaming.json y BITACORA · canal NO monetizado (sin paso de anuncios).
- 22-dic 13:00 ◐ RENDER DEL MASTER en fila (`_master.log`: fx --sin-montaje → mezcla → video → final → verificar). Listo antes: voz 58/58 en español (8:22), d2_2 reescrita dos veces por idioma_voz («Tears of the Kingdom» suelto sonaba a inglés → «el de las islas en el cielo»), 58/58 clips revisados (fundidos a negro/blanco rehechos: 005, 007, 009, 031, 041, 044, 048, 051; 012 = desierto, 014 = Beedle), placas opacas (§R72), comparadores dentro de cuadro, promesas 32/32 (`promesas.md` + `previews/promesas_0N.jpg`), chequeo con candados OK, `youtube.json` con 5 idiomas. Comentarios: 0 nuevos (1 en 21 días, ya usado) → sin tarjetas de comentarios.
- 22-dic 13:10 ◐ efectos.py con el Direct (60 FX: gancho, trifuerza, comparadores, reparto, veredictos 0-3, caras del tráiler en «quienes», cartón de la fecha), SFX link_gritos (§R17), música: intro=Inside Ganon's Castle, d1=Zelda 1 Triforce, d2=Zora's Domain, d3=Shop (el canal de la OST no tiene BotW/TotK). En fila: seleccionar + idioma_voz + tiempo. Subagente bajando clips de las frases nuevas.
- 22-dic 12:05 ◐ DIRECT VISTO (oficial NoA `vCSXGgZgC1g`, 6:49; subtítulos + cuadros en `medios/direct/`): tráiler 0:45-3:00; Miyamoto: sabiduría/poder/valor = Zelda/Ganondorf/Link, «el despertar de cada uno»; Wes Ball presenta Ganondorf = Uli Latukefu, Impa = Dichen Lachman, rey Rhoam = Sam Neill (fallecido tras el rodaje, lo dicen Wes y Miyamoto), Beedle = Simon Helberg; cartones «THERE ARE MANY STORIES / BUT ONLY ONE LEGEND», «APRIL 30, 2027 … IMAX»; se ven castillo, Luna de Sangre, espada en pedestal, islas del cielo, goron, rito, dominio zora, desierto con ruinas, Beedle con mochila. Sin palabra de música ni compositor. Guion: intro + d1-d3 + veredictos (58 frases); voz nueva corriendo.
- 19-dic 19:50: BASE LISTA ✔ dossier (`investigacion.md`) · guion base 9 escenas/38 frases ≈ 4:46 · voz 38/38 (seleccionar ✔, idioma_voz ✔ es) · clips 38/38 en `plan_clips.py` (14 exactos, 24 de apoyo; `quienes_0` 2.º beat → BOTW 5611 por fundido blanco) · `efectos.py` 31 FX · 4 animaciones nuevas en `mg_oot` (hoja `previews/mg_nuevas.jpg` ✔) · música OST `armar_musica_ost.py` · pegatinas (faltan caras de Bragason/Ainsworth/Imamura → del Direct o fotos oficiales Nintendo 16-jul-2025).
- Miniatura ✔ Flow Nano Banana 3 (proyecto `flow.google.com/project/5d9e4227-8112-49dd-9bb2-ba8decef044f`): `salida/miniatura.jpg` (ES «YA SE VE» + sello PELÍCULA) + `miniatura_en/pt/ar/id/ru.jpg` (EN «FIRST LOOK», PT «JÁ DÁ PRA VER», AR «أخيرًا ظهر», ID «AKHIRNYA TERLIHAT», RU «УЖЕ ВИДНО»); originales 2720×1530 en `miniatura_ing/flow_<idioma>.jpg`. Si el Direct trae un fotograma mejor, se puede rehacer con él como ingrediente.
- SIGUIENTE (mar 22-dic, 9:21, cron de la sesión): ver el Direct (8:00 CDMX) en fuente oficial → intro + d1..dN + veredictos al final de cada `fans_*` → título final → `VEREDICTOS` en efectos → comentarios nuevos → voz → tiempo → clips → música/SFX (gritos de Link §R17) → fx hoja → chequeo → MASTER → verificar → `yt subir … --publicar 2026-12-23T00:00:00Z` (respaldo 23-dic 16:00Z).

## Animaciones nuevas (§R48) — nucleo/mg_oot.py, hoja previews/mg_nuevas.jpg (`_prueba_mg.py`)
- `calendario`: hojas que caen; 26 MAR y 7 MAY tachadas; 30 ABR con círculo a mano + «DÍA DEL NIÑO EN MÉXICO» (escena fechas).
- `taquilla`: barras Mario 2023 / Galaxy 2026 con cifra que rueda + ZELDA «?» punteada a la altura de la vara (fechas).
- `lista_fans`: las 4 preguntas con casilla; la activa se ilumina y recibe CUMPLIÓ/NO/EN EL AIRE (fans_*; veredictos el 22-dic).
- `tira_cine`: tira de película con 1989/2007/2008/2015 sellados NO/NO/BROMA/FALSO y 2027 en verde (intentos).
- 22-dic (hoja previews/mg_nuevas_direct.jpg, `_prueba_mg2.py`):
  - `comparador`: cuadro del TRÁILER con rebote + flecha curva «ASÍ EN EL JUEGO» al clip de fondo + sello FIEL/¿ES ÉL? (d2 luna/islas, d3 Beedle).
  - `trifuerza_tres`: los 3 triángulos entran girando y encajan, cada uno con la cara del tráiler y su virtud (d1).
  - `reparto`: cartas que se voltean con la foto del actor; Sam Neill en gris con 1947 – 2026, sin rebote (d3).

## Sesiones
- 19-dic (sesión hija de Tlacuache): investigación + guion base.

## Lecciones
