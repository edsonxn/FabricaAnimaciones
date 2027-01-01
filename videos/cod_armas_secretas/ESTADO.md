# Los 20 secretos de las ARMAS de los Zombies de CoD — ESTADO
- canal: cronicas_cod · meta: lun 4-ene-2027 13:00 (19:00Z) CDMX
- estilo: secuencia_yt → docs/estilo_secuencia_yt.md (regla de oro)
- etapa: voz grabándose (31-dic ~16:20)
- siguiente: revisar la voz y planear clips con §3 del expediente

## Fuentes y tema
- canales/formula/_expedientes/cod_4ene.md + canales/formula/cronicas_cod.md (31-dic). Molde: videos/cod_prohibidos/. Imágenes de la wiki en pegatinas/_orig (111), citas del juego en sfx/_orig.

## Decisiones sin el usuario (§R79)
- Tema elegido con datos: Zombies es lo que más crece en el canal; «armas» no se había hecho.
- Salen del expediente: letrero de la Sliquifier (sin prueba) y las dos Mark III del tráiler. Entran PM63 «Tokyo & Rose», Wave Gun y dispositivo Gersh; Five queda en un solo puesto.
- KT-4 (Unidad 731): tono serio, sin burla ni cifra única. JGb215 = coordenadas: se dice como teoría.
- Citas de audio: p18 mono (medios/_audio/2aGtzDEjqns.m4a), p02 Pack-a-Punch_Extended_Jingle, p01 Jebediah_Record4; segundos en sus .json (`_oye_citas.py`).
- @Troikæ, @johngutierrez764 y @Gpaton130 se quejan de la voz IA: no se contestan; contárselo a Edson.
- Atlas: 0-10 % y solo al inicio; puede no llevar.

## En curso
- voz lanzada en segundo plano → `_voz.log`; luego en turno `seleccionar` + `idioma_voz` y `tiempo`

## Falta
- [ ] seleccionar, idioma_voz, tiempo  - [ ] beats y clips (YouTube bloquea a ratos: no insistir)  - [ ] ≥ 3 animaciones nuevas y efectos
- [ ] promesas.md  - [ ] música OST  - [ ] mezcla, chequeo, MASTER  - [ ] miniaturas + idiomas + A/B  - [ ] subir, anuncios, pantalla final

## Animaciones nuevas (§R48, 31-dic) — `nucleo/mg_cod_armas.py`, hoja `nucleo/previews/mg_cod_armas.jpg` mirada
- `forja` (el Pack-a-Punch renombra: p13, p11, p10, p09) · `banco` (lupa sobre el arma real: p20 (.385,.47, radio=225, aumento=1.6), p05, p04) ·
  `leet` (p19, con la grosería tapada) · `coordenadas` (p05, sello TEORÍA DE LOS FANS) · `microondas` (p17, foto `Wave_Gun__Max_Wave_Gun_firing_third_person_BO3.jpg`).
- Voz grabada 31-dic (111 frases, cuenta 4).

## Efectos (31-dic, 16:25)
- `efectos.py` ✔ 125 efectos y anclas comprobadas contra el guion con `_hoja_suelta.py [A-B]` (sirve ANTES de tener tiempos; hojas `previews/_suelta*.jpg`, miradas).
- Citas originales recortadas ✔ `sfx/cita_mono|cita_pap|cita_jeb.mp3`; los `post` de p18/p02/p01 (13, 16 y 16 s) les dejan sitio.
- ✔ (16:40) Fotos reales puestas: Mary Mallon y la Unidad 731 (Wikimedia Commons, dominio público, vía Wikipedia) y Orión de la Uranometria de Bayer (Commons). Van en los créditos.
- Clips: `_tramos.txt` (13 videos) se baja solo tras los de Tamriel → `bodega/_crudo/`, luego `_hoja.py <id>`.
- Sigue: tiempos (`_sel.log`) → `fx --seco` → clips → promesas → música → MASTER.
- [x] TEXTOS: `_youtube.py` → `youtube.json` en 7 idiomas (correrlo tras clips y tras el render) · MÚSICA: `armar_musica_ost.py` listo, `audio/ost/` con 16 pistas · VOZ ◐: 18 excepciones de ortografía cotejadas y 2.ª y 3.ª toma de p19_3, p17_1, p05_1 (`_voz3.log`, `_sel3.log`)
- MINIATURAS ✔ (31-dic, Flow Nano Banana 3, 0 puntos; sin subir): `salida/miniatura.jpg` «20 SECRETOS» (Ray Gun sobre su plano, zombi detrás) + `_en/_pt/_ar/_id/_ru` · A/B `miniatura_ing/atlas_a.jpg` «FIRMA OCULTA» (Wunderwaffe en expediente, etiqueta JZ) y `atlas_b.jpg` «¿QUÉ SE TRAGÓ?» (la Colt sale del Pack-a-Punch) · hoja `previews/miniaturas.jpg` · ingredientes `miniatura_ing/subir/` · proyecto https://flow.google.com/project/96a22c30-607d-4a2f-a661-6234ee9283d3
- [31-dic 17:20] VOZ 111/111 ✔ · TIEMPOS ✔ 1012,9 s (118 beats, NO recorrer `beats`) · 125 efectos revisados con tiempos reales en `previews/ef_*.jpg` (5 corregidos) · `audio/musica.wav` ✔ · 8 miniaturas ✔ · falta: clips, promesas, mezcla, chequeo, MASTER
- [31-dic 17:55] ◐ CLIPS con descartes propios nunca publicados: 111 frases = 34 con clip (17 completas, 17 cortas) + 3 tapadas + 46 «POR MIRAR» (esperan `_tramos.txt`) + 28 sin fuente (p12_2-4, p11_1-4, meta1, p10_1-4, p09_0-3, p07, p04_3-4, p01_1-3). 7 de 118 beats ya en `medios/`. Al bajar algo: `_hoja.py <id>` → cortes en `_plan_clips.py` → `asignar_clips.py cortar` → `hoja` → `colocar` (en carril_cpu; NO `beats` ni `bajar`). ⚠ SÍMBOLOS: en World at War los zombis de cerca llevan runas «SS» en el cuello, y Kino de BO3 tiene estandartes con águila y cruz de hierro; lista de segundos prohibidos al inicio de `_plan_clips.py`.
- Pista en inglés (§R90): textos y voz ✔ 31-dic (`doblaje_en/`, 111/111 frases, 6 aceleradas, máx. ×1.10, 0 «NO CABE», ~2 650 créditos, cuenta 2); falta mezclar tras la mezcla original (`nucleo/doblaje.py … en mezclar` en `turno.py`), oírla/pasarla por Whisper y subirla en Studio (y quitar «Narrated in Spanish» de la descripción EN).
