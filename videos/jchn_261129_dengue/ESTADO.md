# Juchipila concentra casi todo el dengue de Zacatecas — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: página Facebook «Noticias de Juchipila» (noticias_jch, ANÓNIMA, sin YouTube) · PUBLICADO 30-nov-2026 08:17 (fb 28912346978438778)
- estilo: NUEVO «mundo de papel» three.js (papercraft pop-up, como el demo @threejs xikhar/papercraft) → `papel3d/` (código y notas)
- etapa: PUBLICADO (OK de Edson «súbelo ahora», 30-nov 08:17) · post `E:/PaginaFace/paginas/noticias_jch/posts/2026-11-30_0820_dengue-reel`
- siguiente: medir alcance y compartidas en 48 h; opcional: texturas Flow para el siguiente reel de papel

## Sesiones
- alias: «el video del dengue», «el reel del dengue», «el de papel», «jchn_261129_dengue»
- vista previa: no (directo al MASTER; Edson revisa el MASTER antes de publicar)
- leer al empezar: este ESTADO.md · `E:\PaginaFace\CLAUDE.md` § noticias_jch · `papel3d/papel.js` (encabezado)

## Noticia (fuentes, la voz NO las cita)
- Imagen Zacatecas 27-nov-2026: 27 casos en el estado; 23 autóctonos, 4 importados; Juchipila 19, Apozol 2, Fresnillo 2; todos atendidos, ninguno hospitalizado. 18-nov: Juchipila 17 de 21. Lava-tapa-voltea-tira = campaña de la Secretaría de Salud.

## Sesiones
- 29-nov: guion, voz, mapa real, motor papel3d, render 3D (2 020 cuadros en 109 s), efectos, 14 SFX nj_ (cuenta 4, 544 créditos), MASTER, Rayo. «continúa el video del dengue».
- 30-nov: Edson «súbelo ahora» → publicado al momento en Noticias de Juchipila (reel 28912346978438778).

## Hecho
- guion (12 frases, 67.3 s) · voz Carlos Corella (cuenta 4, v4 turbo) 12/12 tomas · idioma OK · tiempos y 19 beats.
- datos reales: Overpass OSM (estado, municipios, ríos, carreteras, calles y edificios del pueblo) + relieve Terrarium (`papel3d/datos_mapa.py`).
- texturas por código, lápiz y color, en 3 escalas (`papel3d/texturas.py`): estado 7.5 px/km, cañón 40 px/km, pueblo 400 px/km.
- motor `papel3d/base.js` (piezas que se voltean con ola, pop-ups, tilt-shift, ruta de cámara log-distancia), `objetos.js` (mosco, patio, gente, fachadas), `papel.js` (la historia amarrada a las palabras).

## Falta
- [ ] Flow: texturas de figuras para el mismo acabado (opcional; esta versión es 100 % por código)
- [x] Rayo · OK de Edson · publicado con `programar --ya` (30-nov 08:17) · `vigia/reels.json` (sin foto: no toca `fotos_usadas.json`)

## Cómo retomar (comandos)
```
python papel3d/render.py --cuadros 0.5 9 19 27 41 58 66     (cuadros sueltos en previews/papel/)
python papel3d/render.py                                    (papel3d/papel.mp4 completo, ~15 min)
python fab.py jchn_261129_dengue fx hoja
```

## Archivos clave
- `guion.py`, `timeline.json`, `beats.json`, `efectos.py`, `kit_nj.py`, `papel3d/` (datos/, tex/, mapa.json, base.js, objetos.js, papel.js, render.py)

## Lecciones de este video (solo lo no obvio)
- InstancedMesh que arranca con escala 0: `frustumCulled=false`, si no three.js guarda una esfera de recorte diminuta y el objeto desaparece (quedan solo sus sombras).
- Cara de color de una pieza que se voltea: ya va reflejada, así que usa el MISMO orden de índices que la de lápiz.
- Piezas grandes (5 km) con «papel suelto» se levantan por encima de las capas finas: reposo casi 0 en la capa del estado.
- Cámara de 300 km a 1 km: interpolar objetivo + dirección + log(distancia) con tangentes por tiempo; Catmull-Rom normal se mete bajo el mapa.
