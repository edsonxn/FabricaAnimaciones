# aves_paloma_piloto — PILOTO «Aves conscientes» (la paloma), sin canal

Experimento SIN CANAL (30-nov-2026): NO se sube. Si le gusta al usuario, se vuelve canal nuevo.
- Estilo: ÓLEO POR CÓDIGO = muestra D de `videos/prueba_aves_conscientes/` (three.js + Kuwahara + pinceladas instanciadas).
  Motor copiado en `oleo/` (`comun.js`, `paloma.js`, `pintura.js`, `render.py`, `escena.html`).
- Dinámica: la paloma blanca de la plaza cuenta en 1.ª persona, con humor seco, un sentido por bloque.
  Episodio completo ≈ 7-9 min; luego entran los cuervos «etnógrafos» (estudio de las máscaras, U. de Washington).
- Piloto = 2 min: gancho + bloque de LOS OJOS (campo visual, dos zonas, UV, cabeceo, mito del parpadeo, memoria de personas).
- Voz: Marto (ElevenLabs, biblioteca pública `ojGau167OE7nUATM1xDa`), `eleven_v4_turbo`. Datos con DOI en `guion.py`.
- Entrega: `salida/aves_paloma_piloto_MASTER.mp4` por Rayo + `fab.py avisar`.

## En curso
✔ MASTER `salida/aves_paloma_piloto_MASTER.mp4` (136.4 s, 1080p) enviado por Rayo el 30-nov 15:50. Esperando opinión del usuario.
Rehacer: `python oleo/render.py piloto --fps 30` (~7 min) → `python mezcla.py` (voz + música arana_amarilla tramo1 + 51 SFX).
Whisper en la mezcla final: similitud 0.965; «halcones» quedaba tapado por el graznido → movido después de la palabra.

## Animaciones nuevas (R48)
- Domo del campo visual (shader: semiesfera con hueco ciego detrás y franja binocular encendida).
- Haces de fóvea: haz largo hacia los lados (lejos) y cono corto al frente-abajo con mancha (migajas < 50 cm).
- Cortinilla UV desde el ojo: círculo que vuelve la plaza a falso color violeta; dianas UV en las flores.
- Paletas de pintor como conos (3 del humano, 4 de la paloma + «¿5?» translúcido).
- Cabeceo en cámara lenta con estela de la cabeza y «clavo» que marca la fase quieta; caminadora con banda que corre.
- Tablero de focos «chaser» (usted / yo) con dos velocidades; sello «MITO» pintado.
- Estallido de anillo de conciencia; HUD a mano (Ink Free) encima del óleo.

## Lecciones
- `P.paso` recibe `dt*hK` (reloj de la heroína) o se sale del cuadro en cámara lenta.
- Revisar líneas de visión contra los 9 laureles (posiciones en `mundo.js`) antes de cada cámara: copas a y=6.2, r≈4.3.
- `window._dbg` (piloto.js) da cámara/heroína/señor por cuadro para depurar encuadres.

## Sesiones
- 30-nov (noche): creado; datos verificados por subagente; guion de 2 min.
- 30-nov (tarde): voz Marto, mundo + 29 tomas en óleo, render, mezcla, Whisper, Rayo. Siguiente: lo que diga el usuario → episodio completo (7-9 min) o canal nuevo.
