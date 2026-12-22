# 15 REGLAS para SOBREVIVIR al Hardcore de WoW Forever — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_warcraft · estreno lun 21-dic-2026 09:00 CDMX (lo eligió el usuario; el sábado rinde −33 %)
- estilo: secuencia_yt + Kit Atlas 3D 20-30 % al inicio (sesión vinculada atlas-wow-21dic) → docs/estilo_secuencia_yt.md · estilo_atlas3d.md
- etapa: tiempo ✔ (19:57; voz 127/127 cuenta 1, ~1 750 créditos con arreglos; idioma OK) → medios + efectos
- siguiente: _clips_por_escena.json (subagente) → busquedas.json → bajar (turno) → medios + hojas §R71 → promesas.md → chequeo → fx hoja → Atlas (sesión) → fx --sin-montaje → mezcla → video → final → verificar

## Sesiones
- alias: «el de Hardcore», «wow_hardcore_reglas», «el video de Warcraft del lunes»
- Atlas: [Atlas 3D: video de Warcraft del lun 21-dic](#local_aae6343e-4d8c-4913-92a8-2f44650c80f1) — espera alias + zonas
- leer al empezar: canales/formula/cronicas_warcraft.md § FÓRMULA VIGENTE (16-dic) y § LECCIONES DE RETENCIÓN (16-dic)

## Decisiones del episodio
- tema A de la investigación del 16-dic: GUÍA de supervivencia (no noticia; ni «edad 0» ni la fecha en el título o el gancho)
- 15 reglas en cuenta regresiva, 21-25 min, SIN Overgear (campaña 3 cerrada), PAUSA DE ORO (nada de oro/farmeo en el título)
- datos: SOLO la página oficial news/24319210 (16-dic) + fuentes con enlace; sin confirmar: lista de resurrecciones, BG, reinos
- 3 cambios del análisis semanal (canales/analisis/cronicas_warcraft/2026-12-16.md):
  1. gameplay + la promesa con su número en los primeros 20 s; la toma Atlas entra a los 20-30 s
  2. sin bloque de «reglas» antes del n.º 15 (≤ 10 s, dentro del n.º 15)
  3. comentarios solo dentro de su ítem; sin «esa es la lista»; pantalla final ≤ 15 s
- comentarios ≤ 10 días = del 11-dic en adelante (texto real en canales/comentarios/cronicas_warcraft.json)

## Animaciones nuevas (§R48)
- `nucleo/mg_hardcore.py`: cementerio (lápidas + contador 0 → 2,9 M, gancho) · correa (huir al borde de su zona, p10) · respiracion (respiración + fatiga, p4) · altura (la caída, 74 273, p1) · bloqueo (reloj de 24 h con candado, p11) · `esc()` en efectos.py = barra de botones de escape (p7). Hoja: scratchpad hoja_mg_hardcore2.jpg.
- ◐ 16-dic 17:50: ✅ música OST · ✅ beats (140) · ✅ 7 tarjetas de comentario · ✅ 30 pegatinas de íconos (ESRGAN) · ✅ efectos.py (175 FX, fx --seco OK) · ✅ promesas.md (47/47) · ✅ youtube.json (ES + en-US/pt-BR/ar, capítulos) · ✅ G0/G1 del Atlas en efectos con capa 2D anclada (cifras por zona, ≈ 3 M, 15 REGLAS; hoja revisada) · ✅ clips por escena (subagente: 71 fijos revisados en 6 cuadros; 45 canales vetados añadidos a `evitar_canales`) · ✅ `_busquedas.py` sin búsquedas libres y con ÍTEM por frase (§R69: Hogger cuando dice Hogger…) · ◐ bajar (fila; 23 fallos pasajeros de ffmpeg reintentados; 31 beats re-asignados por ítem tras el 1.er pase → rehacer) · ✅ miniaturas Flow (Nano Banana 3, proyecto aef6ab4e «dic 16 - 17:51»): A «1 VIDA / y el suelo te mata» → `salida/miniatura.jpg`, B «2,9 MILLONES / murieron para siempre» → `miniatura_b.jpg` (A/B al publicar), EN/PT/AR de A → `miniatura_en/pt/ar.jpg` (árabe bien ligado; 2K en `salida/_mini_*_2k.jpg`) · ⏳ Atlas p15→p10 (sesión).

- ◐ 16-dic 20:40: ✅ 139/139 clips (revisión subagente: 119 OK + 20 cambiados; 084 y 122 cortados a mano porque yt-dlp falla con ffmpeg en ese video) · ✅ recorte_por en 7 clips con franjas · ✅ chequeo (avisos: franjas → recorte; 013/021 congelados → cambiados) · ✅ promesas_01-11.jpg + fx_01-08.jpg (revisión por subagente en `_revision_hojas.md`) · ✅ Atlas bloque 1 = 240 s (9 tomas) + P6 en render para margen · ✅ cifra «≈ 45 000» anclada en P9.

- ◐ 17-dic: ⚠ la «música OST» del 16-dic era LYRIA (`fab.py musica` corrió sin `musica_wow.py`; viola §R19) → apartada en `audio/_lyria_descartada/`; OST real con `musica_wow.py` (15 temas en `audio/wow/`, 3 bajados hoy: Orgrimmar, Estepas, Elwynn) → `audio/musica.wav` 1196,9 s ✔ · ✅ fx --sin-montaje (fx.wav 35 sonidos) · ✅ mezcla 07:23 (−14,15 LUFS, −1,05 dBTP, voz/fondo 14,4 dB) · ✅ chequeo (cuota Atlas 23 %, comentarios y candados OK) · `video` falló por scene-018/097 sin bajar → 018 re-bajado; 097 a mano (yt-dlp/ffmpeg falla; fuente de 132 s, «desde 130» imposible → @118, el que aprobó la revisión) · 018 volvió a fallar (bajar dice «ok» pero deja 261 bytes: WN_a70ptrRg dura 55 s y pedía «desde 60») → a mano @34,5 (subasta de bolsas = lo que pierde el autosuficiente) · ✅ MASTER 08:51 (1 067,6 MB, 20:10 con pantalla final) · ✅ verificar (CER 0,33 %, idiomas, promesas y citas, cuota Atlas OK; congelados 967 s = pantalla de carga aceptada y 1204 s = pantalla final) · ✅ SUBIDO 84cjibR6U-w privado → lun 21-dic 09:00 CDMX (idiomas título/desc, srt, miniatura A; publicados + BITACORA) · ✅ anuncios ACTIVADOS + cuestionario «Nada de lo anterior» guardado · ✅ MID-ROLL marcado (Studio «Comprobando») + `yt monetizado` hecho · ✅ miniaturas en-US/pt-BR/ar subidas en Studio y `yt miniatura_idioma` = 0 pendientes (17-dic).
- nota: N.º 5 (869 s) y N.º 3 (978 s) usan el mismo video de origen (Isha Awak); no bloquea.

## Decisiones sin el usuario
- 17-dic: «EFECTO LARGO» de 102 s (645-747,5) y 95 s (1000-1095) = barra de la lista N.º 7 y N.º 2, dura todo el ítem a propósito → falsa alarma.
- 17-dic: CONGELADOS aceptados (cuadros mirados): scene-113 = pantalla de carga trabada con «el ataque a los servidores tumbó a muchos» (plano quieto a propósito); scene-027 = 2,7 s quietos de gameplay con el tooltip del sacerdote no-muerto JcJ, que va con la frase.
- 17-dic: créditos de la OST no van a la descripción (los 3 últimos videos de Warcraft tampoco los llevan); quedan en `audio/creditos_musica.txt`.
- 16-dic: SONIDO NOMBRADO en p7_3 (scene-077) = falsa alarma: la frase enumera habilidades (Fingir muerte, Esfumar, Nova de escarcha, Grito intimidador); no manda escuchar nada.
- 16-dic: abisario de p9 sin clip (ninguno de los dos videos de la cueva lo enseña); lo cubre el recorte real dentro de la toma Atlas P9 (478-511 s).
- 16-dic: 16 frases aceptadas con CER_MAX_POR_FRASE 0.06 (Whisper escribe cifras/nombres/nicks distinto; transcripción revisada una por una); p7_1 TAIL 1.2; p7_6 regenerada («paradín»); 5 frases reescritas por sonar a inglés. (§R79)
- Cifras de muertes = Hardcore de 2023 dicho como «aquel primer Hardcore» (Forever aún no tiene datos); nombres de Wowhead Classic ES (Esbirro abisario, Tiritas, Esfumar, Muñeco-diana). «Lord Melenis/Melenas» fuera del guion (difiere entre versiones). Self-Found = «autosuficiente» y la caída lenta del cielonato sin nombre propio (sin nombre ES oficial comprobado).
- ~20 min en vez de 21-25: alargar con relleno bajaría la retención; mejor 15 reglas densas.

## En curso
- 16-dic ~16:40: guion v1 listo (17 escenas, 2 801 palabras ≈ 20 min, repetidos OK); `fab.py voz` FALLÓ: ElevenLabs sin créditos (cuentas 2-3 en 0 hasta 20/21-dic; cuenta 4 Creator «past_due», factura fallida). El usuario eligió pagar la factura de la cuenta 4 → al confirmarlo: `python fab.py wow_hardcore_reglas voz`. Zonas y candidatas ya enviadas a la sesión Atlas.

## Hecho
- 16-dic: análisis semanal §R77, investigar-video (fórmula vigente reescrita), tema A elegido por el usuario, `fab.py nuevo`

## Falta
- [ ] guion → repetidos → voz → seleccionar → idioma_voz → tiempo → zonas a la sesión Atlas
- [ ] clips, efectos (≥ 3 animaciones nuevas), promesas, chequeo, MASTER, verificar (citas Whisper)
- [ ] miniatura Flow Nano Banana 3 (+ en-US, pt-BR, ar), youtube.json con idiomas, subir programado 21-dic 09:00, monetización

## Lecciones de este video (solo lo no obvio)
- ...

## Mejoras visuales del Kit Atlas 3D — Ronda 1 × 5 mejoras `[Neon 21-dic-2026]`
- **Banco de pruebas 12 s (`26.4–38.4s`, tomas `G0 + G1`) + agente crítico (`atlas-visual-critic`):** `videos/wow_hardcore_reglas/prueba_atlas.py` (`base`, `ronda_1`, `comparar`) con salidas en `previews/mejora_kit/` y envío por Rayo (`wow_atlas_ronda1_neon.mp4`, `wow_atlas_antes_vs_despues_neon.mp4`, `wow_atlas_antes_vs_despues_hoja.jpg`).
- **Calificación del agente crítico:** `Ronda 0 Base (4.5/10) → Ronda 1 (7.2/10 · +2.7 pts)`.
- **5 mejoras aplicadas a nivel de kit compartido (`nucleo/atlas3d/atlas.js` y `nucleo/mg_atlas.py`, 100 % retrocompatibles y firmadas `[Neon 21-dic-2026]` para escalar luego a Elden Ring, Tamriel y Radio Yermo):**
  1. **Cielo atmosférico 3D + continuidad de mesa + Bloom/ACES Filmic (`atlas.js`):** cúpula 3 bandas con nubes fBm animadas y astro/luna (`capaAmbiente`, `depthTest: true`), bruma de `renderDOF` aislada del cielo infinito, bloom óptico con `bloomUmbral` + protección NaN, ACES Filmic opt-in (`tonemap: true`), máscara radial en `texturaNube` (sin bordes cuadrados) y `sombraDinamica: true` en `capaEscritorio` para mantener la mesa en `G1`.
  2. **Materialidad PBR de cartógrafo (`atlas.js`):** micro-relieve procedural de pergamino (`texturaNormalPergamino()`, opt-in con `calidad: "aaa"`), canto de losa esculpido en piedra estratificada + sombra de levitación (`capaLosa` `cantoPbr`, `auraLosa` refinada) y velas con llama orgánica + halo exponencial (`texturaLlamaVelaAAA`, `texturaHaloSuave`).
  3. **Shader cartográfico de tinta/brasa (`capaRegion`) + ondas orgánicas (`capaNova`):** regiones en tinta absorbida con centro limpio y borde luminoso suave (`estilo: "tinta"`), `capaNova` de doble anillo sin dientes de engranaje, y brasas finas lejos de la lente.
  4. **HUD 2D AAA + anti-colisión (`mg_atlas.py`, `efectos.py`):** `placa()` forjada con degradado/bisel/remaches, `placa_dato()` con línea guía en dos pasadas (`solo="linea"/"placa"`), barra de proporción y destacado `#1`, `resolver_colisiones()`, y `sello()` heráldico carmesí/oro sin blanqueado a rosa pastel.
  5. **Contraluz (*Rim Light*) y sombras de contacto automáticas (`atlas.js`):** `ambientacion.rim` opt-in en `luces()` y `mancha="auto"` ajustada al `Box3` real del modelo en `capaModelo`.
- **Pendientes detectados por el crítico para Ronda 2 (si el usuario pide otra vuelta):** desvanecimiento/niebla del plano de fondo en `h4` (`t=32.9s`, costura rectangular detrás del diorama), roce transitorio del banner `≈ 3 000 000 MUERTOS` con `32 947` en `t=34.9s`, *rim light* más marcado sobre tumbas/lápidas oscuras y horizonte suavizado en `h5`, y parametrización de temas por canal (Elden Ring, Tamriel, Radio Yermo).

### [Neon 21-dic-2026] Mejora del Kit Atlas 3D — Ronda 2 + Ronda 3 y escena original de 15 s («El Asedio de Crestagrana»)
- **Ronda 2 (sobre `atlas.js`, `mg_atlas.py`, `tomas.py`, `efectos.py`):** luces prácticas en modelos (`c.luz`), modo espectral Fresnel (`c.espectral`), horizonte 360° multicapa + luna con mares (`horizonteSilueta`), niebla baja rodante FBM (`nieblaBaja`), escritorio de cartógrafo en 4 bordes (`propBrujula`, `propPergaminos`, `propMonedas`, `propTachuela`, `botella` de vidrio verde), nueva `capaAlmas` + `capaNova` rúnica, losa con filete de bronce envejecido y sombra de levitación 3 capas, diorama gótico denso de Elwynn (~34 modelos WoW reales) y eliminación del roce a `34.9s` (**7.6 / 10** en `G0+G1`).
- **Ronda 3 (5 capas nuevas reutilizables para Warcraft, Elden Ring, Tamriel y Radio Yermo en `atlas.js` + `mg_atlas.py`):**
  1. `capaAgua`: agua cartográfica animada con distancia exacta a orilla (ondas fBm, cáusticas, reflejo especular solar y espuma orgánica respetando las letras del mapa).
  2. `capaAves`: bandadas de aves/cuervos 3D con alas articuladas, aleteo/planeo determinista e inclinación en curva.
  3. `capaRayos`: proyectiles parabólicos incendiarios (balistas/artillería con estela continua, chispas y explosión) + tormenta arcana (rayos quebrados + círculo rúnico giratorio + luz).
  4. `capaHumoColumna`: columnas volumétricas de humo con viento, brasas y brillo en base (cero bordes cuadrados).
  5. `capaNubesMapa` + HUD heráldico forjado en `mg_atlas.py` (`titulo_epico` con barrido metálico + `marcador_tactico` por facción con 2 pasadas y anticolisión).
- **Escena nueva de 15 s (`atlas/asedio_crestagrana/`, en git; los renders siguen en `previews/mejora_kit/`):** «El Asedio de Crestagrana» sobre mapa 4K real con relieve geográfico esculpido (`crestagrana_relieve_pro.png`), 75 capas, edificios WoW 100 % texturizados, 4 héroes animados (Bolvar, Gath'Ilzogg, Morganth, Grunt) y OST oficial *Legends of Azeroth*. Auditada por `atlas-visual-critic` en **8.4 / 10** (curva: `Base 4.5 → R1 6.6 → R2 7.6 → R3 Asedio 8.4`, y posteriormente pulida en colocación de HUD + estela continua en `atlas.js`). Entregada por Rayo al POCO X7 Pro (`wow_atlas_asedio_crestagrana_15s_neon.mp4` + `wow_atlas_asedio_crestagrana_hoja.jpg`).
