# Tomas Kit Atlas 3D · tes_nivel_mal (Gavilán, 24-dic-2026)

Código: `tomas.py` (tiempos anclados a palabras; al llegar `timeline.json` se rehace solo) · capas propias en `capas_nivel.js` (módulo; `atlas.js` sin tocar) · modelos en `sacar_modelos.py` · gigante animado por código en `mazo_gigante.py` · Solstheim con relieve real en `solstheim*.py`.

| Toma | Punto | Qué se ve | Pieza nueva |
|---|---|---|---|
| at_gancho | intro_3-4 | la ruta gigantes → Colegio → Solstheim ES la barra de nivel; se vacía en «para nada» | barra_ruta |
| at_p14 | p14_2 | armadura que salta a la fragua, arde y se cura | remolino_cura |
| at_p13a | p13_1 | portal, atronach que busca enemigo, +0 | portal_inv |
| at_p13b | p13_3 | espada vinculada ×4 gemas contra arco ×1, sobre un cangrejo | gemas por tajo |
| at_p12 | p12_2-3 | cerradura real; 10 cerraduras del mapa que se apagan; ganzúas rotas | cerradura |
| at_p11 | p11_3-4 | gigante a mazazos con la armadura; el escudo vuelve azul la experiencia | gigante animado |
| at_p10 | p10_1-2 | 1 flecha contra 12 dagas; daédrica = hierro | corro de dagas |
| at_p9 | p9_1-2 | metal fundido: 94 contra 192 | colada |
| at_p8a | p8_2 | seguidores que chocan con su techo de cristal | techos_nivel |
| at_p8b | p8_4 | J'zargo y Frea rompen el techo | techos_nivel (roto) |
| at_p7 | p7_2-3 | poción: 1 vuelta contra 5; 12 hogueras | espiral_tubo |
| at_p6 | p6_2 | cuatro maestros con el aro atascado en 90 | aro_maestro |

## Decisiones sin el usuario
- `vuelve=` (exención de repetidos.py) solo donde la voz nombra otra vez el mismo lugar u objeto: Colegio, campamentos, cerradura, poción, daga de hierro, y conteos (gemas, 12 dagas).
- `impacto_xp` (chispa dorada = experiencia; gris = nada) se usa a propósito en varias tomas como código visual del video. `repetidos.py` no lo cuenta, porque lleva sus tiempos dentro de `golpes`; `techos_nivel` igual (at_p8a/at_p8b).
- Escudo unido al brazo de una armadura de acero de pie (pose propia, `pose_armadura.py`): los dos primeros mazazos la empujan y el tercero cae en el escudo levantado.
- `guerrero_espada` / `guerrero_arco`: armadura de hierro con la espada daédrica y el arco vinculado en morado, porque la espada ligada suelta del juego es una malla de 3 vértices. Sustituyen a las armas que flotaban en at_p13b.
- `SIN_TEX` en `tomas.py`: las mallas sin textura del juego (barrera del Colegio, estela de la flecha, página del tomo) se ocultan; salían como láminas blancas.

## Mejoras del Atlas
- **Prueba con/sin en at_p11** (6 cuadros, `rev/hoja_at_p11_con_sin.jpg`): con las capas se ve mejor (luz natural, sombras, aves) → se quedan. Costo medido: 11 s por cuadro con, 7 s sin (incluye la carga).
- **Usadas en las 12:** capas PRO (24 muestras; 32 en at_gancho; 16 en revisión) y `calidad: "aaa"` con paleta sobria; se subió la exposición porque la primera hoja salió oscura.
- **Según la frase:** humo_columna (fogatas, fragua, Jorrvaskr), aves, nubes_mapa (at_gancho, at_p12, at_p7), almas (at_p13a).
- **Nueva y opcional en `atlas.js`:** `realceTex` (0..1) aclara modelos oscuros con su propia textura; solo actúa si la capa la pide.
- **No usadas:** `viste.py` (no hay interiores de cerca) y `capas_novela.js` / `capas_accion.js` (los modelos de Skyrim no traen animación; las poses se hornean aparte).

## Avance

### Tope de rondas (24-dic, Tlacuache)
- Misma parte rechazada otra vez → ese tramo pasa a ventana de clip real (`_ventanas.json`) y se avisa la frase. Lo «menor» no frena.
- Se renderiza conforme aprueba el revisor, sin juntar las 12. Piso: 20 % (≈185 s). A las 17:00, avisar cuáles faltan.
- Ronda 1 del revisor aparte: ✗ gancho, p14, p13b, p11, p12, p9, p8a, p7, p6 (corregidas todas, ronda 2 pendiente); p13a, p10 y p8b aún sin revisar.
- **Margen real: ~9 s** (194 de 922 s; mínimo ~184,5 s). Antes de pasar un tramo a clip real: `cuota.py` con ese tramo fuera. Si baja del 20 %, no se quita: se simplifica la toma (mapa, losa, barra o números, sin armaduras ni armas) o se alarga una ya aprobada, nunca en el último 30 %. Si ni así, avisar a Tlacuache: el video pasa al 26; el candado no se salta.
- **OJO:** `cuota.py` suma las tomas completas (194,0 s) y NO resta las ventanas de clip real. Con las ventanas de antes el Atlas a la vista era 182,4 s (19,8 %); acorté las de gancho, p11 y p7 → **184,7 s a la vista (piso 184,5)**. Margen real 0,2 s: ningún tramo más pasa a clip; lo que falle se simplifica.
- **Actualización (Tlacuache, vía «Buenos días»; decisión de Edson según ese mensaje):** este video se mide por toma completa (21,0 %). Orden si el revisor rechaza dos veces: 1) simplificar, 2) tapar con clip real solo lo necesario, 3) nunca quitar la toma entera sin avisar. `cuota.py` antes de cada cambio. Ventanas de gancho, p11 y p7 se quedan.
- Ronda 2 (10:15): revisión pre-render ✔ at_gancho · ✔ at_p13a · ✔ at_p13b (revisor aparte). ✗ at_p14 solo de 8,1 s al final: el velo del remolino de curación parte al personaje; corregido aparte.
- Ronda 2b (10:20): revisión pre-render ✔ at_p11 · ✔ at_p12 · ✔ at_p9 · ✔ at_p8a · ✔ at_p8b · ✔ at_p7 (revisor aparte). Retoques menores tras el ✔: p11 sin la piel de oso (parecía suspendida) y cámara un poco más abierta (la maza se cortaba arriba); p7, Cuenca del Dragón corrida del escudo del mapa.

### Tomas terminadas (✔ revisor + render + mp4 comprobado)
| Toma | Archivo | Ventana (s del video) | Duración | Clip real encima |
|---|---|---|---|---|
| at_gancho | `atlas/render/at_gancho.mp4` | 28.3-43.9 | 15.57 | 37.14-38.65 |
| at_p13a | `atlas/render/at_p13a.mp4` | 106.3-118.0 | 11.67 | — |
| at_p13b | `atlas/render/at_p13b.mp4` | 125.3-135.0 | 9.63 | — |
| at_p12 | `atlas/render/at_p12.mp4` | 154.0-172.1 | 18.09 | 162.14-163.69 |
| at_p9 | `atlas/render/at_p9.mp4` | 281.8-305.0 | 23.18 | 293.55-295.27 |
| at_p8a | `atlas/render/at_p8a.mp4` | 359.9-372.5 | 12.63 | — |
| at_p8b | `atlas/render/at_p8b.mp4` | 379.4-393.7 | 14.27 | — |
| at_p11 | `atlas/render/at_p11.mp4` | 201.5-219.0 | 17.52 | 209.99-211.44 |
| at_p7 | `atlas/render/at_p7.mp4` | 427.6-452.3 | 24.68 | 440.43-441.90 |
| at_p14 | `atlas/render/at_p14.mp4` | 84.6-95.7 | 11.12 | — |
| at_p10 | `atlas/render/at_p10.mp4` | 229.4-247.6 | 18.17 | 239.88-241.50 |
| at_p6 | `atlas/render/at_p6.mp4` | 495.2-512.7 | 17.49 | — |

- Ronda 3 (10:35): revisión pre-render ✔ at_p14 (remolino corregido) · ✔ at_p10 · ✔ at_p6. **Las 12 tomas aprobadas por el revisor aparte.** Retoques de p11 y p7 vistos en cuadros por Gavilán.

**TERMINADO 24-dic 10:59: las 12 tomas en `atlas/render/`** (1920×1080, 30 cps, sin negros ni congelados; 12 cuadros de cada mp4 mirados en `rev/_fin1-4.jpg` y `rev/hoja__fin1.jpg`). chequeo 0 ERROR · repetidos 0 ERROR (1 AVISO: 6.3 s sin evento nuevo en at_p11, 205.5-211.7, con clip real desde 209.99) · cuota 194 s = 21 % (20.0 % a la vista). Ningún tramo hubo que taparlo por rechazo del revisor.

- **Corrección de Edson en at_p11 (24-dic): «se ve rara la mano se cruzan».** Causa real: `giant.nif` viene en A (brazos YA colgando) y `mazo_gigante.py` los bajaba como si viniera en T → cada brazo cruzaba el pecho. Ahora la pose vive en `gig_pose.py` (sube a la horizontal y desde ahí mide), maza en la mano del lado del golpe (`MZ="L"`), gigante a −120°, cámara más abierta. Vista previa sin GPU ni Blender: `ve_gig.py`; dónde cae la maza: `gig_donde.py`. Lección: a todo personaje animado por código se le miran los brazos DE FRENTE y en recorte grande antes de dar el ✔. En at_gancho el gigante sale pequeño y de espaldas, no se nota: no se rehace.
- at_p11 rehecha: ✔ del revisor aparte (24-dic, 2.ª vuelta; en la 1.ª marcó al guerrero de espaldas 4.4-5.7 s: tramo de `camina` de longitud 0, corregido).

- **at_p11 v2 RENDERIZADA 24-dic 12:27** → `atlas/render/at_p11.mp4` (17.53 s, misma ventana 201.5-219.0, sin negros ni congelados; 16 recortes grandes del mp4 mirados en `rev/_p11fin.jpg`). La vieja: `pruebas/at_p11_v1.mp4`.
