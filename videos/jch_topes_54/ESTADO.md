# Los topes de la carretera 54 (reel vertical) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: ninguno · perfil PERSONAL de Facebook de Edson · PUBLICADO 3-dic: https://www.facebook.com/reel/1435995998519534/ · 104 s vertical · no va a YouTube · misma fórmula que `jch_poda_arboles`
- estilo: 3D por código (three.js) = valle REAL en arcilla al óleo suave (acabado prueba 1 de jch_poda_arboles) + carretera con topes
- etapa: ✔ investigación · ✔ guion v2 (petición con firmas) · ✔ voz v2 · ✔ escenas 3D v2 · ✔ música · ✔ SFX · ✔ mezcla · ✔ render · ✔ MASTER · ✔ Whisper · ✔ publicado
- siguiente: ◐ formulario de firmas en Google Forms (Edson dijo SÍ, 3-dic; textos en `salida/formulario_firmas.md`; falta crearlo) → enlace al reel solo con su OK · 4-dic: respondida la crítica de los topes del Remolino (datos IMT en `investigacion/topes_remolino_2024.md`)

## Decisiones (Edson, 3-dic-2026)
- Tema: el exceso de topes en la 54 de El Remolino a El Tule («ya allá por el Tule»): desgaste, gasolina, tiempo,
  ambulancias, la norma, una solución real y (a media producción) una petición respetuosa con firmas.
- Número: «MÁS DE 50» — «yo una vez los conté» (dicho suyo, 1.ª persona). Sin censo (OSM 0 topes; el satélite no los
  distingue) → ubicaciones en el mapa ILUSTRATIVAS (más en Apozol), dicho en pantalla.
- Voz: cuentas 2 y 3 sin saldo → «sí, clónala»: clon en la cuenta 4 `3QkWPKtPhtG7qje5lcqN` (mismas 2 notas).

## En curso
- ✔ `prep_ruta.py` → `fuente/ruta54.json` (MEX 54 de OSM; El Remolino km 1.72 → El Tule 20.05 ≈ 18.3 km) ·
  `codigo/datos_valle.py` → `codigo/valle.json` (Copernicus + OSM, 11 585 casas, 56 topes ilustrativos).
- ✔ investigación en `investigacion/` (leyes, tráfico, costos, emergencias) + resumen `investigacion.md`.
- ✔ `guion.py` (218 palabras, 13 frases) → voz (273 créditos, cuenta 4) → `seleccionar` 13/13 → idioma OK → `codigo/tiempos.py`
  → `codigo/tiempos.json` + `audio/voz_reel.wav` (88.4 s).
- ✔ `codigo/mundo.js` (valle, carretera, carro con suspensión y rayos X, ambulancia; cerros lejos y bajos, sol alto).
- ✔ `codigo/reel.js` (10 escenas, física de suspensión, cámara lenta en el golpe); cuadros revisados 3-dic.
- ✘ 1.er render se cayó en el cuadro 660 (otra sesión): `render.py` reabre el navegador; render SIEMPRE con turno (abajo).
- ✔ música = biblioteca `doce_animales__lyria_tramo3` → `audio/musica.wav`, extendida a 106.8 s (11 compases repetidos, `audio/musica_extendida.txt`).
- ✔ SFX en `sfx/` (biblioteca 5 + ElevenLabs 9 = 162 créditos + pop/monedas/tictac/atardecer de jch_poda_arboles).
- ✔ Edson (3-dic, a media producción): topes ni pintados y cada uno a su modo + invitación respetuosa a una petición con
  firmas → `investigacion/peticion_firmas.md` (Centro SICT Zacatecas, art. 8: sin mínimo de firmas, obligados a CONTESTAR,
  no a conceder; Change.org solo respaldo) → guion v2 (ley_1, escena «peticion» tras «solucion», cierre «comenta yo firmo»;
  se quitó «pedir»/transparencia) → voz v2 (4 frases nuevas, cuenta 4) → tiempos 104.27 s.
- ✔ reel.js v2: toma ley_1 (del tope pintado de -175 al gris de -220 + «SIN PINTAR» + perfiles), escena 9 petición
  (hoja que se escribe, 12 firmas, báscula, sello «TIENEN QUE CONTESTAR»), cierre nuevo; topes grises más claros
  (0xa59e92) para que se distingan; cuadros revisados 3-dic (`previews/_revision_v2*.jpg`).
- ✔ `codigo/mezcla.py` (de jch_poda_arboles; SFX amarrados a palabras; + `sfx/escribir` y `sfx/firma` de la biblioteca).
- ✔ `salida/post_facebook.md` (texto + fuentes) y `salida/peticion_borrador.md` (escrito, firmas, privacidad, pasos).
- ✔ render 3128 cuadros → MASTER + `salida/jch_topes_54_facebook.mp4` (crf 26) → Whisper de corrido (`codigo/verificar_master.py`):
  264 palabras, solo 3 diferencias de ortografía (Aposol, no más, «o a»). Corregido: contador de vehículos se congelaba en
  4,246 (clave `nV/7`) → clave exacta, re-render. Publicado 3-dic con el texto y las fuentes en la descripción (Público, sin etiqueta IA).

## Animaciones nuevas (R48)
1. Conteo a palitos que se llena mientras brotan los topes en el mapa del valle (gancho).
2. Gráfica en serrucho de la velocidad (frenas/brincas/aceleras ×50).
3. Tablero de desgaste sobre el carro en rayos X con cámara lenta en el golpe.
4. Probeta de gasolina + monedas por pasada.
5. Tambos de 200 L que se apilan en el lote (miles de litros al mes).
6. Cronómetro + monitor ECG que se sobresalta en cada tope de la ambulancia.
7. Topes que se hunden y cojines que brotan (solución).
8. Perfiles de los topes «cada uno a su modo» con ✔/✘ de pintura y reglas de altura (ley_1).
9. Hoja de petición que se escribe sola + firmas que se suman + báscula «entre más seamos, más pesa».

## Cómo rehacer
- Voz: `python fab.py jch_topes_54 voz` → `seleccionar` (si falla por memoria: `FAB_WHISPER_INT8=1`, con turno) →
  `python nucleo/idioma_voz.py jch_topes_54` → `python codigo/tiempos.py` → regenerar `timeline.json` (escenas de tiempos.json).
- Cuadros: `python nucleo/atlas3d/turno.py --yo jch_topes_54 "python videos/jch_topes_54/codigo/render.py reel --cuadros 66 91.6"`.
- Mezcla: `python codigo/mezcla.py` → `audio/mezcla.wav`.
- MASTER: `ffmpeg -i salida/jch_topes_54_mudo.mp4 -i audio/mezcla.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -shortest salida/jch_topes_54_MASTER.mp4`.

## Sesiones
| # | Tramo | Estado |
|---|---|---|
| 1 | investigación, guion, voz, escenas 3D, petición, mezcla, render, MASTER, publicación | ✔ 3-dic |
