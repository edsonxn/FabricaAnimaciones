# 20 cosas que llevas AÑOS haciendo MAL en Skyrim — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_tamriel · meta: **mar 1-dic-2026 12:10 CDMX (2026-12-01T18:10:00Z)** (pierdes_siempre 28-nov 18:09Z + 72 h) · ~16-18 min (Claude, fórmula 26/30-nov)
- estilo: secuencia_yt (gameplay Skyrim por beat + MG `nucleo/mg_tes.py` + pegatinas `pv()` + presentaciones + mapas tema `tes`) · voz **SOLO el Profeta** (ElevenLabs cuenta 4) · OST oficial de Skyrim sin canto → doc: docs/estilo_secuencia_yt.md § Tamriel + § REGLA DE ORO
- etapa: CERRADO 1-dic 00:20: SUBIDO BcOGJagOm4M (programado mar 1-dic 12:10 CDMX = 2026-12-01T18:10Z); monetización Activada + MID-ROLL + cuestionario («Adecuado para anuncios»), `yt monetizado` hecho; pantalla final (2 videos + suscribirse + canal Radio Yermo «Fallout, con la misma receta»)
- siguiente: nada; tras publicar, mirar métricas a las 48 h (R45) para la fórmula de Tamriel

## Sesiones (una sesión, directo a MASTER, regla 5-nov · «continúa el video tes_haces_mal» retoma aquí)
- 30-nov: sesión única («buenos días» → Tamriel urgente). Retomar: «continúa el video tes_haces_mal».
- alias: haces mal, cosas que haces mal, video de Tamriel del 1-dic
- vista previa: ninguna (directo a MASTER)
- leer al empezar: docs/estilo_secuencia_yt.md § REGLA DE ORO, § Crónicas de Tamriel; receta paso a paso = `videos/tes_pierdes_siempre/ESTADO.md` y `videos/tes_armaduras_poderosas/ESTADO.md`; scripts de apoyo copiados de tes_pierdes_siempre
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | TODO: investigación + guion + voz + beats + clips + pegatinas + MG + mapas + OST + mezcla + render + miniatura + subida | ✅ 1-dic | subido BcOGJagOm4M, monetizado, pantalla final |

## Decisiones del episodio (30-nov-2026)
- Tema elegido por el usuario entre 3 (R45; `canales/formula/cronicas_tamriel.md` § Actualización 30-nov): «llevas AÑOS haciendo MAL». Ref. nuestra: PIERDES para siempre 11 212 en 2 días (×4,5), 20 cosas NUNCA 53 % visto; fuera: SmackerUnknown «You've Been Moving WRONG» ×3,6, «Wasting Perk Points». Comentarios nuevos = muchos jugadores NUEVOS.
- Título provisional: «20 cosas que llevas AÑOS haciendo MAL en Skyrim» (47 car.). Voz: solo el Profeta. Campaña de suscripción + promo Radio Yermo AL FINAL (R06).
- Evitar puestos de tes_cosas_nunca, tes_cosas_inutiles, tes_exploits_rotos, tes_builds_rotas, tes_secretos_40, tes_pierdes_siempre, tes_misiones_nunca (R28).
- Comentarios (≤ 10 días, ninguno usado; confirmar con `fab.py yt repetidos tes_haces_mal`):
  agradecimientos: @BaruchDeSpinoza-ik5td Ugyrbs2UD5Db1jRz41V4AaABAg (29-nov, nuevo, no sabía ninguno) · @zack_6969 UgwADEY5PH-ez8Sycyx4AaABAg (29-nov, recién llegado, le ayudan) · @dantemeira6720 UgwNrnQc_9rTnZw3gXF4AaABAg (28-nov, irá con cuidado) · @JackMarston9 UgwXUCTJxtDEQy5sQxJ4AaABAg (27-nov, su primer juego de Xbox 360 en 2011, regalo de cumpleaños) · @a.warrior7l Ugyum3FwnLAm-bFpORZ4AaABAg (28-nov, «sigue con tu buen trabajo»).
  críticas con contraburla: @juliachm5295 UgzAldxfAkPSumUUR2x4AaABAg (27-nov, «Skyrim se completa al 99 %. PUNTO») · @estebanxmoreno4127 UgwUL-l5hT97r9oictx4AaABAg (20-nov, «Pura IA. Qué pena») · @Petrusco2 UgwEDtaj683Zmli6n9B4AaABAg (20-nov, «voz de IA tristísimo»).

## En curso
- 30-nov: video creado (`nuevo --yt`); métricas 90 d (`canales/metricas/cronicas_tamriel_2026-11-30.json`); fórmula actualizada; comentarios leídos (30 nuevos). Scripts de apoyo + sfx/ + mapas/ copiados de tes_pierdes_siempre (adaptar nombres). OST: `_bajar_ost.py` (22 pistas: las de tes_seres_poderosos + 7 que pierdes_siempre no usó).

- 30-nov ~11:00 ◐: clips CERRADOS (143/143; 2 rondas de rehacer + 013/026/102/104/105/124 a mano; créditos reales en fuentes.json). R17: ambiente_por scene-102 0,8 (golpes de arma) y scene-124 0,9 (dragón en el suelo), audio pegado con `_sonido_original.py alinear`, sin narrador. Música rehecha (apartada en esos 2 beats). fx + mezcla esperando RAM (otras sesiones ocupan ~11 GB) → luego chequeo → promesas → fx hoja → render.
- 30-nov ~12:30 ◐: mezcla OK (−14,2 LUFS, voz +12,9 dB). Chequeo: idioma OK, comentarios OK, HUD del juego permitido; «hace ruido al atacar» se oye bajo la voz (102 a 0,8, sin pausa: es mecánica, no «escucha»). Promesas (40) miradas: 006/058/098 rehechos. fx hoja (FAB_FX_FINAL) mirada 2 veces: 080/085/104/126 rehechos; kit arreglado (mg_tes: humo 205→232 y sombra de misión 150→215 para que no se cuele el HUD; mal_bien: el aspa tacha el retrato y el texto queda delante; objetos transparentes sobre tono medio · peg_estilos.abanico: objeto entero, etiqueta que cabe, cartas a 0,98). Anillo y collar reales de Fandom. `_bordes`: 0 fuera / 0 encimados. SIGUIENTE: render (espera a que acaben los renders de otras sesiones) → `_tras_render.sh`.
- 30-nov ~14:15 ◐: 1.er render FALLÓ (sin RAM en los 3 tramos: chocó con un `python -m secuencia video` de otra sesión que `_esperar_y_render.sh` no detectaba; el aviso de «listo» de las 14:10 era FALSO). Tramos y MASTER rotos borrados; espera arreglada (detecta `secuencia video`, frena si `_render.log` trae error) y `_render_tramos.sh` exige la duración completa. Relanzado en segundo plano (`_render.log`). SIGUIENTE: TODO_FIN → verificar → citas (regla 10) → subir.
- 30-nov ~14:35 ◐: regla 10 sobre `audio/final.wav`: grito (SFX en «toma aire») −23,8 dB OK, golpes del 102 −21 dB OK, pero la pausa tras «Eso es Skyrim» iba MUDA: el 124 medía 1,77 s (la fuente F6gf4ra107k dura 204 s; falla `bajar --desde` por tramos). Rehecho a mano desde el video entero: segundo 51-58,1, dragón en el suelo cuerpo a cuerpo, sin narrador (Whisper vacío), «Blood Dragon: Fo…» al final. 2.º render también sin memoria (verificar 7 GB + idioma_voz 6,6 GB de otras sesiones; 1 GB virtual libre) → `_esperar_y_render.sh` ahora exige ≥ 10 GB de memoria VIRTUAL libre, rehace ambiente+mezcla y reintenta tramos (3).

- 30-nov 22:50 ✅: render (3.er intento, 22:23-22:50) OK: tramos 415/415/398,1 s, MASTER 1247,5 s, `verificar` CER 0,17 %. Regla 10 (`_citas.py` → previews/citas_audio.mp3): grito −18,2 dB (música −27), dragón en la pausa −21,7 dB sin voz encima, golpes del 102 −16,5 dB. Subida: YouTube rechazó la descripción por «<Página>» (plantilla de URL de investigacion.md) → `_youtube.py` filtra URLs con < >. Subido BcOGJagOm4M; Studio: Activada + cuestionario (Violencia 1.ª, Desagradable 1.ª, resto Nada) guardados; mid-roll no aparece hasta la SD.

- 1-dic 00:20 ✅: Studio tras la SD: mid-roll ya marcado (por defecto del canal) y guardado; pantalla final con plantilla «2 vídeos» (subidos a lo alto) + suscribirse y canal Radio Yermo debajo (el mensaje del canal se confirma con Tab o no cuenta). Descripción reaplicada (`yt aplicar`): los enlaces de Fandom «…_(Skyrim)» perdían su «)».

## Lecciones (30-nov)
- Esperar render = sin otros renders (`fab.py * video` Y `python -m secuencia video`) Y ≥ 10 GB de memoria VIRTUAL libre (FreeVirtualMemory): con 10 GB de RAM física libre igual faltó memoria comprometible. `_tras_render.sh` no debe correr si un tramo salió corto (dio un aviso de «listo» falso).
- `bajar --url --desde` puede devolver 1-2 s aunque la fuente sea larga (F6gf4ra107k: 204 s, bajó 1,77 s): medir la duración de cada clip rehecho a mano, no solo mirar 2 cuadros de la hoja; si falla, bajar el video entero y cortar con ffmpeg.
- Regla 10 sobre `audio/final.wav` ANTES del render: así se vio que el 124 estaba mudo en la pausa con tiempo de arreglarlo.

## Hecho
- investigacion.md (UESP; ranking 20→1, § 2 búsquedas) · guion.py 28 escenas / 156 frases · `yt repetidos` limpio · voz ElevenLabs (Profeta)
- OST: 19 pistas en audio/ost + `_canto.json` · coords UESP en `_coords.txt` · 54 pegatinas (bustos recortados; faltan conejo, pocion_fuego, pocion_fuerza, bandido, libro_habilidad → cuadro de clip) · 8 tarjetas com_<id>.png
- `_busquedas.py` adaptado (156 frases) · efectos.py (148 FX, `fx --seco` OK) · armar_musica_ost.py (28 secciones) · _promesas.py (40) · escenas.md · _youtube.py · prompt_miniatura.md · _render_tramos.sh/_tras_render.sh (0-415-830-1240)
- Voz: 7 frases reescritas por sonar a inglés (intro_1, p20_1, p20_2, p16_3, p18_5, p15_5, ag2_2); 5 aceptadas con CER/TAIL por frase (p20_3, cr1_1, p11_1, p2_5, p1_4)

- 30-nov ~10:30: miniatura Flow (variante 2) → salida/miniatura.jpg · evitar_canales +26 (facecam, mods, guías con texto) · audio/musica.wav (28 secciones, sin canto)

## Animaciones nuevas (R48, sumadas a `nucleo/mg_tes.py`)
- `mal_bien` (MAL tachado vs BIEN con palomita + dato + remate) · `multiplicador` (base ×N por etiqueta, barras que se estiran) · `carrera` (barras de % que corren a una meta) · `carga` (mochila que se llena hasta el tope; lo que no pesa aparte)

## Falta
- [x] investigación → … → subir 1-dic 18:10Z · [x] mid-roll + pantalla final → `yt monetizado` · [x] registrar · [x] commit
- (lista original) investigación → guion → voz → seleccionar → idioma_voz → tiempo → beats → busquedas → bajar → hojas → efectos vivos → pegatinas → mapas → efectos.py → OST → ambiente/fx/mezcla → chequeo → promesas → bordes → fx hoja → render → final → verificar → miniatura Flow → youtube.json → subir 1-dic 18:10Z → monetización Studio → registrar → commit

## Cómo retomar (comandos)
```
python fab.py continuar tes_haces_mal
```
