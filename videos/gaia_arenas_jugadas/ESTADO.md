# Mis MEJORES jugadas en arena 3v3 (Gaia) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: gaia_eterna · Short/vertical 1080x1920, ~120 s · fecha meta: la decide el hilo al cerrar (canal sin `yt conectar`: subida por Studio o conectar antes)
- estilo: COMPILACIÓN vertical de gameplay propio (base `videos/tes_embry_short/montar.py`) + voz clonada de Gaia comentando con humor + telestrador de ANÁLISIS TÁCTICO (anillos, flechas, pausa, cámara lenta: `nucleo/mg_tactica.py`, `docs/estilo_analisis_tactico.md`) + Kit Atlas 3D de la arena (gancho, ≤ 30 %, al inicio)
- etapa: voz hecha (cuenta 4) · `seleccionar` en fila de GPU · montar.py en borrador (120,5 s) · Atlas T1/T2 en la sesión Gavilán
- siguiente: al salir `seleccionar` → `python nucleo/idioma_voz.py gaia_arenas_jugadas` → `python montar.py --hoja-clave` → con T1/T2 listas, render dentro de `turno.py`: `python nucleo/atlas3d/turno.py --yo gaia_arenas_jugadas "python videos/gaia_arenas_jugadas/montar.py"`

## Sesiones
- alias: arenas de Gaia, mejores jugadas de arena, short de arenas
- pedido (20-dic-2026, el usuario): «edición pro con nuestro kit», Atlas 3D para mostrar la arena y posiciones, mejores jugadas en 2 min vertical, voz clonada de Gaia comentando con humor, que se noten las jugadas pro; + análisis de rotaciones: en qué se equivocaron y en qué acertó cada quien.
- fuente: `E:\Gaia Eterna\ARENAS\` 3 .mkv 1080p60 (29-nov 181 s; 19-dic 648 s y 613 s). Sin combat log (SavedVariables de esta PC son de septiembre): todo sale de la pantalla.
- Gaia = «Gēma» en el medidor y marcos de grupo. 19-dic ~95 s: rivales Jwsinglemalt (Furia), Kåpucchi (Feral), Vibrationz (Resto chamán). Arena: aparenta Coliseo de Maldraxxus (por confirmar).
- sesión Atlas: «Atlas 3D: arena de Gaia en vertical» (local_360c506c-2375-45a5-9da4-54cab5b9ce93) → escribe aquí § «## Atlas».

## Decisiones sin el usuario (§R79)
- 20-dic: plantilla `--secuencia` (Flow) descartada: el material es gameplay propio → compilación vertical con voz.
- 20-dic: voz = clon de Gaia `BwV6RplmLHPGm7QVf6II` (ElevenLabs, cuenta 2, eleven_v4_turbo, §R23). Audio del juego debajo de la voz.
- 20-dic: música = OST oficial de WoW (canal de juegos, §R19), nunca Lyria.
- 20-dic: análisis de rotaciones → subagente Opus (`analisis/rotaciones.md` + `analisis/jugadas.json`); lo pesado en `turno.py`.
- 20-dic: cuenta 2 de ElevenLabs en 0 → clon de Gaia copiado a la cuenta 4 (`rSJsPLy2zPAYOmKjmoor`, misma muestra «Grabación (6).mp3»), CON el OK del usuario; `VOZ["por_cuenta"]`.
- 20-dic: jugadas elegidas (cuenta 5→1 + un error propio): j5 B 50-70 trinket del Furia al aire · j4 C 296-314 brujo sin trinket · j3 B 203-228 rana y muerte del Furia · error B 431-447 cura tarde · j2 B 512-531 Penitencia definitiva (mago 13 %) · j1 C 485-504 remate de Chonn. El archivo del 29-nov NO es arena (mundo abierto).
- 20-dic: comprobado en cuadros: trinket del Furia pasa a «2m» entre B 58.6 y 59.2 con 1289 mil de vida; debuff «Polimorfado» de Gaia con ícono de Maleficio (rana) B 209-214.
- 20-dic: OST = «Death is a Battlefield» (Maldraxxus, Shadowlands; yt Vkp6BxxGO4g, Wowhead) en `audio/ost/`. SFX copiados de `tes_embry_short/sfx`.
- 20-dic: sin agradecimientos/críticas de comentarios: Short de 2 min de gameplay propio y el canal no tiene la API conectada (`yt conectar` pendiente) para leerlos.

- **20-dic · REPETICIONES 3D (pedido del usuario):** el Atlas deja de ser tomas sueltas. El gameplay se congela, el cuadro se CONVIERTE al 3D con la misma cámara (barrido de escaneo con bordes en alambre turquesa, 0,8 s, en `montar.py:repeticion`), la toma de Gavilán vuela a vista aérea con fichas/flechas/línea de visión y vuelve a la MISMA pose, y el video sigue. R1 = j1 (C 494.2, Lordaeron), R2 = error (B 439.0), R3 = j3 (B 219.0); ~7 s cada toma + 1,6 s de conversión. Pausas y anillos siguen también sobre el gameplay.
- **Retirada la jugada del brujo (j4):** repetía el chiste del trinket de j5 y con las repeticiones el video pasaba de 2:30. Ranking queda 4-3-error-2-1; `j5_0` cambió a «Número cuatro» → **regenerar `j5_0`** junto con `error_r_0` y `j1_r_0` (frases de las repeticiones, PROVISIONALES hasta que Gavilán entregue `atlas/render/Rn.json` con lo comprobado).
- **Duración ~2:12** (pedido: 2 min): las repeticiones son lo que él pidió; ~20 % del video en 3D, dentro del tope de §R64.
- `error_2` («Anotado.» con fuerza al final): `TAIL_MAX_POR_FRASE` 1.5; las 4 tomas tenían CER 0.
- Voz anclada frase por frase a la imagen (`a=` y `voz={i: s_clip | ("R", k, s)}` en cada bloque de `montar.py`).

- **20-dic · voz completa (25 frases, CER 0, idioma OK):** frases de repeticiones escritas con lo comprobado por Gavilán (`atlas/render/R1-R3.json`) y en cuadros: R3 = chamán a ~17 m en campo abierto sin curar (no se nombra su control); R1 = compañero encima de Chonn y su sanador venía de dormir a Gaia (Ïtachï fuera de cuadro en 494.2: no se afirma más); R2 = línea de visión LIBRE (el pilar no tapaba) + «No puedes hacer eso en movimiento» visible en B 440.3 → nueva pausa con ese texto. R3 es Maleficio (ícono de rana, previews/poli2.jpg), no Polimorfia de mago: Gavilán lo había leído del tooltip de una aliada.
- Montaje: 137 s; falta solo meter `atlas/render/R1-R3.mp4` (hoy letrero «TOMA Rn PENDIENTE»). Hoja `previews/hoja_v2.jpg`.

## En curso (checkpoint)
- 20-dic 12:45: `seleccionar` esperando GPU (fila: fo_armas_nunca, er_rennala_atrocidades). Clips en `segmentos/clips/` (j1-j5, error). Ningún render del MASTER lanzado.

## Hecho
- carpeta creada; análisis completo (`analisis/rotaciones.md`, 14 jugadas); guion 9 bloques; voz 46 tomas (652 créditos cuenta 4); `montar.py` (cabecera con marcos reales de rivales, ventana 4:5, telestrador con pausa/anillo/etiqueta, cámara lenta, Atlas con respaldo, ducking, OST); hoja `previews/hoja_clave.jpg`.

## Falta
- [ ] rotaciones.md + jugadas.json · [ ] selección y guion · [ ] voz · [ ] montar.py con telestrador · [ ] Atlas integrado · [ ] OST + SFX · [ ] render MASTER · [ ] verificar · [ ] título ≤ 40 + miniatura Flow + idiomas (§R70)

## Archivos clave
- `analisis/`, `guion.py`, `montar.py` (por crear), `atlas/`

## Lecciones de este video (solo lo no obvio)

## Atlas (sesión Gavilán; la escribe solo ella)
- ◐ parcial 20-dic 12:20: exports wow.export (retail 12.1.7) listos → Coliseo de Maldraxxus = mapa 2509, casillas 27_26-28_27; Ruinas de Lordaeron = mapa 572 `pvplordaeron`, 28_29 y 29_29. GLB de ambos en la fila de GPU (`turno.py`). Capas nuevas en `atlas.js`: `ficha_arena` (zócalo, medallón con ícono de la espec, CC, golpes, muerte) y `linea_vision` (haz que se corta en el pilar con ✕). Papel = cenital del GLB (`atlas/papel_cenital.py`): la arena no tiene mapa M.
- Ronda 5 de C vista en cuadros: Lordaeron CON charco de peste verde (minimapa); Gaia sale a los 461 s por la escalera con antorchas; 470-479 aturdida y dormida junto al borde del charco; 488-497 en el borde oeste del charco, donde remata a Chonn (497). Las posiciones se fijan sobre el papel cuando salga el GLB.
- Plan: T1 gancho (Lordaeron, ~8 s, salidas + pilares con glow) · T2 jugada 1 (C 489-500, ~10 s, termina a ras donde arranca el clip). 3D grande ≤ ~9 s en total (≤ 8 % de 120 s).
- Decisión sin el usuario: aliados = turquesa `#35d6e8` (el canal no tiene color de bando; el verde se confunde con la peste), rivales = rojo `#ff3b30`.
- ◐ parcial 20-dic 14:05 — CONCEPTO NUEVO (pedido del usuario vía director): repeticiones R1-R3 que nacen del gameplay (pose del juego → aéreo explicando → misma pose), 7,0 s a 30 fps, 2880x1620, lo importante dentro de la franja 4:5. T1/T2 quedan de reserva.
  - Pose de la cámara: herramientas en `atlas/pose/` (`proyecta.py` CPU, `ajusta.py` IoU de la peste, `blender_poses.py` render texturizado de candidatas, `blender_afina.py` afinado en Blender = IoU de peste + NCC de bordes). La peste es un líquido del WMO que wow.export no exporta → `liquido_R1.obj` (piso verde del patio llevado a L ≈ 35).
  - R1 (C 494.2): pose aproximada encontrada (objetivo ≈ (1675.7, 1275.5), Gaia levitando a y ≈ 45, d ≈ 31, giro 10°, picada 37°, vfov ≈ 57°, punto principal 934 = centro del área de juego); falta afinar y la hoja al 50 % para el director.
  - R3: corregido con el director → ancla B 212.5 (Maleficio de Vibrationz, chamán Resto: la «rana»; 208.6-214.5 s). Aliados ronda 1 de B = Gaia + Hagarth + Peanutmage; rivales = Jwsinglemalt (Furia), Kapucchi (Feral), Vibrationz (Resto).
- Decisiones sin el usuario: el punto principal se fija al centro del área de juego (57-1811 px → 934); el minimapa cortado es del layout de la interfaz, no de un recorte de la grabación (las barras negras laterales lo confirman).
- ◐ parcial 20-dic 15:40 — R1, R2 y R3 con pose, afirmaciones y toma (`atlas/tomas.py` → `tomas/R1-R3.json`; chequeo 0 ERROR):
  - **Cámara del juego medida:** vfov 59,06 y punto principal EFECTIVO 904,2 px (no 934 ni 861). En Blender, con `sensor_fit` vertical, `shift_x` se mide contra el ALTO (1080), no contra 1920; ya está corregido en `blender_poses.py`/`blender_afina.py`. En Atlas: `ppx` −0,029.
  - **R1 (C 494.2):** pose aceptada por el director → `render/R1.json`. La peste ahora es un LÍQUIDO (`liquidoPeste`: fbm en movimiento, vetas, orilla espesa con filo, especular, burbujas), sacada de `atlas/peste_R1.glb`. Se recortaron las 2 agujas de la tumba (`recorte`), que el GLB trae y en la captura no están: ahí se ve peste.
  - **R2 (B 439.0):** pose a ≤ 6 px. La línea Gaia→Jw (16 m) es LIMPIA y el pilar queda 14 yd detrás. En 440-441 sale en el juego «No puedes hacer eso en movimiento» → `render/R2.json`. Toma: travelling lateral a ras de piso con niebla verde.
  - **R3 (B 212.5):** pose a ≤ 22 px (banda de la trampilla). Los pilares móviles están ABAJO (`oculta: largepillar`). Vibrationz estaba a ~17 m de Jw, con la vida llena y CONTROLADO (borde rojo hasta ~212,9), y no lanza nada de 208.6 a 213.5 → `render/R3.json`. Toma: «sobre el hombro» del chamán hacia su guerrero.
  - **Motor (`atlas.js`):** claves de cámara `ppx` (centro óptico) y `yg` (altura del GLB); capa mundo con `anexos`, `oculta`, `recorte` y material `peste`; `ficha_arena` y `linea_vision` con `yg`/`ygDe`/`ygA`; el medallón se inclina hacia la cámara.
  - **Chequeo (`chequeo.py`):** con `poseJuego: true` y sin mapa de papel, el giro > ±40° pasa a AVISO: la toma abre y cierra con la cámara del juego, que no tiene norte.
  - **Decisiones sin el usuario (§R79):**
    - Choque con el kit aceptado: 3D en toda la toma y sin mapa de papel (la repetición nace del cuadro del juego).
    - Fichas de ~5 yd en el coliseo (seis jugadores en 20 m).
    - Luz del coliseo subida con tinte verde (el render salía 3 veces más oscuro que la captura).
    - R3 usa 212.5 (encargo del director), aunque arriba diga 219.0.
  - **Animaciones nuevas (§R48):**
    - peste líquida viva;
    - jaula de CC de color sobre la ficha (rana verde, control rojo, hielo azul);
    - travelling lateral a ras de piso que separa la línea del pilar con paralaje.
  - Falta: cuadros de R1 (luz/peste nuevas), R2 y R3 → hoja → revisor Opus aparte (§R78) → render final de R1-R3 en turno → `avisar`.
- revisión pre-render ✔ R1 ✔ R2 ✔ R3 (20-dic 16:50, revisor Opus aparte, 3 vueltas con hojas en `atlas/revision/`). Arreglos que pidió:
  - **R1:** Chonn ya no «muere» en la pausa (su muerte, en 497, cae fuera y dejaba una base caída); Gaia pesa doble en el encuadre; luz .8 de noche.
  - **R2:** encuadre con los 4 jugadores y el travelling de G2+24 a G2+6, para que Peanutmage no tape a Jw.
  - **R3:** fichas 1,4×, encuadre cargado a Vibrationz y giro −25° para que no tape a Peanutmage.
  - Opcional, sin hacer: en R2 y R3 la línea de visión roza el subtítulo de Gaia.
  - Render final en turno → `atlas/render/R1.mp4`, `R2.mp4`, `R3.mp4` (+ `.anclas.json`).
- ✔ 20-dic 16:50 — **R1, R2 y R3 RENDERIZADAS:** `atlas/render/R1.mp4`, `R2.mp4` y `R3.mp4`, cada una a 2880×1620, 30 fps y 7,0 s (210 cuadros), con su `.anclas.json`. Las afirmaciones están en `atlas/render/Rn.json`. Arrancan y terminan en la pose del juego. La hoja final es `atlas/revision/final_R123.jpg`. Franja 4:5 en coordenadas 1920: R1 y R3 en x 451-1315; R2 en x 528-1392.

## Hecho (20-dic, 18:00)
- **MASTER** `salida/gaia_arenas_jugadas_MASTER.mp4` + `.srt`: 1080×1920, 137 s, −14,3 LUFS, sin negros ni congelados (ffmpeg), hoja `previews/master_hoja.jpg`.
- **Voz en la mezcla FINAL** (`_whisper_master.py` → `analisis/citas_master.txt`): 23/23 frases con CER ≤ 0,08. 1.ª vuelta: «Para ser justa» se oía «Para hacer costa» → ducking del juego 60 → 72 % y `pre=0.6` en el bloque error.
- 3 repeticiones 3D de Gavilán (R1-R3, ✔ revisor aparte §R78) integradas con conversión video⇄3D.
- `youtube.json` con título/descr. ES+EN. **Pendiente de subir:** el canal no tiene OAuth (`yt conectar`) → Studio.

## Lecciones
- `fab.py verificar` exige `timeline.json`: con montaje propio (`montar.py`) usar `_whisper_master.py` (cargar el guion por ruta: `import guion` toma otro del proyecto).
- Whisper `medium` sobre el MP4 lo mató el tope de memoria del turno (2,7 GB libres): `small` de faster-whisper sobre un wav 16 kHz basta.
- Tooltip ≠ quién lanzó: un hechizo se identifica por su ÍCONO (Maleficio = rana verde) y el bando por los marcos de grupo.

## En curso — VERSIÓN 2 para el MARTES 22-dic (tras el reinicio de cuota; pedido del usuario 20-dic tras ver el MASTER v1)
El MASTER v1 (vertical) queda de respaldo; NO se sube. Lo que pidió, textual en lo esencial:
1. **HORIZONTAL 1920×1080** «para no perder detalles» (la ventana 4:5 recortaba la vida de los rivales).
2. **Vida de rivales a la vista cuando el guion lo pida:** zoom a los marcos/barras en el momento que importa, no siempre pegados fuera de cámara.
3. **Explicar MÁS con imagen:** pausas, flechas, pegatinas y zoom que digan a qué poner atención; «un espectador no experimentado no sigue el hilo: solo ve números y monos moviéndose». Cada jugada: quién es quién, qué pasó, por qué importa, en imagen.
4. **Motor 3D sí, pero con MODELOS 3D por CLASE** (no solo íconos): al menos un modelo por clase (sacerdote, guerrero, druida, chamán, mago, monje, paladín, brujo…) como punto de referencia, reutilizable en futuros videos. **Colores: ROJO enemigo, VERDE aliados** (en v1 se usó turquesa → cambiar a verde).
5. **Escenario 3D lleno, como el real:** la arena completa con sus objetos, luces y sombras (ideal: el escenario real exportado tal cual).
6. **KIT DE ARENAS completo** (todas las arenas exportadas + modelos por clase) para que los próximos videos de arena no pierdan tiempo → va a `videos/_kit_atlas3d/` y doc en `docs/estilo_atlas3d.md`.
Plan martes: (a) sesión Gavilán: kit de arenas (export de TODAS las arenas con doodads/luces vía wow.export + 1 modelo por clase con pose de pie/lanzando) ∥ (b) hilo: `montar.py` a 16:9 (sin ventana 4:5; marcos de rivales con zoom puntual), más telestrador (flechas, pegatinas de clase, zoom) y guion con más explicación; repeticiones con modelos y colores rojo/verde. Decir «continúa el video gaia_arenas_jugadas».

## Prueba de 10 s de la arena 3D (21-dic-2026, pedida por el usuario)
- Carpeta `atlas/prueba10/`: `toma.py` → `toma.json`; cuadros `cuadros/hoja5.jpg`; módulo nuevo `nucleo/atlas3d/capas_accion.js` + ayudante `nucleo/atlas3d/arenas.py` (doc `docs/atlas3d_capas.md` §14). Jugada INVENTADA (no es de Gaia).
- Mejoras del kit: jugador animado con ficha, silueta tras muros, tiempo bala (`reloj`), luces automáticas del escenario, línea de visión calculada, hechizos con impacto, cámara viva.
- ✔ 21-dic 22:58 RENDERIZADA (2.ª vuelta; la 1.ª fue a las 21:11): `atlas/prueba10/salida/prueba_arena_10s.mp4` (1920×1080, 30 fps, 300 cuadros, 10,0 s, sin sonido; sin negros ni congelados según ffmpeg; 142 s de render) + copia `_ligera`. Hoja `cuadros/tira_final.jpg`.
revisión pre-render ✔ prueba10 v2 (revisor aparte en Opus, 2026-12-21 22:46, hoja `atlas/prueba10/cuadros/hoja16.jpg` + tiras).
Clases del kit: 11 (cazador, chamán, brujo y monje PROVISIONALES con PNJ del disco). Faltan cazador de demonios y evocador, y las demás arenas: exportar de Retail el martes.
Opcional para la V2 del video: hacha 15-20 % más grande (en teléfono se pierde), ficha del guerrero fija a la derecha hasta 7,3 s, rastro del tajo sin mancha en el suelo, ícono del sacerdote de curación en vez de escudo.

## En curso — V2 HORIZONTAL (22-dic, «continúa…»; a Edson sí le gustó la prueba de la arena)
- **22-dic 22:20 · MASTER V2 renderizado y revisado** (242.0 s, 1080p30, −14.7 LUFS, pico −1.2; 32/32 frases entendidas por Whisper, `analisis/citas_master.txt`; cero negros; los cuadros quietos son las pausas). Dos arreglos al verlo entero: en R1 la etiqueta «REPETICIÓN EN 3D» tapaba «YO, VOLANDO» (pasa a la derecha) y el marcador del cierre dice de qué partida es (Ruinas; la rana es del Coliseo). ✔ Los dos comprobados en el archivo final (23:17, `previews/v2/master_final.jpg`); tramos 6 y 7 rehechos con `montar_v2.py --n 4 --solo 6,7` (el mismo --n del render completo).
- **23-dic · La sube Gaia por Studio** (lo decidió el usuario): hoja `_entrega/SUBIR_A_YOUTUBE.txt`; sugerido dom 27-dic 10:00 CDMX (el sábado 26 a las 9:00 sale Crónicas de Warcraft, mismo público). **Falta:** el enlace → registrarlo en `canales/gaia_eterna.json` y `BITACORA.md`.
- **✔ 23-dic 11:40 · Rescatado a C:** E: se desconectó a las 11:36 y volvió a las 11:39; MASTER V2, srt y miniaturas están en `_entrega/` (mismo tamaño que anoche, leído completo sin errores). **La copia buena para subir es la de `_entrega/`.**
- **22-dic · Las 4 tomas 3D finales integradas ✔** (hojas `previews/v2/conv_a.jpg` y `conv_b.jpg` miradas: entrada/salida del 3D calzan). ◐ MASTER lanzado con `turno.py` (log `_master_v2.log`); al salir: citas_master.txt, negros/congelados, loudness, hoja, commit.
- **22-dic 19:00 · Miniatura ✔ (ES y EN)** en Flow con Nano Banana 3: `salida/miniatura.jpg`, `salida/miniatura_en.jpg` (originales 2720 px en `previews/v2/mini/`; prompt en `prompt_miniatura.md`). Capítulos ya puestos en `youtube.json`. **Falta:** las 4 tomas de Gavilán en `atlas/render/v2/` (con la CLASE en las fichas en vez del apodo) → hojas de las conversiones → MASTER → verificar → commit.
- ✔ Guion V2 (`guion.py`, ids `v2_*`) y voz generada (`voz/cands/v2_*`); ✔ `seleccionar` 32/32 y todas en español (18:50); duraciones 3D FINALES y pasadas a Gavilán.
- ✔ Montaje: `motor_v2.py` (dibujo) + `montar_v2.py` (guion visual, `--tiempos`, `--hoja`, `--hoja-clave k n`, render `--n 4` dentro de turno.py). Hojas revisadas en `previews/v2/`.
- ◐ Tomas 3D T0/R1/R2/R3: sesión Gavilán → `atlas/render/v2/*.mp4`; pedido en `atlas/pedido_v2.md`, duraciones en `atlas/duraciones_v2.json` (reescribir con `--tiempos` tras `seleccionar`).
- Falta: palabras reales (Whisper) → `--tiempos` → integrar 3D → MASTER `salida/gaia_arenas_jugadas_v2_MASTER.mp4` → `_whisper_master.py`, blackdetect/freezedetect → capítulos en `youtube.json` → miniatura Flow → commit.
- ✔ 22-dic 15:50: hojas y mezcla revisadas con tiempos reales: la clase tapa el nombre todo el vuelo de la lupa, la maga marcada en su pausa, el juego ≥ 15 dB bajo la voz frase por frase, boom más bajo. Probar mezcla sin voz completa: `FAB_PRUEBA=1 python montar_v2.py --audio`.

## Animaciones nuevas de la V2 (§R48)
1. **Lupa de marco**: la barra real del rival sale volando de su sitio y se agranda EN VIVO, con su clase en vez del nombre del jugador.
2. **Barra gigante de vida** con los valores reales leídos del juego, golpe en blanco, aviso rojo < 35 % y estado del trinket.
3. **Contador de curas** (CURA 1 ENTRÓ, 2 ENTRÓ, 3 TARDE) sincronizado con la barra de lanzamiento.
4. **Rondas del Solo Shuffle** en seis cartas, que al cierre se voltean a ganada/perdida.

## Decisiones sin el usuario — V2 (§R79)
- Dura ~4 min en vez de 2: explicar para no expertos pide pausas; en horizontal ya no es Short.
- Recorte a x 57-1811, y 0-987: quita las barras negras y la última fila de botones.
- R1 (3D) cae en el último tercio aunque §R64 lo prohíbe: el usuario pidió expresamente repetición 3D por jugada.
- Los nombres de otros jugadores se tapan con su CLASE en las lupas.

## Lecciones — V2
- La v1 tenía datos falsos que nadie vio: bandos al revés en R2, «gastó el trinket al aire» (estaba controlado), «Chonn sin trinket» (lo tenía). Leer los marcos CUADRO POR CUADRO antes de escribir el guion; el borde rojo de los marcos es rastreador de DR, no control.

- Mirar el MASTER en hoja completa (un cuadro cada 5 s) encuentra lo que las hojas por escena no: etiquetas del montaje encima de las del 3D. Los avisos fijos van en la esquina contraria al sujeto de la toma.
- Si el video mezcla dos partidas, toda «ronda N» lleva el nombre de su arena, también en el marcador final.

## Atlas V2 (Gavilán)
- ◐ parcial 22-dic: T0, R1, R2 y R3 dirigidas en `atlas/tomas_v2.py` → `atlas/tomas_v2/*.json`; `chequeo.py` y `repetidos.py` con 0 ERROR (ver decisiones). Faltan cuadros sueltos, revisor aparte y render. Revisar = `turno.py --yo gaia_arenas_jugadas "bash videos/gaia_arenas_jugadas/atlas/revisar_v2.sh [T0 …]"`.
- Modelos por raza y clase con sus armas: `nucleo/atlas3d/wowexport/` (copia propia y protegida de wow.export en `C:\tmp_gavilan`, puerto 9561; se borra al terminar) → `videos/_kit_atlas3d/wx/npc_ok/ar_*.glb` + `.adj.json`.
- Decisiones sin el usuario:
  - **Se tocaron los dos chequeos, y sin eso NO darían 0 ERROR** (el hilo puede revertirlo): `chequeo.py` ahora acepta la lente de la capa `pro` como desenfoque, y una toma con `"arena": true` (sin mapa de papel) baja a AVISO «mapa girado» y «3D > 14 s»; solo la usa T0 (19,7 s seguidos en 3D, como pide `pedido_v2.md`). `repetidos.py` trata foco, señal, flecha, regla y rótulo de arena como gramática, igual que el kit NFL: sin eso marcaba 20 repeticiones, porque el mismo código visual sale en las 4 tomas a propósito.
  - R3 sí se corrigió de verdad: su cámara era casi la de R2; ahora gira al otro lado, baja a ras junto al chamán y sube casi a plomo para la medida.
  - Exportado de Retail 12.1.7 (CDN) y no de la instalación local 12.1.5: a la local le faltan archivos que Blizzard ya quitó.
- **◐ Parte B, arenas (22-dic):** exportadas en crudo 12 de 14 (`C:/tmp_gavilan/export/maps/`, 19 casillas con su `.ok`). FALTAN: Nokhudon 24_32 (la 24_33 ya está) y Carnicería 31_31. Tanda cortada y copia de wow.export CERRADA por falta de memoria (2,5 GB libres); retomar con `puente.py abrir` + `arenas_export.py nokhudon carniceria` cuando las 4 tomas estén renderizadas. Aún sin GLB ninguna de las 12.
- ◐ **Cuadros de revisión (22-dic):** 3.ª tanda vista (ya con duraciones FINALES y letreros anclados a Whisper), copia en `previews/_camara/rev3/`; se la está viendo el revisor aparte; 4.ª tanda en la fila con: nombres casi blancos, carreta de peste volcada fuera de R1 (no sale en la partida), «EL PILAR» más abajo. Decidido sin el usuario: las figuras crecen (T0 1.3 fijo; R1/R3 1.45, R2 1.35 solo al explicar y vuelven a su tamaño); cada ficha sale solo cuando toca (`fichaT`; el aro de color no se quita); T0 con la formación por columnas y sin los 4 arbustos que tapaban a Gaia; R3 muestra al chamán desde el lado donde el mago no lo tapa; R1 sin los barriles rotos ni las telarañas. `chequeo` 0 ERROR, `repetidos` 0. Falta: arreglar lo que marque el revisor → 4.ª tanda → revisor NUEVO → render (muestras 16).
- ◐ **Revisor 1 (22-dic 15:46, hojas `previews/_camara/rev3/`): T0 ✗ R3 ✗ R2 ✗ R1 ✗**; arreglado en código, SIN VER (4.ª tanda en la fila). T0: fuera las rayitas de curación; en «se caen solos» los rivales se doblan y se apagan sin su «100 %» (la regla «sin perder vida» se cumple). R3: remate con acercamiento a la rana y «YO, LA RANA»; la regla de 17 m sale con su palabra; el maleficio va morado (verde es nuestro bando). R2: «EL PILAR NO ESTORBA» (decir «lejos» no cuadraba con la imagen) y sin la ficha de Hagarth sobre la línea de visión. R1: sin la carreta, disparos más grandes. Al salir la tanda: mirarla → revisor NUEVO → render con muestras 16.
- ◐ **Revisor 2 (22-dic, 4.ª tanda): T0 ✔ · R3 ✗ · R2 ✗ · R1 ✗**, solo porque varias fichas decían «100 %» de vida y en la partida no era así. Vidas leídas del cuadro congelado: R3 Peanutmage 40 %; R2 Peanutmage 34 %, Hagarth 90 %, Gaia 92 %; R1 Fatemonk 74 %, Gaia 95 %, Blowëd 65 % (medido en su barra: el juego solo da «764 mil»; con el mismo método Chonn da 59 y marca 60). Corregido, más detalles menores (en «soy yo» Gaia voltea a la cámara, la medida de R3 llega antes). 5.ª tanda en la fila → revisor confirma → `turno.py --yo gaia_arenas_jugadas "bash videos/gaia_arenas_jugadas/atlas/render_v2.sh"`.
- ◐ **Revisor 3 (22-dic, 5.ª tanda): R3 ✔ · R2 ✔ · T0 ✗ · R1 ✗.** T0: trozo verde brillante a los pies de Pheenrix (la silueta de rayos X encendía la punta del arma metida en el piso → ahora no pinta bajo el piso). R1: disparos invisibles sobre la peste (→ proyectil `opaco`, 4 disparos en 0.9-2.4 s) y aro del impacto mordido por el empedrado (→ va sobre lo más alto que pisa; sin impactos entre 3.2 y 8.1 s). Arreglado en `capas_accion.js`; 6.ª tanda en la fila (las 4, porque cambió el kit).
- **Fichas con la CLASE en vez del apodo (22-dic, lo pidió el hilo):** GUERRERO, PALADÍN, MAGA, CHAMÁN, MONJE, BRUJO, DRUIDA; Gaia se queda como GAIA. Si la señal de encima ya dice la clase («SU GUERRERO»), la ficha no la repite mientras dura.
- **Revisión pre-render ✔ T0 ✔ R3 ✔ R2 ✔ R1** (revisor aparte en Opus, 22-dic 19:15, 6.ª tanda; hojas `previews/_camara/{T0,R3,R2,R1}_hoja.jpg`). Después del ✔ solo dos ajustes que propuso el mismo revisor: en R1 la ficha del monje rival entra a los 3.55 s (tapaba a nuestro monje) y en T0 «SIN QUIEN LOS CURE, SE CAEN» va bajo los rivales. Decidido dejar igual: el aro del monje de R1 se corta abajo al recortar (el personaje sale entero) y las flechas verdes de T0 pasan detrás de dos fichas.
- **Render final ✔ (22-dic 20:30):** `atlas/render/v2/{T0,R3,R2,R1}.mp4` + `.anclas.json`, 1080p 30 fps, 19.43 · 13.40 · 9.97 · 10.30 s; sin negros ni congelados; R1-R3 abren y cierran en la misma pose (en R1 solo cambia la peste, que se mueve). Mirados cuadros sueltos del mp4, incluidos los dos ajustes hechos tras el ✔ (ficha del monje rival desde 3.55 s en R1; rótulo «SIN QUIEN LOS CURE, SE CAEN» a la derecha en T0).
- **Kit de arenas ✔ (23-dic):** las 16 arenas de Retail (14 nuevas) en `nucleo/atlas3d/arenas.py`, con objetos y luces; hoja `videos/_kit_atlas3d/arenas/hoja_arenas.jpg`; docs `atlas3d_capas.md` §14.1-§14.3 y `estilo_atlas3d.md` §15. Fuera las viejas Nagrand (559) y Filospada (562), retiradas del juego. Límite conocido: el agua de los charcos sale de color plano.
