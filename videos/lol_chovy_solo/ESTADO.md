# CHOVY se quedó SOLO — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: Crónicas de ligoleyen (UCXU8DV4QJ24yhwXmrR_eLhw, sin json, subida por Studio) · publicar lo antes posible (R49)
- estilo: DOCUMENTAL POLÉMICO = kit `nucleo/mg_docu_lol.py` (MG pre-renderizados como clips) + VOD/videos reales de YouTube → docs/estilo_mg_docu.md § «Tema LoL»
- etapa: SUBIDO y PROGRAMADO lun 30-nov 18:00 CDMX → https://youtu.be/Hj8hPMxTjEw (monetizado, A/B título+miniatura, .srt, pantalla final)
- siguiente: anotar vistas a 48 h y 7 d en canales/formula/cronicas_lol.md; `fab.py lol_chovy_solo limpiar` cuando él lo apruebe

## Decisiones del episodio (30-nov-2026, el usuario: «agarra la mejor idea»)
- tema: Chovy pierde la final de Worlds 2026 (14-nov, 1-3 BLG) y HLE le quita a Kiin (26-nov) y Canyon (24-nov); Chovy sube «2027 Gen.G» (27-nov)
- R49: noticia de 3-6 días → el GANCHO es el personaje (la maldición de Chovy), la noticia es el remate. Publicar cuanto antes.
- temperatura 7/10: estructura de JUICIO (acusación → pruebas → defensa → veredicto «tú decides»); burla de canal, sin insultos.
- duración 12-14 min · voz JC (4XUsiqPDK4UACIM2BILe, eleven_v4_turbo) · título provisional «CHOVY se quedó SOLO: HLE le ROBÓ a sus campeones»
- R48: las 8 del kit LoL son nuevas (L01-L08) + ≥ 3 más propias de este video
- Fórmula del canal y por qué: canales/formula/cronicas_lol.md § «FÓRMULA VIGENTE — 30-nov»

## En curso (checkpoint)
- 30-nov: guion + voz (46/46, voz_aceptada.json: rechazos solo por nombres en Whisper) + idioma OK + tiempo + beats. Título «CHOVY se quedó SOLO: 8 Mundiales y cero títulos».
- VOD final: investigacion/vod_final.md (offsets G1 15825 · G2 19801 · G3 24540 · G4 28121). ⚠ el «+6,5 mil de Gen.G en G4» (Insider Gaming) es FALSO → guion corregido (pelea del Barón min 26, 3x1 BLG).
- Comentarios: investigacion/hacer_coms.py → pegatinas com_*.png (6 gracias + 3 críticas, 21-23 nov); `yt repetidos` OK.
- MG: mg_chovy.py (12 escenas; nuevas: vitrina, linea, camino, cartas, traspaso, plantilla) + mg_tiempos.json.
- 30-nov tarde: efectos.py escrito (102+9 FX anclados con W()); MG en 4 procesos (_mg1-4.log; 1,4 s/cuadro, caso hecho); medios_locales.py y vivos_audio.py copiados.
- R46: @Aguirre_29 FUERA (su hilo ya salió en tl_josedeodo) → @xxluffykunxx («que bueno q botaron por fin a doran»), criticas_0 re-voz aceptada; escenas sin cambio.
- Sharvel: la foto de LoL Esports era silueta → Leaguepedia «DK.C Sharvel 2026 Split 1». Anuncios HLE: cuchillo CANYON 129 s, lona KIIN 109 s, chamarra CAREER 114 s.
- Música: biblioteca (t1_blg_caida 1 · lol_final_previa 8 · ig_lyon 1 · cfo_kc_worlds 1 · lol_worlds_2026 1 · lol_final_analisis 10) → audio/musica.wav.
- Miniatura: miniatura/elegida.jpg («CHOVY / SE QUEDÓ SOLO», silla sola) + alterna.jpg · youtube_texto.md · promesas.md (28).

## Hecho
- 30-nov: fx (110 efectos, 83 sonidos) → render en 14 tramos (render_par, 1 a la vez) → vivos_audio → mezcla (−14,4 LUFS) → final → verificar (CER 0,023; solo nombres) · MASTER 8:32
- 30-nov: Studio: subido Hj8hPMxTjEw, título/descr./18 etiquetas, A/B (elegida roja · alterna azul + «CHOVY perdió la final y Gen.G lo dejó SOLO»), no niños, IA No, anuncios + mid-roll + «Nada de lo anterior», .srt es-419, pantalla final importada, programado 18:00 CDMX
- Kit LoL: nucleo/mg_docu_lol.py + prueba canales/arte/cronicas_lol/prueba_docu/demo_lol_docu.mp4 (48 s)

## Falta
- [ ] vistas 48 h / 7 d en la fórmula · limpiar (con su OK)

## Animaciones nuevas
- vitrina del palmarés con el hueco del Mundial iluminado · línea de 8 Mundiales con el verdugo de cada año (tachón) · camino iluminado hasta la final
- cartas de las 4 partidas que se voltean (campeón de Chovy, asesinatos, duración) · traspaso de camisetas GEN→HLE con fechas · plantilla Gen.G antes/después

## Sesiones
- 30-nov (1 sesión, directo al MASTER): tema → guion → voz → MG → montaje → render → Studio. Lección: los MG de mg_docu tardan 1,4 s/cuadro (el desenfoque de `componer` a resolución completa); repartir en 4 procesos.
- Para seguir: «continúa el video lol_chovy_solo»
