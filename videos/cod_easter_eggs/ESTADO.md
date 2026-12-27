# Los 20 EASTER EGGS más difíciles de los Zombies de CoD — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_cod · «Expediente 141», 15.º largo · meta: jue 24-dic-2026 13:01 CDMX = 2026-12-24T19:01:00Z (72 h tras `cod_cambios_zombies`, 21-dic 19:01Z)
- estilo: secuencia_yt (gameplay de YouTube por beat + pegatinas + MG `nucleo/mg_cod.py` + `nucleo/mg_expediente.py` + sonido original + OST oficial) → doc: docs/estilo_secuencia_yt.md
- etapa: voz (ElevenLabs, Damián) en curso
- siguiente: `turno.py --yo cod_easter_eggs "python fab.py cod_easter_eggs seleccionar" "python nucleo/idioma_voz.py cod_easter_eggs"` → tiempo → beats → `_escribir_busquedas.py` → bajar

## Sesiones (UNA sesión directo al MASTER, regla 5-nov) — «continúa el video cod_easter_eggs»
- alias: «easter eggs de los zombies», «expediente easter eggs», «el de los easter eggs»
- leer al empezar: este ESTADO.md · `investigacion.md` · plantilla `videos/cod_cambios_zombies/` y `videos/cod_sin_resolver/` (guion.py, efectos.py, _escribir_busquedas.py, _citas*.py, _promesas.py, armar_musica_ost.py, _youtube_json.py)
- Atlas: sesión Gavilán `cod-atlas` (local_96921f55-cc94-4ac8-addb-461ff95e5c42): ≤ 10 % y SOLO al inicio (§R64)
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | §R45 → guion → voz → clips → MG → mezcla → render → verificar → subir | ✔ 23-dic 14:50 | MASTER + subido jsT6GQMPlB0, público 24-dic 13:02 CDMX |

## Decisiones sin el usuario (§R79)
- TEMA (22-dic, `yt metricas cronicas_cod 90` del 22-dic, `canales/metricas/cronicas_cod_2026-12-22.json`): SIN RESOLVER 12 091 vistas a ≈4,0 d (MITOS ≈4 194 a 3,96 d → ≈2,9×), ret. 10 % 0,66 / final 0,239 → **H-17dic ✓ para el tema 1**: el ángulo «sin resolver» entra como eje ganador. Siguiente = su HERMANO «lo que costó resolver» (easter eggs más difíciles, toda la saga), no «parte 2» (Mandela 1→2 = 0,59×; banco de misterios abiertos chico) ni otra entrega de «recuerdas mal» (CAMBIOS salió ayer). Respaldo: comentarios de ≤ 10 días piden easter eggs (@juanemmanuelnunezcelaya9899 «las búsquedas más largas de easter egg», @simonbarahona2782 Origins, @yjuanqui2272, @sorciagonzalezsigfridrafae914 tutoriales); fuera, evanf1997 ×4,74 y Grrudge3 ×1,44 con easter eggs resueltos (informe `ideas` del 17-dic, 5 días: sin `--actualizar`, §R45). Variable única contra SIN RESOLVER: el desenlace (abierto → resuelto con récord/fecha). Lo demás igual: eje Zombies de toda la saga, 20 puestos, 14:30-15:00, voz Damián, meta de suscripción.
- Título «Los 20 EASTER EGGS más difíciles de los Zombies de CoD» (54 c., pasa `revisar_titulo`; «EASTER EGGS» = la palabra del tema en mayúsculas).
- Hueco: 2026-12-24T19:01:00Z (72 h tras CAMBIOS).
- Noticias ≤ 3 días (§R49): ninguna de Zombies → tema atemporal.
- Suscriptores 908 el 22-dic (577 el 18-dic, ≈83/día) → probablemente pasa los 1 000 antes del jueves: la línea de la meta se escribe con la cifra del día de la voz (si ya pasó: celebrar los mil sin inventar la cifra exacta).
- Overgear: el canal no tiene campaña activa (igual que CAMBIOS) → no va en la voz; §R80 no aplica.
- (Gavilán) MAPAS (22-dic): en `mapas/` + `_fuentes.txt`, todo de la wiki de CoD y sin diagramas de fans. **Planos jugables:** Origins (pergamino del juego BO2 de los generadores, 1024×512 → `_4k`), Morg City (mapa del ritual de Shadows of Evil, 2400×1800), minimapas BO6 de Terminus (+ subsuelo), Liberty Falls y Citadelle des Morts (+ subsuelo), 2048². **Sin plano oficial** (BO1/BO3 no traen minimapa en Zombies): Der Eisendrache, Gorod Krovi, Revelations y Moon; de los tres primeros hay pantalla de carga 1920×1080, que va como tarjeta o fondo 2D y no como losa. Moon: solo hay un diagrama de fan con marca de agua, DESCARTADO. **Cifrados** reales del juego en `mapas/cifrados/` (Gorod Krovi: Navajo, Pigpen, Leet, Zulu, sin resolver; Zetsubou: papeles juntos; Der Riese: muro): sirven para los «glifos del cifrado». Descartados: mapa de botellas de Origins con X de fans y el cuadro de Buried de un fan.
- (Gavilán) T2 Origins, sitios de los bastones (wiki Elemental_Staffs + 115_Generator, 22-dic): cada bastón va en la boca de SU túnel al Crazy Place (fuego junto al spawn/Generador 1 camino al 3; hielo junto a la iglesia, el rectángulo del pergamino entre el Generador 6 y el centro; viento junto al Generador 4; rayo junto al 5) y los cuatro se arman en el Excavation Site. El pergamino no rotula la iglesia: confianza MEDIA-ALTA (el Generador 6 «está detrás de la iglesia»).
- (Gavilán) T1 Morg City SIN losa (Tlacuache proponía que subiera en losa): la losa la usa T2 y en T1 manda la luz de las velas en penumbra; así no se repite la forma dentro del video.
- (Gavilán) §R82: `rotulos_mapa.py` solo sirve para mapas de WoW (calca los idiomas de Wowhead) → en Origins, cuyas letras escribió a mano el juego, comparé ESRGAN contra Lanczos (`atlas/_dirigir/origins_letras.jpg`): ESRGAN no mancha la letra manuscrita, que es grande → `origins_mapa_bo2_4k.jpg` (4096×2048) queda tal cual. Los minimapas BO6 no tienen letras, y Morg City (2400×1800) no necesita reescalado.
- (Gavilán) 23-dic: **revisión pre-render ✔ T1 ✔ T2** (revisor aparte Opus, 4.ª ronda con el criterio del director: solo bloquea lo que se nota en el celular). Ventanas de Tlacuache con `timeline.json` real: T1 14.6-21.6, T2 157.8-171.8 (`atlas/tomas/_lista.json`). Arreglos de las rondas: orla propia desenfocada (`mapas/*_orla.jpg`, `orlaReal`) en vez del espejo con letras al revés; NUEVO `enderezar` en `velas_ritual` y `baston_elemental` (`cuatEnderezar` en atlas.js): con la cámara picada lo que está de pie en los costados se abría 20-30° (perspectiva, NO lente: cerrar el fov no lo arregla); rayo bajado de px (425,60) a (425,84) del pergamino para no pegarse al borde (sigue en su túnel junto al Generador 5); apagado de las 3 velas en «hay» y remate «SIN 4, NO HAY FINAL» entero a 6.5 s; letrero de fuente arriba a la derecha (abajo vive el cartel y .80); la lista de bastones es la de Gavilán (Tlacuache quitó la suya). Sugerencias no aplicadas (no bloquean): arranque de T1 algo oscuro, manchitas negras a 3.8 s, anillos del viento/fuego rozan la franja .80.

- 22-dic 16:40 (voz): `seleccionar` 118/130. Rechazos por NOMBRES mal oídos por Whisper (Der Riese→The Rise, TranZit→Transit, Gersch→Gertz, Margwas, Danni, Favio; resto exacto) → `CER_MAX_POR_FRASE` en 9 frases. Regenerados de verdad: p06_5 («Unas horas» por «Once»), p20_6 («mideo»), p04_2 («alcaide»→Whisper «Al-Qaeda»: reescrito «director de la prisión»). `idioma_voz` marcó p06_0/p08_0/p17_0 (títulos en inglés/alemán en frase corta) → frases más largas + FONETICA «Áshes of de Dámned», «Col of de Ded». 135 créditos.
- 23-dic (clips): revisor Opus marcó 26 de 106. Marcas de agua de esquina (MK…Andon, YOTESLAYA, ToPro, DALEK, GameFront, NextGenTactics, cronómetro) → `recorte_por` en vez de cambiar de fuente (el gameplay es el correcto). Cinemáticas con caras/brazalete (005, 111), texto o infografía del creador (077, 088, 093) y recuadros pixelados (102) → otra fuente. scene-004 «dudoso BO7» se queda: lo tapa el MG «anulado». Ficha de bastones de p18 QUITADA: la toma Atlas T2 trae su lista sincronizada (pedido de Gavilán, opción b). Pegatina del mapa de Origins movida a la izquierda (choque con el bastón de fuego de T2).
- 23-dic 13:25 · scene-102 (lápidas de Revelations): LTZgN0e1FTY@700 pedía el segundo 700 de un video de 306 s y además YouTube bloqueaba con «not a bot» → cambiado a tecyU0TNQLs@15 («GRAVESTONES IN SPAWN», justo el paso que narra la voz), recorte DALEK como 103/107 (tramos distintos: 15 / 59 / 110). fx y mezcla rehechos 13:17 (−14 LUFS, 986.25 s).

- 23-dic 13:55 · detectores: scene-021 abría con 2.9 s en BLANCO → Y_pgwP0cvyw@21; scene-044 congelado 5 s → clrQXIgwTVE@50 (viejos en medios/_rechazados/).
- 23-dic 14:00 · revisor Opus de las hojas fx (sin contexto del director): placas translúcidas → `_cristal` de `nucleo/mg_cod.py` con piso alfa .86 (§R72, todo el kit CoD); Annihilator movido a la derecha (lo tapaba el comentario de Topillo); Wave Gun y bastón de hielo suben a y .38 (chocaban con el HUD); comentario de Fabián abajo (tapaba la META); caso Buried 2.0 s y contador 13 años a x .26 (se encimaban); calendario de Revelations sale antes de «LO TERMINARON». No se cambió: arco Ira de los Ancestros (es la imagen real, oscura) ni los subtítulos del juego en 080/093 (son del juego, §R71 permite HUD).

- 23-dic 14:35 · verificar: textos en clips (subtítulos de Richtofen, Wrath of the Ancients, Porter's X2, GobbleGum, letreros) = HUD/diálogo del PROPIO juego → valen (§R71). «Banda negra» 179-180.5 s = interior oscuro del robot Odin justo cuando la voz dice «meterte dentro de un robot gigante» → se queda.
- 23-dic 14:40 · `yt subir` frenó 19:01:00Z por 18 s (Los 20 CAMBIOS salió 21-dic 19:01:18Z; separación 72 h) → programado 2026-12-24T19:02:00Z (13:02 CDMX), sin --forzar.

## En curso
- ✔ 24-dic: prueba A/B de miniatura GUARDADA y comprobada al recargar (marca «Prueba»): vigente «24 DÍAS» + `miniatura/atlas5/1_mono.jpg` «NADIE TE LO DIJO» + `2_panzer.jpg` «NI LO INTENTES». Reserva: `3_margwa.jpg` «SIN 4 NO HAY FINAL». Ingredientes reales sueltos en Flow (§R85), en `miniatura/atlas5/ingredientes/`. Descartada «ESTABA EN EL HORNO»: fábrica con hornos y chimeneas al lado de un uniforme de la época se podía leer muy mal; el mono pasó al teletransportador. Leer el ganador y anotarlo en `canales/formula/cronicas_cod.md`.
- ✔ 23-dic 14:50: SUBIDO y PROGRAMADO https://youtu.be/jsT6GQMPlB0 (private → público jue 24-dic 13:02 CDMX = 2026-12-24T19:02:00Z). MASTER `salida/Los_20_EASTER_EGGS_mas_dificiles_de_los_Zombies_de_CoD_MASTER.mp4` (16:26, 1.15 GB) + .srt; `verificar` OK (avisos revisados, ver Decisiones). Título/descr. EN aplicados; miniatura ES puesta.
- ✔ 23-dic: miniatura EN puesta y comprobada en Studio (en, en-US, pt-BR, id, ru y ar: completas, tras recargar)
- ✔ 27-dic 14:14: comentario fijado como @Expediente141, comprobado al recargar (no había ninguno nuestro; meta nueva de 2000, aprobada por Edson): «¿Qué easter egg te costó más a ti, y en cuál te rendiste? Sin pena: el de Classified tardó 24 días en caer y ni acertijo tenía. Llegamos a los 1000 gracias a ustedes, ya somos 1200 y ahora vamos por los 2000: si te gustó, suscríbete. Todos los comentarios se leen y los mejores salen en el siguiente expediente.»
- Pendiente: medir a 7 días contra CAMBIOS y SIN RESOLVER.

## Falta
- [x] investigación · [x] guion (2 318 palabras) · [◐] voz · [ ] beats/clips · [x] Atlas (gancho: T1 7.0 s + T2 14.0 s entregadas 23-dic 08:48, Gavilán) · [◐] MG/pegatinas (≥ 3 nuevas; efectos.py escrito) · [ ] sonido/mezcla · [ ] render · [ ] verificar + citas Whisper · [x] miniatura Flow ES + EN · [ ] subida + comentario fijado

## Comentarios elegidos (≤ 10 días; `yt repetidos` = OK, 0 repetidos, 22-dic)
- p20 @topillo79 `Ugxfyh9W7atNj_EyRGh4AaABAg` · p19 @Dannitete7 `Ugw-GzIuF8k-8Ugm5EJ4AaABAg` (CORRECCIÓN aceptada a CAMBIOS p15: la Deadshot de PC sí reducía la dispersión 35 % y quitaba el balanceo; el descuento compensaba la falta de apuntado asistido — wiki Deadshot_Daiquiri) · p18 @simonbarahona2782 `UgwQAowFtvGzBbF-9fB4AaABAg` (Origins: cierto) · p07 @Peterhollandoficial `Ugwd9BfbBUrIjkObtGV4AaABAg` (CRÍTICA real: burla a su argumento, el insulto no se repite) · p02 @favioosmarsaraonolasco4918 `UgzRupoiD43bMOadinp4AaABAg` · p02 @juanemmanuelnunezcelaya9899 `Ugx4h7CQYYPzaYHCiyV4AaABAg`
- meta1: @yjuanqui2272 `UgyaSQct7p0T5mTHj2B4AaABAg` (842) · @NeoSwitch1 `UgwelfC6HAXTYtALr0Z4AaABAg` (884) · @FabiánMartínez-f1c `Ugwffh6fymkZOT1wqrV4AaABAg` (100 mil)
- Voz IA (@Gpaton130 «Todo echo con IA»): al usuario, no va en la voz.

## Formas 3D (Kit Atlas; §R58: no repetir en el canal)
- T1 Shadows of Evil (gancho): VELAS DE RITUAL sobre las 4 X del mapa de Morg City; se encienden con «cuatro jugadores» y una apagada apaga las demás (capa nueva `velas_ritual`).
- T2 Origins (p18): BASTONES ELEMENTALES que caen y se clavan en la boca de su túnel con su elemento vivo + rutas al Excavation Site + 4 territorios de color (capa nueva `baston_elemental`).

## Animaciones nuevas (§R48; `nucleo/mg_cod.py`, sección 22-dic; hoja `previews/anim_nueva_hoja.jpg` ✔ se lee)
- `C.dias`: casillas-día que se tachan con contador «DÍA k» y bandera del récord anterior (p02 Revelations 9, p01 Classified 24 con récord 9, p03 SoE 6).
- `C.escuadra`: cuatro siluetas que se encienden «k/4» y un soldado SOLO tachado (p03, p12, p11, p07).
- `C.rondas`: ronda que sube, se cuelga en 60 (ERROR) y llega a 150 (intro y p01).
- `C.anulado`: «PRIMERO DEL MUNDO» dorado que se tacha y apaga, «MI VICTORIA NO CUENTA» (p06, gancho).

## Lecciones de este video (solo lo no obvio)
- (Gavilán) Objetos altos con cámara picada se «abren» hacia los costados del cuadro: es perspectiva y no lente → `enderezar: .9` en la capa. Y un revisor por toma por ronda cuesta fila de GPU: juntar las tomas en UNA revisión con criterio «lo que se nota en el celular».
- ...
