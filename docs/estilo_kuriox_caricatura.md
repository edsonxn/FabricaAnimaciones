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

## 2.5D: la acuarela en capas con profundidad (Ajolote, 22-dic-2026)
_Pedido del usuario (22-dic): «en X hay gente que hace videos 2.5D, 2D combinado con 3D… le quedaría bien a Kuriox para mostrar
los procesos y animaciones». Se SUMA a la acuarela del cachalote y a la vara §R75; no cambia de motor (§R37): sigue siendo Python
y el `acuarela.py` de cada video, con una capa encima que es opt-in._

**Qué es:** la cámara multiplano de toda la vida (la de *Bambi*, 1942) hecha por código. Cada pieza se pinta UNA vez con el kit
acuarela en su propia hoja transparente (papel, lavado con borde húmedo, tinta que hierve en 3 dibujos a 12 fps) y la hoja vive
en un espacio 3D. Kit: **`nucleo/acuarela25d.py`** (`Hoja`, `Camara`, `camara_claves`, `Luz`, `componer`, `a_pantalla`).

**Lo que suma, y para qué sirve en un video de PROCESOS:**
| Técnica | Cómo se pide | Para qué en Kuriox |
|---|---|---|
| Parallax real: hojas a varias profundidades y la cámara que se desliza | `Hoja(...).en(x, y, z)` + `camara_claves` | el gancho: «el mundo» del objeto (granos en la sartén, piezas en la mesa) con fondo, medio y primer plano |
| Suelo en perspectiva | hoja acostada `rx=-90` con `orden=-1` | apoyar los objetos: se acaba la sensación de recorte flotando |
| **Vista explosionada** | las capas del objeto se separan en z y una gira como puerta (`ry`, ancla en la bisagra) | ENSEÑAR POR DENTRO: cáscara, relleno, germen… cada capa se nombra cuando la voz la nombra |
| Hojas que giran en el espacio, con canto de cartón | `ry`/`rx`/`rz` + `grosor=` (la cara de atrás sale más oscura) | datos que se voltean (disco del 14 %), piezas que salen volando girando, el objeto que da la vuelta |
| Cámara que ENTRA entre las capas | claves de cámara cada vez más cerca, desenfoque por distancia (`apertura`) | «vamos adentro»: el espectador viaja como Kuri, sin cortes |
| Luz sobre las hojas | `Luz(dir, amb, dif, focos=[(pos, color, fuerza, radio)])`: cada hoja se ilumina según su ángulo y su distancia a cada foco | el fuego que calienta desde abajo, la lámpara de Kuri que pinta de turquesa lo que tiene cerca |
| Sombra proyectada | `sombra=` distancia a lo que hay detrás: se separa y se ablanda sola | contacto y profundidad legibles en celular |
| Bruma en lo lejano | `Camara(bruma=(z0, z1, color, máx))` | el fondo se queda atrás y no compite con el dato |

**Reglas de uso (de la prueba):**
- Datos en pantalla = hojas cerca del plano de foco (si quedan delante, el desenfoque los vuelve ilegibles, §R72).
- Lo que la voz dice que pasa DENTRO se ve dentro: al calentar, el grano se cierra solo A MEDIAS para que se vea la gota volverse
  vapor (§R04 promesas visuales).
- Una hoja grande que pasa por detrás de la cámara se descarta entera (no se recorta): suelos y paredes de tamaño justo.
- **SUELO SIEMPRE (crítico a ciegas, 22-dic):** sin piso, el 2.5D se ve como piezas flotando en papel vacío. El suelo (sartén, mesa)
  se queda en TODO el plano y se empuja al fondo (`z` mayor) en los acercamientos, para que no parpadee al rozar la cámara.
- El final no se queda quieto: entran piezas al fondo (multiplano) mientras la cámara deriva de lado y se nota el parallax.
- Ancla = punto de giro: para una bisagra, el ancla va en el borde (aquí el corte del grano, que es el centro de su dibujo).
- Kuri, rótulos y pegatinas van en su propia hoja (`clave=` cambia la cara o el número sin repintar cada cuadro).
- Costo (22-dic, `corcho_botella`, cuadros SEGUIDOS): 1,46 s por cuadro 1080p con 35-60 hojas en un proceso, 0,40 s efectivos con 6 → un video de 5:19 ≈ 51 min. Medir con `_ritmo.py` antes de prometer.
- La vara de §R75 sigue entera: aplastar y estirar, anticipación, `e_back` al llegar, efectos en capas, tira de movimiento.

**Prueba:** `videos/_kit_kuriox25d/prueba_15s/salida/kuriox25d_prueba_MASTER.mp4` (16,9 s, «¿Por qué revienta una palomita?»): multiplano en la sartén → el grano se abre
en vista explosionada → la cámara entra y aparece el agua (14 %, disco que se voltea) → 180 °C con el fuego iluminando las capas y la
gota que se vuelve vapor → la cáscara sale volando en 3D y la espuma crece hacia la cámara. Datos con fuente en su `guion.py`.

### Correcciones tras la prueba (22-dic-2026, estrenadas en `videos/corcho_botella/`)
_El usuario aprobó el estreno con dos peros: las piezas flotaban y los fondos estaban vacíos._
- **Sombra de contacto:** `Hoja.en(..., piso=Y)` = la altura del suelo. Pinta una sombra oscura y corta pegada a la base y otra
  tumbada que se aleja de la luz; si la pieza salta, la sombra se queda abajo, se abre y se aclara. Toda pieza apoyada lleva `piso=`.
- **Ambientes en capas:** `nucleo/ambientes25d.py` → `Comedor`, `Bodega`, `Cocina` (`piso=`, `quita=(...)` para sacar piezas que
  estorben): pared, muebles, mesa en perspectiva, luces y objetos en primer plano. Nunca papel vacío detrás.
- **`prof=(x, y, z)`**: orden de tapado común para las piezas de UN objeto (vidrio, líquido, corcho). Sin eso, con cámara alta el
  corcho se dibuja encima del cuello y el líquido desaparece detrás del vidrio; lo que va dentro de algo girado también lo lleva.
- **`mira=True`** en letreros, tarjetas y manómetros: siempre de cara a la cámara (sin eso quedan de canto en los giros).
- **`viva=True`** solo para hojas que cambian en cada cuadro (chorros); **`caja=`** limita lo que se pinta. Lo demás se cachea.
- Letreros a menos de ~±450 px del punto al que mira la cámara, y cerca de su plano de foco: más lejos se cortan o se desenfocan.
- Acercamientos fuertes: pintar la pieza otra vez en grande (`H1(..., z=)` en `piezas_corcho.py`), no estirar la hoja.
- **Antes del render, `python _barre.py`** (`videos/corcho_botella/`, 1 min): evalúa cámara y poses de TODOS los cuadros sin pintarlos. El render
  tronó en 3:45 por una copa que nace de tamaño 0 (división entre su altura); las hojas cada 3 s nunca caen en ese cuadro.
- **Letreros contra el acercamiento:** un letrero fijo en el mundo se sale cuando la cámara avanza (6 casos en el corcho). Mirarlo en su PRIMER y en su
  ÚLTIMO cuadro, no a la mitad; si la cámara se mueve, que se recoja con ella (`ac` en `plano_h.py`, «1 MILLÓN»). Brazos que entran: ancla cerca del
  borde de la hoja (470, no 960) o la manga termina en el aire.
- **Arreglar sin rehacer todo:** borrar solo los segmentos tocados y reanotar los demás con `cache_escenas.conservar(car, ks, firma)`.
