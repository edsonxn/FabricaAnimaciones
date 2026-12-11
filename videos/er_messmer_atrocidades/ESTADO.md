# Las 5 peores atrocidades de Messmer QUE IGNORASTE — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: runa_caida · hueco jue 26-nov-2026 10:00 CDMX (2026-11-26T16:00:00Z = Rykard 23-nov 16:00Z + ciclo 3 d; runa_caida.json)
- estilo: secuencia_yt (gameplay por beat + pegatinas + MG `nucleo/mg_er.py` + mapas tema `er`, OST oficial, SIN Overgear) → doc: docs/estilo_secuencia_yt.md § «Runa Caída»
- etapa: SUBIDO y PROGRAMADO (https://youtu.be/YYeaK_q5wuM, jue 26-nov 12:00 CDMX; reprogramado el 25-nov desde 10:00 por el nuevo horario del canal) · 24-nov · anuncios ACTIVADOS + cuestionario
- siguiente: VIDEO TERMINADO · medir ≈ 3-dic (`fab.py yt metricas runa_caida 90`); `limpiar` al aprobar

## Sesiones (UNA SESIÓN DIRECTO AL MASTER, regla 5-nov)
- alias: «Messmer», «las atrocidades de Messmer», «er_messmer»
- leer al empezar: este ESTADO.md · plantilla `videos/er_rykard_atrocidades/` (herramientas copiadas aquí; su ESTADO tiene el orden exacto de pasos) · docs/estilo_secuencia_yt.md § Runa Caída / REGLA DE ORO / COMENTARIOS / CAMPAÑA
- OJO GPU: otra sesión hace Expediente 141 el mismo día. UN render a la vez: antes de `video`/`final`, comprobar que no hay otro render de `fab.py`.

## Decisiones del episodio (24-nov-2026, «buenos días»: el usuario eligió Messmer de 3: Rennala, Maliketh)
- Duración ≈ 25 min (como los últimos). Voz el Profeta `HNSF1CTQmub252yhXROX` PLANA, `eleven_v4_turbo`; FONETICA Miquella. OST oficial del DLC (bajar_ost.py). Sin Overgear.
- Votación de voz de Godrick: Profeta ≈ 22 vs anterior 4 → se queda (anotado en canales/formula/runa_caida.md).
- Comentarios (leídos 24-nov: 167 nuevos; 198 sin usar ≤ 10 días; tarjetas en pegatinas/com_*.png):
  · PEDIDO Messmer: @Stormycthulhu UgxHbdhbvsllIKdpd-Z4AaABAg («me voy a volver loco esperando») · @sergiojahazielortizcoronad8091 UgyS_O2n-x-GKqkxjtl4AaABAg («El Empalador 🙏») · @Quaerens_veritatem UgzgImyRyHKjdjBkCQx4AaABAg («su propio apodo lo dice») · @LuisGutierrez-iw4vd UgzTki3VLPQeOEt1BKF4AaABAg («hora de comenzar con el dlc») · @RickGonzalez-tc7jq UgxRBIoWmEnn48Wv8DB4AaABAg («de mis favoritos») · @SantiagoJimenez-ui3qc Ugz7NLq2H8saxbXlFO14AaABAg (18-nov, vota Bayle; su pedido de Messmer es del 11-nov) · Alphonse (8-nov) solo en voz, sin tarjeta (> 10 días).
  · AGRADECIMIENTOS: @Shiro-dc9qm ♥4 UgzTQ0w2ZJwz6Nh3Pgh4AaABAg · @quixilero UgzbX3DCRGfAJ_JaDGJ4AaABAg · @UlisesCortezAlvarez UgwOrheEVgtPhGGmRbN4AaABAg · @davidponsmedina7224 UgxdHxlNVRMXvaRRqad4AaABAg · @danielvalenzuela6827 UgzyUmjrE2l-sir6F9d4AaABAg
  · CRÍTICAS con contraburla: @rico_sin_dinero UgzQ8NGWpzIzJX7yDax4AaABAg («¿por qué supones que lo ignoré?») · @pascualvidal Ugxz7Dc9NCilg0P8Lmt4AaABAg («texto de IA»; nunca negar la IA) · @retos9132 UgyPJ2Ulc5FuS9MJVAx4AaABAg («el juego me parece malísimo») · reserva: @XxfergusxX4694 UgwJSlXBno3eEYwuI_x4AaABAg (Messmer y los cornamentados «bajo Leyndell»: corregir solo si el dossier lo desmiente)

## En curso (checkpoint 24-nov)
- ✅ `nuevo` · herramientas copiadas de Rykard (ADAPTAR: armar_musica_ost SECCIONES, _render_tramos.sh V/T, _promesas, _peg_check, _plan) · 15 tarjetas com_* · LANZADO bajar_ost.py (log _ost.log)
- LANZADO subagente: `_investigacion/dossier.md` + mapas/sombras(.jpg, _rejilla) + pantallas/. Si no está, rehacerlo con el molde de Rykard.

- ✅ dossier (subagente) · ✅ guion.py 105 frases, 3 298 palabras (FONETICA Messmer→Mésmer, Queelign→Cuílin, Huw→Jiu) · ✅ voz (cuenta 4, 4 100 créditos; saldo ≈ 59 985) · p1c_0 reescrita («Te llama despojado de luz…»: la toma se comía el inicio); 19 falsas alarmas con umbrales por frase.
- ✅ sfx/ (−18 LUFS, Whisper en inglés OK): s_despojados 11,44 s (qSRYSmEx0z0 29,1-40,5) · s_madre_sanciona 8,54 s (10,5-19,0) · s_maldicion 7,73 s (116,6-124,3) · s_cornamentado 7,84 s (6m4rlHbjecA 0-7,8); post en guion: intro 11,8 · p2b 8,2 · p1b 8,9 · cierre 8,0.
- ✅ pegatinas 52 + 15 com_ (hoja previews/pegatinas_hoja.jpg MIRADA; cornamentado = ER_NPC_Hornsent; `cornamentado_2` = la misma, no usar) · ✅ OST 22 pistas · armar_musica_ost SECCIONES de Messmer.
- ✅ MG nuevos en mg_er: medalla, empalados, tumba, sopa, despojados (previews/mg_prueba_hoja.jpg MIRADA y arreglada) · plan de FX en `_fx_plan.md`.
- ✅ MINIATURA Flow: salida/miniatura.jpg (flow_03: cara real, mano en llamas) + miniatura_alt.jpg (flow_04); flow_thumb dice FALLO pero genera: se bajan con playwright (scratchpad flow_bajar.py).
- ✅ voz 105/105 (seleccionar + idioma_voz «OK todas en es»; 6 oraciones cortas reescritas y regeneradas) · tiempo 1 474,5 s · 171 beats · youtube.json (49 car., 13 capítulos).
- ✅ plan_frases.json (subagente, 244 opciones) → asignar_clips → `bajar -j 4` 171/171 · medir_brillo 0 negros (rehechos 027, 076, 084) · hojas clips MIRADAS: rehechos 093/095 (5 planos fijos de la Anciana seguidos → calles de Belurat), 104 (arena con el Cornamentado), 070 (Leda sin relación → Messmer), 073 (marca «DAN ALLEN GAMING» → Veloketh), 162 (muerte de Messmer en el «Madre… Márika»). recorte_por: tráiler .125 (franjas) y Stride PoTk3y9244M .075 (marca tenue «KINGDOMKEY JT» abajo a la derecha).
- texto_clips: 27 avisos = SUBTÍTULOS DEL PROPIO JUEGO (Leda, Anciana, Cornamentado, Queelign, Messmer) que coinciden con lo que se cuenta → se aceptan (como en Rykard).
- ✅ efectos.py (subagente): 305 FX (27 MG del kit + 103 rótulos + 6 mensajes, 33 fichas, 100 pegatinas, 16 pantallas, 6 mapas, 14 comentarios), anclas 0 malas, huecos 0 · audio/musica.wav OST 1 474,5 s · `FAB_FX_FINAL=1 fx hoja` 16 hojas MIRADAS (0 ⚠) · promesas.md (90) + escenas.md (13) con previews/promesas_01-08 MIRADAS · pegatinas_check (189) MIRADA.

- ✅ chequeo (densidad > canal en todo: MG 7,1/min vs 4,5; pegatinas 2,5 vs 0,7; idioma OK; avisos de sonido = la voz cuenta, no cita; «zamor» viene del efectos.py de Godfrey) · `fx` → audio/fx_voz.wav (montaje del panel cortado) · `mezcla` −14,3 LUFS, pico −1,05 dBTP, voz/fondo 14,5 dB.
- ✅ REGLA 10 (mezcla y MASTER, `_citas_master.py`, Whisper en inglés): s_despojados 26,9-38,9 · s_cornamentado 889,9-898,1 · s_madre_sanciona 1208,7-1217,6 · s_maldicion 1389,5-1397,6, −17 a −19 LUFS con la voz callada → previews/citas_audio.mp3.
- ✅ render por 6 tramos de 250 s (15:31-16:25, 55 min) + concat comprobado 1 474,5 s · `final` → salida/er_messmer_atrocidades_MASTER.mp4 1 778 MB, 1080p, 24:55 con pantalla final + .srt · `verificar` CER 0,0073 (12 avisos = nombres), desfase 21 ms · blackdetect 0 · freezedetect solo la pantalla final · final_hoja MIRADA · marca de Stride comprobada fuera en el MASTER.
- ✅ SUBIDO https://youtu.be/YYeaK_q5wuM privado, se publica jue 26-nov 10:00 CDMX (2026-11-26T16:00Z), miniatura Flow + .srt · registrado en runa_caida.json + BITACORA + fórmula.
- ✅ Studio (navegador integrado): Anuncios ACTIVADA + cuestionario (Violencia 1.ª, Desagradable 1.ª, resto Nada → «Adecuado para anuncios») + Guardar, comprobado al recargar. Tras la SD (≈ 17:15): MID-ROLL marcada y guardada (anuncios «Comprobando») · pantalla final IMPORTADA de Rykard (TQzVTYfpc80) 24:34-24:54 = Suscribirse Runa · Mejor opción · Último vídeo · Canal Crónicas de Tamriel, comprobada al recargar · `yt monetizado YYeaK_q5wuM` ✅ (0 pendientes).

## Sesiones
- 24-nov (UNA sesión, «buenos días»): investigación → guion → voz → clips → efectos → render → MASTER → subida → monetización. Para seguir: «continúa el video messmer».

## Falta
- [ ] **sáb 28-nov 12:00 CDMX (48 h): medir.** ≥ 4 500 vistas = normal (Godfrey 4 683, Morgott 4 465); < 3 300 = caída como Rykard → Studio «Probar y comparar» con las 3 miniaturas: `salida/miniatura.jpg` (actual) · `salida/miniatura_B_tu.jpg` («LA LLEVASTE TÚ») · `salida/miniatura_C_dioses.jpg` («DIOSES EMPALADOS»); títulos alternativos en youtube.json. Diagnóstico: `canales/formula/runa_caida.md` § DIAGNÓSTICO (26-nov).
- [ ] `limpiar` al aprobar (segmentos/ y tramos en salida/)
