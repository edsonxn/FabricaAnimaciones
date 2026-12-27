# Kit Atlas · Albion «vestir»: cómo se usa (Ajolote, 26-dic-2026)

Se aplica ENCIMA de una toma ya hecha: no toca su guion, sus tiempos ni sus acciones. Todas las piezas y los trajes son del juego.

```python
from nucleo.atlas3d.albion import vestir
E = vestir.viste(E, 'T1')          # E = el diccionario de la toma, justo antes de guardarlo como JSON
```
O sobre un JSON: `python nucleo/atlas3d/albion/vestir.py tomas/T1.json T1 tomas/T1.json`

Sin esa llamada, las tomas viejas salen igual: `T3a` a 13.5 s y 22.81 s comparada con los cuadros del video, diferencia 0-1 de 255.

## Qué hace cada opción de `viste(E, toma, …)`
| Opción | Por defecto | Qué cambia |
|---|---|---|
| (siempre) | — | Escenario vestido, luz fría contra cálida, cielo, bruma, suelo y sombras de contacto de esa toma |
| `elenco` | `True` | 26 papeles con traje y cara distintos (`pj3/`). `False` = los de antes. Un dict cambia solo un papel: `{'ofA': 'pj3/ofC'}` |
| `cam` | `True` | Cámara más cerca y de 3/4 en los tramos de personajes. No cambia la duración ni las claves |
| `nombres` | `True` | Solo T2a y T2b: nombres oficiales de las zonas y «THE OUTLANDS», siempre nítidos |
| `reposo` | `1` | Baja los brazos abiertos cuando cuelgan. No toca un gesto con la mano arriba. `0` = como antes |
| `ajuste` | `{}` | Retoca la paleta: `ajuste={'sat': 1.0, 'vin': .3}` |
| `paleta` | la de la toma | `salon`, `boveda`, `tarde`, `yermo`, `noche` |
| `plata`, `silueta`, `sombras` | — | Fuerza del brillo de las monedas, del contraluz y de la sombra bajo los pies |

## Qué aplicar en cada toma
| Toma | Aplicar | Qué se gana | Ojo |
|---|---|---|---|
| R | todo | Salón vestido y con luz | El elenco no cambia aquí: todos llevan su traje anterior |
| T1 | todo | El ladrón de frente, enfocado y con luz propia; carga el saco con la mano; público variado; la nota sale a un lado y no lo tapa | Los rótulos 2D siguen a la cámara nueva: volver a sacar las anclas. En el instante en que saca la nota (14.0 s) el papel le cruza la cara |
| T2a | todo | Mapa con nombres; estepa con ruinas y rocas en vez de vacío; jinete más grande | **Quitar los `z_*` de T2a en `atlas/rotulos.py`** (función `mapa`) o los nombres salen dos veces |
| T2b | todo | Mapa con nombres y la losa con vida alrededor | **Quitar los `z_*` de T2b**, igual que arriba |
| T3a | todo | Se va la franja dura de sombra; vecinos distintos y con cara; el aro del voto ahora es pintura y se ve | Los dos carteles CLAP salen enteros a los 13 s y cortados a los 18 s, cuando la cámara se acerca |
| T3b | todo | Almacén y sala del consejo con muebles; votantes distintos y girados; el que paga lleva contorno de luz y las monedas son más chicas | Es la toma más discutida: ver «Lo que dijo el crítico» |
| T4a | todo | Bóveda con armas y cofres en lugar de muros pelones; guardias de frente, con uniforme y botas | A los 11 s la carreta sigue lejos y el ladrón la tapa: eso es del recorrido de la toma |
| T4b | todo | Patio de noche; yelmo, peto y botas esperan apoyados en cajas y viajan al novato, ya no flotan | El peto parado sobre la caja todavía puede leerse como «cuerpo sin cabeza». La armadura final sigue siendo la de `guardiaA` a propósito |
| T5a | todo | Campo de batalla al atardecer, con cielo | La caída del mamut es la misma: aquí no se cambió la acción |
| T5b | todo | Se va el bloque negro de entre los cofres; el ladrón se distingue | — |
| T6 | todo | Público que mira al maestro, cámara a un lado, plaza vestida | — |

## Para rehacer el video
1. En `videos/fls_fricks/atlas/tomas.py`, aplicar `viste` a cada toma antes de guardar su JSON.
2. Quitar los `z_*` de T2a y T2b en `atlas/rotulos.py`. DRAMATIZED y «SUSPECTED, NEVER PROVEN» se quedan: esos los sigue pintando ese archivo.
3. Volver a renderizar cada toma CON sus anclas, porque la cámara cambió, y pasar otra vez `rotulos.py`. Los tiempos no cambian, así que los `_sfx.json` sirven.
4. Pasar el revisor de §R78: aquí se revisaron cuadros sueltos, no las 11 tomas completas.

## Lo que dijo el crítico (tres lecturas a ciegas, en Opus, sin saber cuál era la nueva)
- **Ronda 1 contra el video publicado:** gana la nueva en 16 de 16 parejas.
- **Ronda 2 contra el video publicado:** 8 de 8. **Contra la ronda 1:** gana 8, empata 1 (T5b a 4 s) y pierde 3 (T3a a 4 s, T4a a 11 s, T4b a 2 s).
- Se corrigieron esas tres y otro crítico las volvió a ver: ganan las tres, y T1 a 14 s también.
- **T3b a 12 s quedó dividida:** el primero eligió la nueva por mucho; el otro, la de la ronda 1 por poco. Se corrigió lo que señaló (cámara, el que paga y las monedas), pero ese último arreglo ya no pasó por un crítico.

## Lo que sigue flojo
- Los pies del ladrón se alternan bien, pero los cuadros no alcanzan para jurar que no patinan: verlo en `muestra/T1_movimiento.mp4`.
- La correa del saco no existe como pieza: la mano la «agarra» sobre el pecho.
- La caída del mamut (T5a) se ve mejor iluminada, pero la acción es la misma.

## Dónde está cada cosa
- Código: `nucleo/atlas3d/albion/vestir.py`, `vestir.js` (herramientas y paletas), `vestuario_tomas.js` (receta por toma). En `juego.js` hay dos ganchos apagados por defecto: `E.elenco` y `E.reposo`.
- Trajes: `C:/FabricaPesados/albion/glb/pj3/`, fuera de git. Se rehacen con `ropa_v2.py` y `elenco_v2.py`, en `C:/FabricaPesados/albion/`.
- Pruebas: `prueba.py` (cuadros), `mosaico.py` (antes y después), `ciegas.py` (parejas para el crítico).
