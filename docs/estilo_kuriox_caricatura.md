# Kuriox · «Caricatura 2D pro» (desde el 14-dic-2026, RGC §R75)

_Pedido del usuario (14-dic-2026): «hay errores de animación, hay que cambiar el estilo: que sea igual 2D caricatura, pero bien hecho, con buenas animaciones, buenos efectos… algunas están mal hechas, sobre todo las manos, y el movimiento de algunas cosas no está bien hecho». Visto en `utiles_escolares` (9-dic) y `cocina_oculta` (13-dic), hechos con los kits planos `nucleo/mg_estuche.py` y `nucleo/mg_cocina.py`._

## Qué se queda y qué cambia
| Se queda (funciona) | Cambia (falló) |
|---|---|
| Fórmula: objetos cotidianos / «para qué sirve» / «qué pasa si», lista de 10-12 puntos | Figuras planas que se deslizan y giran como recortes rígidos |
| Secuencia YT: clips reales intercalados (§R71 gameplay/imagen limpia) | Movimiento lineal, sin aceleración, sin anticipación ni asentamiento |
| Voz Marto, comentarios con burla (§R18, §R50) y tarjetas cotejadas (§R74) | Manos burdas: palma y dedos mal proporcionados, dedos-palito, manos que cambian de tamaño |
| Paleta cálida de `mg_estuche` (azul/rojo goma, papel crema) | Efectos de una sola capa (un destello plano y ya) |
| ≥ 3 animaciones nuevas por video (§R48) | `mano()` de `mg_estuche.py` — RETIRADA, no se reutiliza |

## Motor
- **`nucleo/toon.py`** (el de `gato_cobarde`, `docs/estilo_cartoon90.md`): cada cuadro se redibuja; formas elásticas (`blob`, `tubo`, `eje_curvo`) que se estiran y aplastan con volumen; trazo de tinta de grosor variable re-trazado a 12 dibujos/s (`FPS_DIB`) con el movimiento a 30 fps; sombra de celda de 2 tonos (`sombra_celda`); cámara con capas y paralaje; `final()` = luz + grano + viñeta + bloom.
- Curvas de tiempo: `Pista` (claves con anticipación/rebote/muelle), `muelle`, `lag` (acción superpuesta), `pulso`, `rebote`, `tiembla`. Prohibido mover nada con `lerp` lineal pelón.
- Formato horizontal 1920×1080 para los largos (toon nació vertical: comprobar `W, H` de `motor` antes de la primera escena y fijar el formato del video).
- Las piezas propias del canal van en `nucleo/toon_kuriox.py` (manos, objetos cotidianos, efectos); `mg_estuche`/`mg_cocina` solo se usan como paleta y referencia de diseño de tarjetas, no como acabado.

## Los 12 principios, cómo se aplican aquí (lista de control)
1. **Aplastar y estirar** — todo lo que cae, golpea o arranca se deforma conservando el área.
2. **Anticipación** — antes de cada acción grande, un contra-movimiento de 4-8 cuadros.
3. **Puesta en escena** — una acción a la vez en foco; el resto quieto o desenfocado.
4. **Pose a pose** con claves en `Pista`; nada de interpolar posiciones a mano.
5. **Acción continuada y superpuesta** — puntas, cordones, tapas, gotas y dedos llegan después del cuerpo (`lag`).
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

## Primer video del estilo
Antes de producir: construir `nucleo/toon_kuriox.py` con la mano (7 poses) y 2-3 objetos de prueba, renderizar una prueba de 10 s y pedir su visto bueno por la tele (§R25) antes de hacer el video entero (como la toma de prueba del Kit Atlas, §R54).
