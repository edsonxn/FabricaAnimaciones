# gta_short_3612 · tomas 3D verticales (Gavilán) · cuadros de revisión, vuelta del revisor (31-dic)

Encargo de Tlacuache: 3 tomas 1080x1920 a 30 fps hasta CUADROS DE REVISIÓN. El render completo lo forma Tlacuache.

| Toma | Frase | Global (voz de las 13:07) | Dura |
|---|---|---|---|
| `t1_isla` | g_1 | 6.733 → 14.400 | 7.67 s (Tlacuache la alargó hasta la entrada de b_0) |
| `t2_pozo` | b_0 | 14.133 → 20.600 | 6.47 s |
| `t3_tres` | b_3 | 35.433 → 43.533 | 8.10 s |

## Archivos (todo en `atlas/`)
- `tomas.py` = dirección de las tres; lee `timeline.json` y `palabras.json`. Si cambia la voz: volver a correrlo y repetir los cuadros. Escribe `tomas/*.json`, `_lista.json` y `render/<toma>_sfx.json`.
- `bunker.js` = módulo propio (búnker, ladera, puerta, estado en losa, nubes, puente, helicóptero, letreros).
- `materiales.py` (texturas y modelos), `suelo.py` (suelo de la isla), `sonidos.py` (`sfx/*.mp3`).
- `cuadros.py <toma> [t…] [--hoja x]` = cuadros de revisión → `previews/tomas_<toma>[_x].jpg`. Solo dentro de `turno.py`.

## Hecho (31-dic)
- Vuelta del revisor aparte: aplicado TODO lo de «antes» y lo opcional de las tres tomas. Hojas `previews/tomas_<toma>_e.jpg` miradas (18-24 cuadros cada una).
- Segunda corrección, MIRADA en `previews/tomas_<toma>_f.jpg` y `tomas_t1_isla_g.jpg`:
  - T1: sin niebla morada ni franja en el horizonte, sin marco gris alrededor de la isla (la orla es mar abierto), pulsos rosas apagados antes de la picada, árboles sobre la ladera estirada.
  - T2: sin abanico de líneas rosas (1.78) ni sombra dura (2.4); la escalera se pierde en lo oscuro.
  - T3: el calvo solo en cuadro (3.78-5.0), pelo de Merle oscuro, «DR. MERLE» a la derecha y (Tlacuache) más abajo.
- 13:10: Tlacuache lanzó el render de las tres. ◐ Falta mirar en el MP4 el final alargado de T1 (6.8-7.67) y el movimiento.
- `chequeo.py`: 0 ERROR dentro de las tres tomas (quedan 3 del video, abajo). `repetidos.py`: 0 ERROR, 1 AVISO (hueco en t2).
- `mascara.py` → `tex/tierra_limpia.png` (letras del mapa sin mordidas; `rotulos_mapa.py` solo sirve para mapas de WoW).
- Los tiempos DENTRO de cada toma son locales a su frase: si la voz nueva de b_2 mueve T3, basta volver a correr `tomas.py` para tener la posición global en `_lista.json`.

## Decisiones
- T1: el sello y la leyenda del mapa se borran por código. Suelo de la isla propio (`suelo.py`). El puente rojo es un «puente que no existe»: sale, no llega y se cae.
- T2/T3: cuerpos boca abajo con ropa, sin sangre. «YOU» va debajo del cuerpo para no tapar a Merle.

## Sin comprobar
- Movimiento: solo se han visto cuadros sueltos, nunca el video corrido.
- Sonidos: no escuchados.

## Comandos de render (NO lanzados)
```
python nucleo/atlas3d/turno.py --yo gta_short_3612 "python nucleo/atlas3d/render.py videos/gta_short_3612/atlas/tomas/t1_isla.json videos/gta_short_3612/atlas/render/t1_isla.mp4"
python nucleo/atlas3d/turno.py --yo gta_short_3612 "python nucleo/atlas3d/render.py videos/gta_short_3612/atlas/tomas/t2_pozo.json videos/gta_short_3612/atlas/render/t2_pozo.mp4"
python nucleo/atlas3d/turno.py --yo gta_short_3612 "python nucleo/atlas3d/render.py videos/gta_short_3612/atlas/tomas/t3_tres.json videos/gta_short_3612/atlas/render/t3_tres.mp4"
```

## Pendiente de Tlacuache (el chequeo lo marca como ERROR del video)
- Atlas = 36 % del video (tope 30 %) y `t3_tres` cae después del 70 %.
- `efectos.py` no mete todavía las tomas.
- Revisor aparte (RGC §R78): hizo una vuelta (ninguna pasó); falta su ✔ sobre las hojas nuevas.
