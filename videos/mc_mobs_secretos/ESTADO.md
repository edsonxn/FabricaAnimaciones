# 13 Minecraft Mobs Hiding DISTURBING Secrets — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: mapped_in_blocks · hueco de 8:00 CDMX: mar 29 o mié 30-dic-2026 (el que alcance sin bajar calidad)
- estilo: secuencia_yt + Kit Atlas VOXEL ≥ 50 % (§C22) → docs/estilo_atlas3d.md §11 (§11.5-§11.6)
- etapa: voz en selección (27-dic 10:20)
- siguiente: `tiempo` → ventanas en `atlas_plan.md` → tomas Atlas (Gavilán) ∥ clips ∥ efectos

## Decisiones sin el usuario (§R79)
- 27-dic · FORMATO: LISTA/top, pedido de Edson («hay que calarle con una lista»).
- 27-dic · TEMA A «13 mobs con secretos perturbadores» sobre B «cosas que NUNCA debes hacer» (consejos que ya sabe cualquiera, choca con §R46) y C «lo que Mojang quitó» (saturado: Block Facts 17-18 M). Datos y referencias en `investigacion.md`.
- 27-dic · 13 puestos, 11-12 min, entrada directa al puesto 13: Herobrine y Far Lands perdieron ~45 % del público antes del 10 %.
- 27-dic · Título EN «13 Minecraft Mobs Hiding DISTURBING Secrets» · ES «13 MOBS de Minecraft con secretos PERTURBADORES».
- 27-dic · SIN tarjetas de comentario: 0 nuevos y los que servían ya se usaron (§R46: ninguno dos veces, nunca inventar).
- 27-dic · Axolotl: la voz dice «their last home is the canals of Xochimilco», no «su único origen» (históricamente también Chalco; hay refugio en Chapultepec).
- 27-dic · Promo final: Herobrine (`1QC6hfh2y0s`), el video con más demanda del canal.
- 27-dic · Duración real 10:40 (planeado 11-12): no se rellena, la lista entra directa y sin paja.
- 27-dic · Tomas 3D dirigidas por UN subagente (la app negó abrir sesión nueva); revisor aparte distinto en cada tanda.
- 27-dic · 33 clips escogidos a mano: la selección automática ponía gameplay sin el mob nombrado (§R69).
- 27-dic · Tarjetas de receta, libro y foro movidas para no tapar el 3D (lo pidió el revisor).
- 27-dic · Quitado el rótulo «ENDER DRAGON: 200 HEALTH» (tapaba el 3D) y corte directo entre T13 y T14 (se asomaba un clip con infografía ajena).

## Sesiones
- la pidió la sesión de Full Loot Stories (`local_182a1207…`, solo coordina). Retomar: «continúa el video mc_mobs_secretos».

## Terminado (28-dic 10:30)
- ✔ voz EN: 95/95 (idioma comprobado), `timeline.json` 640.6 s, `beats` 74 escenas, ventanas Atlas = 402 s (62,8 %).
- ✔ voz ES: 95 frases caben (`doblaje_es/ajuste.txt`; tras una frase con pausa el doblaje no pisa el sonido original). Mezclado el 28-dic con los sonidos «demo».
- ✔ música: 7 piezas propias de la biblioteca → `audio/musica.wav`.
- ✔ `efectos.py`: 64 efectos, 61 sonidos, hoja en cuadro final revisada; números con filo claro+negro; letrero de Samuel arriba (abajo tapaba al bebé de T1).
- ✔ clips: la búsqueda automática traía paisajes sin el mob → 33 tramos escogidos a mano (`fijar.py`) + `montaje5.py` (probadita de los 13); revisados en 5 cuadros (`previews/clipsv_1.jpg`). `bajar` va fuera de turno: es red y CPU.
- ✔ Atlas (subagente Gavilán): 14 de 14 tomas revisadas por un revisor aparte y renderizadas (410 s = 64 % del video). T3 (strider fantasma) y T7 (lágrimas y micrófono sueltos) se corrigieron antes de renderizar.
- ✔ miniaturas EN/ES + 2 con el Atlas a la vista para la prueba A/B (`prompt_miniatura.md`).
- ✔ `promesas.md` + `previews/promesas_01-08.jpg` mirados (lo que falta ahí lo tapan las tomas Atlas). ✔ `efectos.py` ya mezcla los `T*_sfx.json` y calla lo que caiga sobre un sonido «demo_»; los demo van a nivel de voz.
- ✔ MASTER 18:12 (640.6 s, −14,5 LUFS); mirado entero; 6 tramos rehechos (franjas negras de clips y el empalme T13/T14) y mirados.
- ✔ 28-dic 10:20 · SUBIDO y PROGRAMADO mar 29-dic 08:00 CDMX: https://youtu.be/WQ96I1L6Hck (`WQ96I1L6Hck`). `verificar` completo OK (CER 0,4 %, sin negros ni congelados, candados OK).
- ✔ Studio, comprobado al recargar: miniatura y pista de audio ES, pantalla final (Herobrine + suscribirse, 10:20-10:40), tarjeta a Herobrine en 10:08, A/B de 3 miniaturas («No cumple los requisitos» solo porque aún no es público).
- ☐ El 29-dic, ya público: que la A/B diga «En curso…»; que la pista ES pasó de «Procesando…» a publicada; si YouTube generó su doblaje automático `es-US`, dejarlo en borrador como en mc_pack_seed.

## Lecciones (28-dic)
- Doblaje: si el video usa sonidos «demo» (`voz=True`), `doblaje_es/mezclar.py` debe copiar también `fx_voz.wav`: sin él la voz dice «escucha esto» y no suena nada. Comprobar con `_citas.py es`.
- Los siseos (mecha) tienen un pico al inicio y quedan enterrados bajo la voz: comprimir el archivo antes (`alimiter`), no solo subir el volumen.
- Un «completado» en segundo plano no es prueba: conservar el código de salida (`set -o pipefail`, `exit $r`) y leer el log.
- `FAB_WHISPER_INT8=1` baja la memoria de `verificar` e `idioma_voz` (con 10 GB libres el guardián mataba la versión normal).

## Animaciones nuevas (§R48; `nucleo/mg_mc_mobs.py`, hoja `previews/mg_mobs_prueba.jpg`)
`puesto` (13 casillas con huevos) · `onda` (el archivo real del juego como onda de bloques, a escala de su velocidad) · `receta` (mesa de crafteo de un sonido) · `traduce` (alfabeto de encantamientos letra por letra).

## Archivos clave
- `guion.py` · `investigacion.md` (fuentes) · `prueba_pitch.py` (comprueba que el ravager = pillager/evoker/villager lentos) · `atlas/geo_bedrock/` (modelos oficiales) · `atlas_plan.md`
- ✔ 1-ene 09:33 · Studio > Idiomas: «Español» = nuestra voz, «Publicada»; el doblaje automático «Español (Estados Unidos)» retirado (queda en «Borrador»), comprobado al recargar. Regla: RGC §R90 (1-ene).
