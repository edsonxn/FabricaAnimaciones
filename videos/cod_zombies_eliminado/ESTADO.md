# Las 20 cosas ELIMINADAS de los Zombies de Call of Duty — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_cod · «Expediente 141», 9.º largo · meta: lun 30-nov-2026 13:04 CDMX = 2026-11-30T19:04:00Z (horario 13:00, ciclo 3 d; candado de 72 h desde protagonistas 19:03Z)
- estilo: secuencia_yt (gameplay de YouTube por beat + pegatinas + MG `nucleo/mg_cod.py` + sonido original + OST oficial) → doc: docs/estilo_secuencia_yt.md
- etapa: ✔ SUBIDO y PROGRAMADO lun 30-nov-2026 13:04 CDMX · https://youtu.be/upGOacb9se8 (privado → público solo; miniatura Flow y .srt cargados; no monetizado)
- siguiente: medir ≈ 7-dic contra Mandela Zombies (`yt metricas cronicas_cod 90`); `fab.py cod_zombies_eliminado limpiar` cuando el usuario lo apruebe

## Sesiones (UNA sesión directo al MASTER, regla 5-nov) — «continúa el video cod_zombies_eliminado»
- alias: «zombies eliminado», «cosas eliminadas de zombies», «cod eliminado»
- leer al empezar: este ESTADO.md · plantilla `videos/cod_protagonistas/` y `videos/cod_mandela_zombies/` (guion.py, efectos.py, _escribir_busquedas.py, _citas.py, _promesas.py, armar_musica_ost.py) · `canales/formula/cronicas_cod.md` § FÓRMULA VIGENTE
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | investigación → guion → voz → pegatinas → OST → efectos → render → subir | ✔ 29-nov | buenos días: el usuario eligió Expediente 141; tema por datos (Claude) |

## Decisiones del episodio (29-nov-2026)
- tema: «Las 20 cosas ELIMINADAS de los Zombies de Call of Duty». Datos (`yt metricas` + `ideas --actualizar` 29-nov): Mandela Zombies 7 773 vistas en ~5 d (mejor arranque del canal); Mandela genérico cansado (parte 3 ×0,46); fuera: MZC «Obscure Zombies Trivia» ×4,55/×2,2/×1,6, The Rabbit Hole «50 cosas ELIMINADAS de Zombies». Variable cambiada respecto a Mandela Zombies: «lo que recuerdas mal» → «lo que nunca llegaste a ver» (R46: secretos DE VERDAD).
- duración (Claude): ~15 min, cuenta regresiva de 20.
- voz: Damián (`BPwS5yO6aXvwg8auqNwS`), eleven_v4_turbo, PLANA: [serious], [deadpan], [short pause]. FONETICA alemana de cod_mandela_zombies (Nacht, Kino, Verrückt, Der Riese). Turbo (H1): NO (ningún comentario nuevo lo pide).
- Comentarios (29-nov, `yt comentarios cronicas_cod 10`, ninguno ✗): agradecimientos @yeisontorresgamboa2118 («me gusta tu manera de editar», UgzQosPZLyM1fYVeE914AaABAg) · @blacknoirmitico («Están chidos tus vídeos», UgwKcw7jsGrbMDUzG_14AaABAg) · @user-Geo_INFNT («el video perfecto para comer», Ugysccdew_vVzRJLHzF4AaABAg) · @SLBr-r6i («por esto pago el internet», UgyDTahzuCd2yOY2I8B4AaABAg) · @eduardogutierrez642 (los veteranos de WaW, UgwrTBfLYzVeNEZNDPx4AaABAg). Pregunta abierta: @urielromero5532 (mapa nevado en torre con gigantes y Kar98 en un ciber, UgzoADkcnhqfvlyVctx4AaABAg). Críticas con contraburla: @elcatpan7221 «Puro ai slop» (Ugw1yNkGhDvCaL5mqmN4AaABAg) · @syphonfilterseductiongamep9304 (Blundergat morada solo en un custom, UgyqImYUxyOFp1M6P9N4AaABAg).
- OST: 9 instrumentales oficiales de Zombies NUEVAS en el canal (`audio/ost/_catalogo.txt`, bajadas).
- Ritmo de canales (R05, 29-nov): Radio Yermo 7 d y T Menos Cero 10 d (aprobado por el usuario).

## Hecho (29-nov) — antes «En curso»
- HECHO: investigacion.md (20 + 5, todos con clip ✔) · guion.py (27 escenas, 98 frases, ~1 970 palabras) · voz Damián cuenta 4 (≈2 700 créditos; saldo ≈ 32 200; la cuenta 3 da 401 «payment_issue») · idioma_voz OK (nombres alemanes de la lista y «tower defense / AI slop / Max Ammo» reescritos en español) · tiempo 883,75 s · beats 103 · busquedas.json (`_escribir_busquedas.py`, CITAS p20/p19/p14 alineadas) · citas recortadas a −18 LUFS y comprobadas con Whisper: s_nikolai, s_jugg, s_firesale, s_jfk, s_kaboom (Kaboom + 2 Instakill), s_blundell (solo audio).
- Incidente: `seleccionar` caía por memoria (58 procesos de Claude = 24 GB de commit); tras reiniciar la PC, 26 GB libres y salió.

- HECHO (29-nov noche): 103/103 clips revisados (31 sucios rehechos o con `recorte_por` en guion.py) · pegatinas (hoja mirada) · MG nuevos `borrado` y `carpeta` en mg_cod.py · efectos.py 176 efectos + 26 PISTAS · OST `audio/musica.wav` · mezcla −14,07 LUFS, voz/fondo 14,2 dB · `fx hoja` FINAL revisada (9 hojas) · promesas.md (32 ✔) · escenas.md (todo clip real).
- Miniatura Flow lista (`salida/miniatura.jpg`, variante 1: «ZOMBIES» + sello «ELIMINADO» + Torre Eiffel; `prompt_miniatura.md`) · `_youtube_json.py` reescrito (capítulos, fuentes, OST).
- 1.er MASTER (13:22) rechazado por la hoja final: 056 enseñaba la entrevista de Jimmy Zielinski (→ making of @231: Diner en el editor) y 057/065/075/083/084 dejaban trozos del número ajeno y del marco (recorte_por ampliado). Re-render completo OK (MASTER 14:30, verificar sin desfase; citas 6/6 en la mezcla final, `previews/citas_audio.mp3`).
- Aceptado: 045 lleva 2 s de «TAKES APPROX 30 SECONDS» del uploader.

## Falta
- [x] investigación · [x] guion · [x] voz · [x] beats/clips · [x] MG/pegatinas · [x] sonido/mezcla · [x] render · [x] miniatura Flow · [x] subida (canal no monetizado)

## Lecciones de este video (solo lo no obvio)
- `CAMARA` de efectos.py solo mueve FOTOS: para quitar marcas de agua/números de un CLIP se usa `guion.SECUENCIA["recorte_por"]` {beat: (izq, arriba, der, abajo)}.
- `video --rehacer` NO existe en el motor secuencia (solo `--tramo`, que saca un archivo aparte): un arreglo visual = render completo (~20 min). Mirar `final_hoja` y la hoja de bordes de los clips con número ajeno ANTES del primer render.
- `bajar N --rehacer` ignora `--q` si el beat tiene URL fija: editar busquedas.json o pasar `--url`.
