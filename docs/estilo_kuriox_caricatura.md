# Kuriox · Acuarela del cachalote con vara de calidad (14-dic-2026, RGC §R75 + enmienda)

_Pedido del usuario (14-dic-2026): «hay errores de animación, hay que cambiar el estilo: que sea igual 2D caricatura, pero bien hecho, con buenas animaciones, buenos efectos… algunas están mal hechas, sobre todo las manos, y el movimiento de algunas cosas no está bien hecho». Visto en `utiles_escolares` (9-dic) y `cocina_oculta` (13-dic), hechos con los kits planos `nucleo/mg_estuche.py` y `nucleo/mg_cocina.py`._

## Qué se queda y qué cambia
| Se queda (funciona) | Cambia (falló) |
|---|---|
| Fórmula: objetos cotidianos / «para qué sirve» / «qué pasa si», lista de 10-12 puntos | Figuras planas que se deslizan y giran como recortes rígidos |
| Secuencia YT: clips reales intercalados (§R71 gameplay/imagen limpia) | Movimiento lineal, sin aceleración, sin anticipación ni asentamiento |
| Voz Marto, comentarios con burla (§R18, §R50) y tarjetas cotejadas (§R74) | Manos burdas: palma y dedos mal proporcionados, dedos-palito, manos que cambian de tamaño |
| Paleta cálida de `mg_estuche` (azul/rojo goma, papel crema) | Efectos de una sola capa (un destello plano y ya) |
| ≥ 3 animaciones nuevas por video (§R48) | `mano()` de `mg_estuche.py` — RETIRADA, no se reutiliza |

## Motor (ENMIENDA del mismo 14-dic: el usuario eligió la acuarela del cachalote)
- **Kit `acuarela.py`** (`docs/estilo_acuarela_pincel.md`): papel, lavados con borde húmedo, tinta que hierve a 12 fps, chibi, transición = la acuarela se desborda. Copiar de `videos/chicle_dentro/` (largo horizontal) o `videos/ballena_estomago/` (Short vertical).
- **MANO = MITÓN DE CARICATURA (15-dic, el usuario: «la mano se ve medio rara… cambiarla por una más sencilla, sin dedos, solo el pulgar, como de caricatura»):** `piezas_chile.mano()` = mitón redondo + pulgar salchicha; `cierra` lo acorta y engorda (puño), `antes=` pinta el objeto ENTRE el mitón y el pulgar (el pulgar por delante = se ve que lo agarra). Nada de dedos con falanges. **Piezas de calidad** (de la prueba `videos/chile_dentro/`, cópialas), `brazo_ik()` (dos huesos: la mano LLEGA al objeto), `llamas()` (3 capas + brillo + chispas). La mano bolita de `personajes_ia.nina` se tapa con la mesa o se reemplaza por `brazo_ik` + `mano`.
- Movimiento por claves con anticipación, arco (`- arco·sin(πu)`) y `e_back` al llegar (ver `CLAVES` y `_mano_abanico` en `chile_dentro/plano_a.py`: la muñeca guía, el giro llega tarde, los dedos más tarde aún).
- Alternativa (no es el estilo del canal): `nucleo/toon.py` (`docs/estilo_cartoon90.md`).
- Tira de movimiento: `python _tira.py <nombre> t0 t1 [n]` → `previews/movimiento_<nombre>.jpg`.

## Los 12 principios, cómo se aplican aquí (lista de control)
1. **Aplastar y estirar** — todo lo que cae, golpea o arranca se deforma conservando el área.
2. **Anticipación** — antes de cada acción grande, un contra-movimiento de 4-8 cuadros.
3. **Puesta en escena** — una acción a la vez en foco; el resto quieto o desenfocado.
4. **Pose a pose** con claves (lista de poses con tiempo, ángulo, cierre y arco); nada de mover con `lerp` lineal pelón.
5. **Acción continuada y superpuesta** — puntas, cordones, tapas, gotas y dedos llegan después del cuerpo (retraso de fase).
6. **Entrar y salir suave** — `e_inout`/`e_back`; arranques y frenos nunca secos (salvo un golpe a propósito).
7. **Arcos** — manos, objetos lanzados y cabezas viajan en curva (`bezier2/3`), no en línea recta.
8. **Acción secundaria** — parpadeo, respiración, polvo al aterrizar, temblor de impacto.
9. **Tiempo** — pesado = lento y con poco rebote; ligero = rápido y con mucho rebote.
10. **Exageración** — el remate de cada dato se exagera (ojos que salen, objeto que explota en piezas), sin romper el volumen.
11. **Dibujo sólido** — volumen con sombra de celda y luz coherente (una sola dirección de luz por escena).
12. **Atractivo** — siluetas claras y legibles en la hoja 640×360.

## Manos (lo que más falló)
- Construcción: palma = trapecio redondeado; **4 dedos** (caricatura) de 3 falanges con nudillos, el medio el más largo, meñique ~70 %; pulgar que sale del costado de la palma con su base gruesa, del lado correcto según la mano (izq./der.) y la vista (palma/dorso).
- Tamaño constante: la mano mide lo mismo en todo el video (largo palma+dedo medio ≈ largo de la cara del personaje); se escala solo con la cámara.
- Poses prefabricadas y probadas antes de usarlas: abierta, señalar, agarrar (cilindro), pellizco, puño, pulgar arriba, saludar; cada una con su hoja grande.
- **Contacto real:** la mano que agarra tapa el objeto con los dedos por delante y el pulgar por detrás; el objeto se mueve CON la mano (anclado a la palma), nunca flota a un lado.
- Movimiento: la muñeca guía, los dedos llegan después (superpuesta); al abrir/cerrar, los dedos se curvan en cascada (índice → meñique, 1-2 cuadros de desfase).

## Efectos (buenos efectos = varias capas)
Cada efecto importante lleva al menos 3 de: núcleo brillante + halo (`luz_radial`/bloom), partículas con gravedad y desvanecido, líneas de velocidad (`lineas_velocidad`), anillo de onda, humo/polvo, sacudida de cámara corta, y su SFX. Revisar que la luz del efecto toque las cosas cercanas.

## Revisión antes del render (obligatoria, §R75)
1. `FAB_FX_FINAL=1 python fab.py <v> fx hoja` con cada pieza dibujada en GRANDE (manos, objetos, personajes).
2. Tira de 6 cuadros por cada movimiento principal → `previews/movimiento_<escena>.jpg` (se ve si hay anticipación, arco y asentamiento).
3. Si una mano o un movimiento se ve torpe, se rehace ANTES de seguir; la torpeza de una referencia no se copia.
4. `python fab.py <v> chequeo` (incluye el candado de comentarios §R74).

## Prueba del estilo
`videos/chile_dentro/` (14-dic-2026, 28,6 s, horizontal): gancho de «¿Qué pasa DENTRO de ti si comes el chile MÁS picante?». Si gusta, es el inicio del largo.
