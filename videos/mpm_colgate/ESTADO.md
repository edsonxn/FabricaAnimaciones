# mpm_colgate — «Así se FABRICA la pasta Colgate…» (Mil por Minuto, 6.º video del canal) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: mil_por_minuto · ATRASADO (tocaba el 15-dic; ciclo 4 d tras Ferrero 11-dic) → meta: el primer 15:00 CDMX tras el MASTER
- estilo: SECUENCIA YT + `nucleo/mg_planta.py` (plano + contador) + `nucleo/mg_docu.py` + 3D arcilla NUEVO `nucleo/pasta3d.py` → `canales/formula/mil_por_minuto.md` § FÓRMULA VIGENTE 18-dic · modelo `videos/mpm_ferrero/`
- etapa: ✔ investigación · ✔ guion (93 frases) · ✔ voz Brian C (~780 s) · ✔ pegatinas (32) · ✔ miniaturas ES/EN · ◐ seleccionar+tiempo en la fila
- siguiente: beats → busquedas.json (investigacion.md §8) → bajar/medios ∥ 3D finales ∥ efectos → fx → mezcla → chequeo → video → final → verificar → subir

## Sesiones
- alias: «el de Colgate», «el de la pasta de dientes», «el siguiente de Mil por Minuto», «mpm_colgate»
- vista previa: ninguna (regla 5-nov: una sesión, directo al MASTER)
- leer al empezar: este ESTADO, `investigacion.md`, `canales/formula/mil_por_minuto.md` § FÓRMULA VIGENTE (18-dic), `videos/mpm_ferrero/ESTADO.md`
- 18-dic (1): sesión lanzada por el hilo director. §R45: `yt metricas` 90 d + `ideas --actualizar` + `yt comentarios` → fórmula 18-dic → Colgate · `fab.py nuevo mpm_colgate --yt` · investigación (subagente Opus) · `nucleo/pasta3d.py` (5 tomas) en prueba.

## Decisiones sin el usuario (§R79)
- Tema: **Colgate (pasta dental)**, no Nivea ni Vicks: misma categoría «cuidado personal NO comestible» (la variable de la fórmula, aún sin probar), pero con metraje REAL de planta (TNECD Morristown, canal oficial de Colgate-Palmolive, CNN), ángulo mexicano («pásame el Colgate») y una curiosidad visual para el gancho (¿cómo le meten las RAYAS?). Vicks: metraje casi todo IA y mitos médicos; Nivea: poco metraje oficial.
- Por qué volver a la base: Ferrero (temporada + Atlas diorama en el gancho) = 13 vistas en 7 días, 23,5 % visto; Nescafé (noticia) ×0,49. Se prueba UNA variable: categoría no comestible. Lo demás = Takis/Coca-Cola: «Así se FABRICA…» + dato, 14-16 min, 15:00 CDMX, SIN Atlas.
- Comentarios: 0 nuevos en 21 días (el único ya se usó en Ferrero) → sin agradecimientos ni críticas (§R18: nunca inventar); el cierre pide comentarios con una pregunta.
- En `publicados`: `prueba: "categoría no comestible"`.
- Voz: 5 frases (origen_1, trivia_0, rayas_8, mitos_4, negocio_6) las marcó `seleccionar` por pausa `[short pause]` ~1 s, cola (terminan hablando, speech_dur ≈ dur) y «&» por «and»: Whisper las transcribe EXACTAS → umbrales por frase en guion.py, sin regenerar. escala_2 decía «Y este canal…» (el [amused] se comía la «S» en 2 semillas) → reescrita «Con ese ritmo, este canal tendría que cambiarse el nombre…» (49 créditos en total).
- Pegatinas `colgate_frasco` y `sacarina` (sin foto real comprobable) → Flow Nano Banana 3 como captura real (pedido del hilo director, §R34/§R36); el frasco sale con placa RECREACIÓN.
- Miniatura: «¿Y LAS RAYAS?» (pregunta del gancho; el título ya dice FABRICA), tubo abierto con un solo hueco; EN «THE STRIPE TRICK?». `prompt_miniatura.md`.

- 18-dic 15:00 · **Metraje (§R71):** 111 beats fijados a mano a tramos revisados; 21 clips cambiados tras mirar las hojas `medios_01-06` (rótulos de infografía de dvY, cajas de texto de Kalix, entrevistas con nombre de CNN/Greenwood/Colgate, anuncio XTAR, tubo de Crest en el 003). Recortados con `_recortes.py`: rótulos quemados de TNECD (se queda la mitad de arriba), logo CNN, marca de agua How It's Made, logo «The Smoking Hat», sello redondo de los comerciales de 1953, «NORDEN», barra de noticiero. Cada clip que no es de una planta de Colgate lleva placa («ASÍ FUNCIONA LA MÁQUINA · no es Colgate», «PLANTA DE OTRA MARCA · Aquafresh»).
- **Hugo Sánchez (088):** el único video del comercial de 1988 trae la marca de agua «EL GABO ENMASCARADO» cruzando el centro y logos en las esquinas → no se usa el clip; la imagen de Hugo va GRANDE al centro 6 s sobre metraje de planta.
- **`bajar` falló al azar** (ffmpeg de yt-dlp, código 3436169992) → `_bajar_completo.py`: baja la fuente completa a `medios/_src/` y corta en local.
- **Receta en el vaso:** agua «~30 %» y carbonato «20-50 %» son rangos de la fuente (Silverson/Colgate, pasta blanca típica), no la fórmula exacta de Colgate MX (NC); se rotula «pasta blanca típica».
- 18-dic 14:40 · **Revisión `fx hoja` (subagente Opus, 12 hojas):** marcas ajenas detrás de frases sobre Colgate → 017 (Bepanthen) a Norden KX5r@100, 086 a tubos Colgate de Morristown (YEM@48.5; se repite el tramo del beat 005, 10 min antes: aceptado), 091 (anaquel Tom's of Maine) al anaquel Colgate del noticiero WJTV, 092 a Norden KX5r@134, 095 (Vaseline) y 096 (Aquafresh) a How It's Made 6FXS (360p, borroso pero sin marcas). Arreglos de texto: «→» sin glifo → «PARA», «~30 %» se leía «-30 %» → «unos 30 %», `pasos` sube a y=.80, encimados movidos (frasco/contador, NYSE, mapa Inglaterra, Tennessee, 17 MIL, Hill's, CASI 30 %), pegatinas anchas (Triple Acción, Crest, Clean Mint) con marco «aura» para que no se corte el logo.
- **Música:** 9 tramos de la biblioteca; t6 era la misma pieza que t3 (robotaller = lol_worlds, mismo archivo) → voynich_2.

## Animaciones nuevas (R48) — plan
- 3D nuevo `nucleo/pasta3d.py`: `rayas` (GANCHO = la mejor animación), `llenado` (por atrás + sellado), `ojo` (el cuadrito y el sensor), `mezcla` (vacío), `tubo` (lámina → tubo)
- 2D en `mg_planta` (a programar con los datos de investigacion.md): 42 `receta_vaso` (vaso que se llena por capas con la receta), 43 `ojo_mito` (colores del cuadrito con «FALSO» + sensor que barre), 44 `hogares` (casas que se encienden: penetración de la marca)

## En curso
- ✔ 18-dic ~16:00 · **SUBIDO**: https://youtu.be/TRhfTj7eWR4 · privado, se publica **sáb 19-dic 15:00 CDMX (2026-12-19T21:00Z)** · MASTER `salida/mpm_colgate_MASTER.mp4` (13:56, −14,1 LUFS, verificar 0 ERROR, Whisper CER 0,06 %, sin negros/congelados) · miniatura ES por API, EN en Studio (`yt miniatura_idioma` hecho) · .srt cargado · registrado en `canales/mil_por_minuto.json` y BITACORA.
- Nada pendiente. Canal no monetizado (sin paso de anuncios).

## Lecciones
