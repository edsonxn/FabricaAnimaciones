# Los 20 CAMBIOS de los Zombies de Call of Duty — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_cod · «Expediente 141», 14.º largo · meta: lun 21-dic-2026 13:01 CDMX = 2026-12-21T19:01:00Z (72 h tras `cod_sin_resolver`, 18-dic 19:00Z)
- estilo: secuencia_yt (gameplay de YouTube por beat + pegatinas + MG `nucleo/mg_cod.py` + sonido original + OST oficial) → doc: docs/estilo_secuencia_yt.md
- etapa: ✔ SUBIDO Y PROGRAMADO 19-dic: https://youtu.be/lAzAQPLQ3iM (private → público lun 21-dic 13:01 CDMX = 2026-12-21T19:01Z) · MASTER 15:19, −14,0 LUFS, verificar OK · miniatura ES + EN (Studio) ✔ · registrado en canales/cronicas_cod.json y BITACORA
- siguiente: al salir público (21-dic 13:01) comentario fijado con la meta de suscripción · medir a 7 días contra SIN RESOLVER y MITOS

## Sesiones (UNA sesión directo al MASTER, regla 5-nov) — «continúa el video cod_cambios_zombies»
- alias: «cambios de los zombies», «expediente cambios», «el de los cambios»
- leer al empezar: este ESTADO.md · `investigacion.md` · plantilla `videos/cod_sin_resolver/` (guion.py, efectos.py, _escribir_busquedas.py, _citas*.py, _promesas.py, armar_musica_ost.py, _youtube_json.py)
- Atlas: sesión Gavilán `cod-atlas` (local_96921f55-cc94-4ac8-addb-461ff95e5c42): ≤ 10 % y SOLO al inicio (§R64)
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | §R77 + §R45 → guion → voz → clips → MG → mezcla → render → verificar → subir | ⏳ 18-dic | sesión Tlacuache lanzada por la sesión madre |

## Decisiones sin el usuario (§R79)
- 19-dic (cita p13): en la mezcla final la OST tapaba a los personajes del Nacht de BO1 (Whisper: «Thanks for watching!» = nada) → `MEZCLA.musica_curva` −14 dB en 336-343 s + `ambiente_por` 040 = 1.6; Whisper ya oye «I will rush in and take them all with me!» (cita −15 dBFS). `previews/citas_audio.mp3` de la mezcla final.
- 19-dic (MASTER): la hoja de `verificar` mostró «GameFront» en 030/033 (el banner trae 2 renglones; .10 solo quitaba la URL) y «CREED» en 071 → recorte abajo .19 y arriba .19, rehechos SOLO esos tramos con `rehacer_tramos.py`. Negros 861-870 s y banda 874 s = intro real de Zombies Chronicles con la tarjeta de diff encima: se quedan. Aviso §R74 de @djf3r497 comprobado a mano en la hoja (501 s): tarjeta = su texto real de Honduras ✔. Whisper CER>2 % = nombres alemanes (Nacht, Der Riese, Verrückt), no errores de voz.
- 19-dic: miniatura Flow (Nano Banana 3) = meteorito de Shi No Numa partido rojo 2009 / azul HOY + sello «CAMBIÓ» (fórmula del canal: mismo objeto en 2 versiones); EN = «CHANGED»/«NOW» editando la misma imagen. 093 rehecho a mano (era el meteorito ROJO con «es azul»); 087 pantalla de carga congelada 10 s → gameplay RwRtaIw3E2w@250; recortes más altos en 053 (RefluxPlays) y 067-070 (logo CREED). 101/102 con negro = intros reales con fundido, se quedan (el diff de títulos va encima).
- TEMA (18-dic): tema 2 de la fórmula del 17-dic («CAMBIOS», 5.º de la familia «recuerdas mal»): el tema 1 ya salió (`cod_sin_resolver`) y H-MITOS proyecta ✓ (4 981 a 5,3 d contra ELIMINADAS 5 399 a 7 d) → la regla de § 9 lo sube. Variable: el mecanismo (cambio REAL entre versiones, las dos en pantalla).
- Título provisional «Los 20 CAMBIOS de los Zombies de Call of Duty» (45, la plantilla ganadora exacta).
- Hueco: 21-dic 19:01Z (candado de 72 h; sin_resolver salió a las 19:00Z).
- Duración (18-dic): la 1.ª voz dio 708 s (~12:20) para 1980 palabras; la fórmula fija 14:30-15:00 y una sola variable → guion ampliado a ~2300 palabras con 18 frases de datos YA verificados en `investigacion.md` (reservas R2, R5, R7, R8 y detalles de § A: 29-ene/8-feb, Spas-12, Undone, 30 tablas = 300 puntos, año nuevo de 1933 en Mob of the Dead = lore del mapa).
- Voz: 21 frases con nombres alemanes que Whisper transcribe mal («Neicht de untoten», «Derrize», «Ferruct») → `CER_MAX_POR_FRASE` 0,10 y `TAIL_MAX_POR_FRASE` 0,85 tras comprobar en `voz/eval.json` que la transcripción está completa y termina bien. Rehechas: «sin Hollywood» (salía «Seen Hollywood» → «ya sin estrellas de cine»), el remate del DS (similitud de voz 0,60) y «desteñidos».
- Voz (18-dic, idioma_voz): 7 frases con p(es) < 0,8 por nombres en inglés/alemán → reescritas con más español; QUITADAS la de «Undone» y la de la radio de Dead Ops Arcade (nombraban música que no se iba a oír, §R17). p01_1 cola 0,86 con la frase completa → `TAIL_MAX` 0,92.
- Clips (18-dic): revisor Opus sobre 9 hojas → 20 FALLA (menús/lobbies, cargas congeladas, esvásticas en Kino/Der Riese WaW, rótulos, facecam, juego equivocado), 15 RECORTE (`recorte_por`), 7 dudosos; rehechos con `FIJO` en `_escribir_busquedas.py` (IDs buscados por título/canal, no por búsqueda libre). yt-dlp «ffmpeg exited 3436169992» intermitente en algunos tramos → otro segundo u otra fuente. `FAB_MIN_ALTO=360` para iPhone/DS/Wii (§R69).
- Comparadores: 8 capturas en `capturas/` sacadas por subagente (sin esvásticas: el mainframe y los teletransportadores de Der Riese WaW/BO1 las tienen → nunca en cuadro).
- Cita de p13: `szhGQHMCNXk` 94,0 s («Will rush it and take them all with me», 94,4-96,8; `_citas.log`).
- Overgear: el canal no tiene campaña activa → no va en la voz (§R80 no aplica); nada de «CoD/Zombies está muerto».
- Comentarios: @AzumiAndreaSantacruz corrige a MITOS (las armas con Pack-a-Punch SÍ se guardan en la nevera; las que no, son las armas maravilla: Weapon Locker, CoD Wiki) → corrección ACEPTADA, sin burla. @ElHouseTV (pasos del perro de la Luna) sin fuente que lo cierre → no se usa. Quejas de voz IA (@josegaiming5225, @abrahamcuadras789) → al usuario. Críticas reales para burla: 0.

- (Gavilán, 18-dic) **Patio de Der Riese ubicado por descripción**: el plano del juego (blueprint) no rotula el patio; la wiki dice «towards the center of the map», entre MAINFRAME y la fábrica principal (Teleporter C) → centro del plano (px 760,1095 del 4K). Confianza MEDIA. Caja WaW = delante del generador, palanca = detrás (wiki Der_Riese § Courtyard); The Giant = primer sitio ALEATORIO (wiki The_Giant § Trivia) → la caja salta a «frente al Teleportador A» (sitio real de ambas versiones).
- (Gavilán, 18-dic) **T1 y T2 duran lo que dura su oración (~7,7 s cada una, ~15 s en total)**, no los 20-25 + 15-20 s del pedido: estirarlas dejaría la toma sin voz que la guíe (§R51). Cabe de sobra en el ≤ 10 %.

## Comentarios elegidos (≤ 10 días al 21-dic; `yt repetidos` = OK, 0 repetidos)
- p18 Armando `UgwS5k2skcARaBROP7F4AaABAg` · p16 Zinedine `Ugxv-HjjFW67QZyAhwd4AaABAg` · p14 Azumi (corrección aceptada) `UgwroL7-33ZOr1dNlZ94AaABAg` · p11 soloalaya `UgwW_2UQj4_6jT7vWoF4AaABAg`
- meta1: josegaiming `UgxXzpNGiTNYLYJ3T414AaABAg` (567) · Sorcia `UgzApge_UNrkYaZpund4AaABAg` (560, pide tutoriales) · djf3r497 `UgyFamPZWoRI7thCanF4AaABAg` (556, Honduras)
- Críticas con burla: 0 (no hay críticas reales en ≤ 10 días; §R18 enmienda 5-dic: si faltan, se ponen menos).

## En curso (checkpoint)
- 18-dic: §R77 ✔ (`canales/analisis/cronicas_cod/2026-12-18.md`) · investigación ✔ · guion ✔ · voz + seleccionar en turno · `_citas.py` (Nacht BO1, p13) en turno · `_escribir_busquedas.py` reescrito con los IDs de § A.
- 18-dic (Gavilán): mapas ORIGINALES en `mapas/` (+ `_fuentes.txt`): Nacht WaW aéreo + minimapa Die Maschine 4K (mejor gancho), Der Riese plano WaW, Kino/Five solo guía; ESRGAN ×4 en la fila (`_reescalar_atlas.log`). Sin modelos 3D de CoD: `pedido_exports.py` no aplica. Espera frases del gancho.
- 18-dic (Gavilán): **tomas Atlas dirigidas** en `atlas/tomas.py` (T1 Nacht→Die Maschine, T2 Der Riese→The Giant) con timeline PROVISIONAL (`atlas/_pruebas/timeline_prov.json`, `CZ_TL=`); capa 2D con HUD del canal en `atlas/hud.py` (render `T*_3d.mp4` → `T*.mp4`). T1 y T2 se ENCIMAN .6 s alrededor del corte entre «mapa.» y «La fábrica» (fundido). Al salir `timeline.json`: `python videos/cod_cambios_zombies/atlas/tomas.py` sin `CZ_TL` → chequeo → render. **revisión pre-render ✔ T1** (18-dic, hoja `atlas/_dirigir/T1/hoja_T1.jpg` + `hoja_T1_b.jpg`: abría demasiado cerca → dist 50; tinte ámbar bajado; HUD dentro del margen). **revisión pre-render ✔ T2** (18-dic, `atlas/_dirigir/T2/hoja_T2.jpg` → `hoja_T2_b.jpg`: cámara demasiado cerca → 128-74; escarcha que borraba el plano → .13; la caja no saltaba (`salta` sin pasar a local) → arreglado; nieve más visible). Un solo comando para regenerar y renderizar: `atlas/render_todo.py` por turno (ver su docstring); deja `atlas/render/_entrega.txt` con la duración real.
- 18-dic 21:31 (Gavilán): **ATLAS ENTREGADO** con el timeline real: `atlas/render/T1.mp4` 7,80 s (12,50-20,30) y `T2.mp4` 5,90 s (20,30-26,20) + `.anclas.json`, HUD quemado; T3 descartada (va con clip). Atlas = 13,7 s ≈ 1,5 % (≤ 10 % ✔, todo en el 1.er minuto). Falta solo que `efectos.py` meta las tomas (chequeo del Atlas lo pide). Ritmo medido: ~14 s de Atlas en ~1 h 45 min de dirección + render (≈ 8 s/h, con capa nueva `caja_salto` y `hud.py` hechos desde cero).

## Falta
- [x] guion · [x] voz · [◐] beats/clips (arreglos) · [x] Atlas (gancho) · [ ] MG/pegatinas · [ ] sonido/mezcla · [ ] render · [ ] verificar · [ ] miniatura Flow ES + idiomas · [ ] subida + comentario fijado

## Formas 3D (Kit Atlas; §R58: no repetir en el canal)
- T1 «tapa»: la superficie (minimapa BOCW de Nacht) se despega como losa-tapa translúcida y enseña el búnker de Die Maschine debajo; haz morado del Éter con núcleo, chispas y anillos.
- T2 «caja que salta»: capa NUEVA del motor `caja_salto` (atlas.js): Caja Misteriosa mini con su columna de luz, tiembla, salta en arco con estela, «?» que parpadean en otros sitios y aterriza con bote; fábrica en losa baja que se escarcha bajo la nieve.
- Capa 2D `atlas/hud.py` (HUD de CoD): tarjeta-foto de archivo que se pliega al ancla; etiqueta con mira de fijado y barra ARRIBA (distinta del rombo de villanos).

## Animaciones nuevas (§R48; `nucleo/mg_cod.py`, sección 18-dic)
- `C.comparador`: cortinilla con asa entre los dos cuadros reales (antes/después), círculos rojos y píldora «CAMBIÓ» (p20, p17, p09, p03).
- `C.parche`: notas del parche en diff (− rojo tachado, + verde), versión que rueda y sello «NADIE LO ANUNCIÓ» (p19, p14, p01).
- `C.onda`: dos ondas de la misma frase (BO1 contra BO3), bandas «≠» y píldora (p13).
- Hoja de prueba: `previews/anim_nueva_hoja.jpg` ✔ (se lee).

## Lecciones de este video (solo lo no obvio)
- Banners de marca de agua de 2 renglones (GameFront: logo + URL): medir el logo de ARRIBA, no la URL; .10 dejaba el logo, hizo falta .19. Revisar la hoja de `verificar` cuadro a cuadro: ahí salieron GameFront y CREED que la hoja `fx` no enseñaba.
- Un candado (hook) que bloquea un comando compuesto también se lleva las ediciones (`sed`) que iban en él: editar y lanzar en llamadas separadas.
- Cita con sonido del clip en hueco sin voz: la OST NO se agacha ahí (solo bajo la voz) → `MEZCLA.musica_curva` en ese tramo; comprobar con Whisper en inglés (si dice «Thanks for watching!» es que no oyó nada).
- `_citas_mezcla.py` en turno con `PYTHONIOENCODING=utf-8` (la «→» tumbaba el print en cp1252).
