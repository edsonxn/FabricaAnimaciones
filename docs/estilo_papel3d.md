# Estilo «MUNDO DE PAPEL» (three.js papercraft pop-up) — 29-nov-2026

Primer uso: `videos/jchn_261129_dengue/` (reel de Noticias de Juchipila, dengue). Inspirado en el demo de @threejs
«xikhar/papercraft» (Shikhar): un mapa a lápiz que se voltea pieza por pieza como hojas de libro y deja ver el color, objetos que se
levantan como libro pop-up, desenfoque de maqueta y luz de día a noche. Todo por código, local, sin APIs de imagen.

## Piezas (copiar la carpeta `papel3d/` del ejemplo y cambiar la historia)
| Archivo | Qué hace |
|---|---|
| `datos_mapa.py` | Overpass (OSM) + relieve Terrarium (AWS) → `datos/` (estado, municipios, ríos, carreteras, calles, edificios) |
| `texturas.py` | texturas LÁPIZ y COLOR en 3 escalas (estado 7.5 px/km, cañón 40, pueblo 400) + `mapa.json` (casas, árboles, cerros, lugares) |
| `base.js` | `Capa` (piezas irregulares que se voltean con una ola: sombreador con uTiempo), `popup`, `Post` (tilt-shift + ACES + grano + viñeta), `Ruta` (cámara) |
| `objetos.js` | mosco, cubeta, llanta, maceta, bebedero, bolsa, gente de cartón, fachadas, letreros y banderitas |
| `papel.js` | la historia: escenarios, olas y objetos amarrados a palabras de `timeline.json` con `P('palabra', n, desfase)` |
| `render.py` | Edge sin ventana con GPU (reusa `nucleo/tactica3d/render3d.py`): `--cuadros t1 t2…` para revisar, sin argumentos = `papel.mp4` |

Montaje: `papel.mp4` entra en `efectos.py` como FX `video` a cuadro entero de 0 al final; encima van subtítulos, cifras, rótulos y
cierre. El motor secuencia pide `medios/scene-NNN.jpg`: un cuadro fijo del render por beat. 1080x1920, 67 s = 2 020 cuadros en ~2 min.

## Errores que ya costaron (no repetir)
- InstancedMesh que arranca en escala 0 → `frustumCulled = false` (si no, desaparece y quedan solo sus sombras).
- La cara de color de cada pieza ya va reflejada: usa el MISMO orden de índices que la de lápiz (si no, nunca se ve).
- Piezas grandes (5 km) con «papel suelto» (`reposo`) asoman por encima de las capas finas: `reposo` ≈ 0 y `levanta` bajo.
- Cámara de 300 km a 1 km: interpolar objetivo + dirección + log(distancia), tangentes por tiempo; Catmull-Rom normal se mete bajo el mapa.
- Vertical 9:16 con fov 38 ve muy poco de ancho: en escenas de calle, fov 50 y objetos acomodados en profundidad, no en fila.
- Banderitas y letreros con tamaño constante en pantalla (escala ∝ distancia a la cámara).
- Rótulos sobre el mapa amarillo: siempre con `caja`; nada encima del letrero de un edificio 3D.
