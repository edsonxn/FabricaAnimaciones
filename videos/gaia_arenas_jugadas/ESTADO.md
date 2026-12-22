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
