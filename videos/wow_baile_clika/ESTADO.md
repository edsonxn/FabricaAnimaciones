# wow_baile_clika — personajes de WoW bailando «La Clika Acelerada» (23-dic-2026)

Encargo corto del camarada Edson: muñecos reales de WoW bailando rapidísimo, como los stickers de los comentarios. **Sin publicar: falta que él diga dónde va.**

- Vertical 1080×1920, 60 cps, ~16 s, cierra en bucle. Sin narración ni subtítulos.
- Canción: del 24.4 al 40.5 s de `fuente/la_clika_acelerada.wav` (48 golpes; es el par de puntos que mejor empalma en bucle). El grupo toca en vivo y el tempo baja de ~185 a ~177: por eso `golpes.py` saca la lista de golpes reales y nadie usa un bpm fijo.
- Orden: orco (8 golpes), múrloc con sombrero de copa (8), tauren, elfa de la noche, enano, no-muerto (4 cada uno) → todos en la entrada de Ventormenta (16) con ogro de dos cabezas, pirata, humana y una rana gigante.
- Todos hacen su baile original del juego (animación 69), con la vuelta escalada a un rebote por golpe. La rana no trae baile: brinca a ritmo por código.

## Rehacer
`python golpes.py` → `python render_baile.py --cuadros 0 5 11` (hoja en `previews/`) → desde la raíz, `turno.py --yo wow_baile_clika "python videos/wow_baile_clika/render_baile.py videos/wow_baile_clika/salida/wow_baile_clika_SIN_MUSICA.mp4 --fps 60"` → `python monta.py` → `python comprueba.py`.
- Quién sale, frases, colores, cámara: `elenco.js`. **Quitar la firma:** `FIRMA = ''` en `baile.js` y rehacer.
- `modelos/` no va a git: copias de `C:\FabricaPesados\wowexport` con solo el baile (`adelgazar.py … EmoteDance Stand`); múrloc = aspecto 15369, exportado de nuevo con el puente.

## Decisiones sin el usuario
- Motor propio y chico (`baile.js`) en vez del Kit Atlas completo: solo hacía falta recortar y bailar.
- Título «¿Cómo se baila esta canción?» y remate «¡Así se baila!»; frases cortas en globos en vez de copiar comentarios reales.

## Cierre (23-dic)
Edson: «el del baile era para mi ya lo descargue» → uso personal, NO se publica en ningún canal ni página. Terminado.
