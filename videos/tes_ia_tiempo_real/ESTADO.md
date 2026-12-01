# SKYRIM con IA en tiempo real: los NPC me CONTESTAN — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_tamriel · meta: siguiente hueco del canal (Claude lo calcula al subir) · ~10-11 min (híbrido: 3,3 min de gameplay propio + Profeta)
- estilo: secuencia_yt + GAMEPLAY PROPIO de OBS (bloques con `post` + PISTA voz=True + clips `_obs.py`) · voz SOLO el Profeta (cuenta 3; la 4 vacía hasta 16-dic) · OST de Skyrim → doc: docs/estilo_secuencia_yt.md
- etapa: CERRADO 1-dic ~17:00: SUBIDO rwSbYRNrpJ0 (programado vie 4-dic 12:11 CDMX = 2026-12-04T18:11Z); monetización Activada + MID-ROLL + cuestionario («Adecuado»), `yt monetizado` hecho; «Uso de IA: Sí»; pantalla final (2 videos arriba + suscribirse + canal Radio Yermo «Fallout, con la misma receta»)
- siguiente: nada en este video. A 7 días: medir retención del gameplay sin cortes y subs de Radio Yermo (docs/estilo_secuencia_yt.md § Canal hermano, punto 8)

## Sesiones (una sesión, directo a MASTER, regla 5-nov · «continúa el video tes_ia_tiempo_real» retoma aquí)
- alias: video de la IA en Skyrim, el mod de IA, video del mod, tiempo real
- vista previa: ninguna (directo a MASTER)
- leer al empezar: este ESTADO + docs/estilo_secuencia_yt.md § Tamriel; receta = videos/tes_haces_mal/ESTADO.md; OBS = videos/wow_addons_forever/_obs.py

## Decisiones del episodio (1-dic-2026, el usuario)
- Tema propuesto por él: SU prueba técnica de IA en Skyrim (D:\EddaSkyrim; ElevenLabs Agents voz a voz). NUNCA llamarla «Edda»: «prueba técnica, todavía sin nombre, del dueño del canal».
- Análisis previo: los 2 videos más vistos del canal son tutoriales de Mantella (55 580 / 48 608, ×20); rival real 2026 = SkyrimNet; en español ya lo hicieron IlloJuan/Matíasypunto/Borja Pavón (hace 1-2 años, Mantella).
- A la mitad: la va a compartir, advirtiendo que es caro (XTTS era más barato, esto mucho más rápido); primera versión, hecha en una tarde (30-nov 16:50-23:09), con fallas, va a mejorar.
- Al final: anuncio rápido de un 2.º canal de gameplays con IA (cuando esté listo lo anuncia). Radio Yermo solo en pantalla final.
- Voces de los NPC = clonadas del doblaje (`clonar_voces.py`, «uso personal»): al subir, marcar «contenido alterado o sintético»; avisado al usuario.
- Saldo: la cuenta 4 de ElevenLabs llegó a 131 000/131 000 durante la grabación (se renueva 16-dic) → por eso dejaron de contestar.

## Datos medidos (scratchpad: grab_trans.json, ondas.png)
- Latencia (fin de su voz → inicio del NPC, onda a ojo, sin cortes): velocidad/Lucan 1,35 · Dorthe 1,75 · Embry 2,45 · queso/Camilla 2,7 · saldo 3,0 · Dorthe 3,5 · Frodnar 3,55 · vendes/Lucan 3,65 · saludo grupo 4,0 → mediana 3,0 s.
- Costo (`D:\EddaSkyrim\puente\gasto.py`): 22 pláticas, 61,3 min, 27 425 créditos (~447/min), LLM 0,59 USD; la grabación = 5,1 min, 2 240 créditos.
- El mostrador lo abre CAMILLA (menú de compra a ~70 s), no Lucan. Subtítulos del juego muestran quién habla.

## En curso
- 1-dic ~14:30 ◐: guion.py escrito (borrador 17 escenas, 9 bloques de gameplay en GAMEPLAY). Verificando con fuente: Herika, Mantella, SkyrimNet, NVIDIA ACE, Ubisoft Teammates, Todd Howard (subagente).
- 1-dic ~13:50 ◐: investigacion.md hecho · sfx/g_*.mp3 cortados (`_cortar_audio.py`) · 5 MG nuevos en mg_tes (relevos, cronometro, latencias, creditos, nota; docstring pendiente) · voz generada (cuenta 3, 1 401 cr) y seleccionada 65/68 (CER/TAIL por frase en guion.py); regenerando historia_2, futuro_8 y cierre_3 (idioma) · 6 tarjetas com_ · pegatinas Fandom + bustos `<npc>_cara.png` · pantallas/ (mantella, skyrimnet, nvidia_ace, teammates; Nexus bloquea) · OST copiado + armar_musica_ost.py (falta adaptar SECCIONES).
- 1-dic ~14:00: el usuario recargó 10 USD en la cuenta 4 (55 000 cr) y va a grabar OTRO tramo: sale de la tienda e interactúa AFUERA (que se vea que funciona en cualquier lado) → nueva escena con `post` + bloque en GAMEPLAY + `_cortar_audio.py` antes de `tiempo`. `tiempo` falló solo porque faltaban frases (memoria: otra sesión CNB armar_v3 ocupaba 6,8 GB; usar FAB_WHISPER_INT8=1).

- 1-dic ~14:50 ◐: ACTO NUEVO afuera en guion.py (recarga → lento Sonnet 5,75 s → cambio de modelo → rapido1-5 con 6 bloques Haiku de OBS3, sin cortes; compartir: sin tarjeta de video / nube / modos / órdenes por voz). GAMEPLAY con 3.er elemento = grabación (`guion.bloque()`); `_cortar_audio.py` multi-fuente: 16 g_*.mp3. Voz 88/88, idioma OK, `tiempo` + `beats` OK = 18:39. Siguiente: `_obs.py` (multi-fuente) → busquedas/bajar → efectos.py.

- 1-dic ~15:40 ◐: `_obs.py` (post alineado + relleno sin repetir, EVITAR cargas/negro/tronco) + bajar → medios 130/130 revisados en hoja · 6.º MG nuevo `tira_tiempos` · efectos.py escrito (16 PISTAS g_* voz=True, 6 MG nuevos, 4 pantallas, 6 com_, caras) y `fx --seco` OK.
- 1-dic ~16:20 ◐: OST (14 secciones sin canto) · mezcla −14,3 LUFS (gameplay a nivel de voz: −14 a −17) · chequeo (idioma OK, sin repetidos; texto quemado = HUD de los mods salvo scene-010, rehecha) · 3 mapas + MG nube · promesas 41/41 (`_promesas.py`, previews/promesas_01-04) · fx hoja revisada: caras sin lupa/vitral, posada en polaroid, Todd sin tapar, scene-035 = OBS propio (grupo + Frodnar) y scene-107 rehecha.
- 1-dic ~16:30 ◐: render por tramos (3 × ~5 min) → MASTER 1 754 MB · verificar OK · `_citas.py` (bloques g_* en su sitio real, Whisper + nivel vs música): 16/16 se oyen → previews/citas_audio.mp3 · `yt subir` → rwSbYRNrpJ0 (miniatura, .srt, sintético) · Studio: anuncios Activada + cuestionario (Violencia 1.ª → «Adecuado») · registrado en publicados + BITACORA · commit b1e2698.
- 1-dic ~17:00 ✅: Studio tras la SD: mid-roll marcado (y espacios ya puestos en el editor); pantalla final con plantilla «2 vídeos» subidos a lo alto + suscribirse abajo a la izquierda + canal Radio Yermo abajo a la derecha; «Uso de IA: Sí» comprobado (la API no lo devuelve en GET). Hecho por Chrome: el navegador integrado sigue con la ventana de inicio de sesión de Google (ElevenLabs) abierta.

## Animaciones nuevas (R48, sumadas a nucleo/mg_tes.py)
- `relevos` — carrera de relevos (voz → texto → IA → voz) contra la «llamada» de una sola línea; reusada con cambios para «tu PC → internet → la nube».
- `nota` — la nota que el juego manda a la IA, escrita a máquina; reusada para la página de personalidad de Embry.
- `cronometro` — respuesta medida en la onda, congelada en el segundo real (Lucan 1,35 s · Gerdur 5,75 s).
- `latencias` — barras de las 9 respuestas de la tienda con mediana.
- `tira_tiempos` — modo listo vs modo rápido: puntos que caen y se apilan, rombo en la mediana.
- `creditos` — saldo de 131 000 créditos que se vacía mientras sube el reloj de plática.

## Falta
- [x] todo: investigación → … → citas · miniatura · subir · monetización + mid-roll · pantalla final · registro · commit

## Lecciones de este video (solo lo no obvio)
- Un detector de silencio con umbral bajo dio 1,39 s en un turno que en la onda es 3,0 s (ruido tomado por voz): medir la latencia MIRANDO la onda con las palabras de Whisper.
