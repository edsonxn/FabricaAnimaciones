# Kit ATLAS 3D: el mapa del juego se vuelve maqueta (2-dic-2026)

Réplica del lenguaje visual de «Azeroth Mapped Out» (referencias: `youtu.be/IA0yLY5hcW4` y `youtu.be/p1TG7lQpB7s`; el corte lateral del min. 7:40). Es la **base para rediseñar con estilo propio**. Primer canal destino: Crónicas de Warcraft. Prueba: `videos/_kit_atlas3d/` → `salida/kit_atlas3d_MASTER.mp4` (v2 del 2-dic: 80 s, voz del canal, modelos reales del juego).

**Qué hace:**
- El mapa 2D ORIGINAL del juego levanta su relieve.
- Las zonas se recortan y suben como losas con canto y sombra.
- Los árboles crecen y anochece; los caminos se encienden farol por farol.
- Rutas punteadas se dibujan sobre el terreno; las regiones se tiñen con un borde que late.
- Hay banderas que suben y ondean.
- Los modelos 3D DEL JUEGO (wow.export) se ven animados encima: caminan, vuelan, aparecen como fantasma o como silueta.
- Corte lateral esquemático con luz morada.
- La capa 2D (interfaz del juego: rastreador, diálogo, tooltip, sellos, conectores, tablero de cartas) va anclada a los puntos 3D.

## Piezas
| Pieza | Qué es |
|---|---|
| `nucleo/atlas3d/atlas.js` + `atlas.html` | Motor three.js r160. `?escena=<json>` → `window.cuadro(t)` dibuja el instante t (determinista) y `window.anclas()` da `{id: [x, y, visible]}` en píxeles |
| `nucleo/atlas3d/render.py` | Edge sin ventana (Playwright, ANGLE d3d11), ~15 cuadros/s a 1080p. `<toma.json> <salida.mp4>` → video + `.anclas.json` · `--cuadros t…` JPEG sueltos · `--png` (con `--cuadros`: PNG con alfa) · `--url` para verla en vivo |
| `nucleo/atlas3d/servidor.py` | Sirve `C:\FabricaAnimaciones` al navegador (rutas `/videos/...`, `/nucleo/...`) |
| `nucleo/atlas3d/preparar.py` | `alturas <mapa> <salida>` (relieve desde el color del mapa) · `zona <mapa> u,v [--umbral --eps]` → polígono de la zona (relleno hasta las líneas oscuras de frontera) · `foco` |
| `nucleo/atlas3d/reescalar.py` | Real-ESRGAN x4plus por mosaicos 256 en GPU (RRDBNet escrita ahí: basicsr no importa), mezcla 80/20 con Lanczos. Pesos en `E:\FabricaAnimaciones\modelos_ia\realesrgan\` |
| `nucleo/atlas3d/mosaico.py` | MOSAICO de mapas de zona en su sitio real (UiMapAssignment de wago.tools): `<config.json>` → `mosaico.jpg` + `.json` con `rect_uv` de cada zona y `poligonos` (contorno GrabCut donde la zona manda) para las losas. Así al acercarse se ve el mapa de LA zona, no la pintura del continente |
| `nucleo/atlas3d/adelgazar.py` | `<in.glb> <out.glb> [anims…]`: deja ~20 animaciones de un personaje de wow.export (100 MB → 18-22 MB); sin esto el navegador se queda sin memoria |
| `nucleo/mg_atlas.py` | Capa 2D en PIL, todo `f(img, t, …)` |
| `nucleo/atlas3d/mundo_glb.py` | MAPA REAL del juego: Blender sin ventana + complemento de wow.export arman las casillas OBJ de la pestaña Maps (terreno horneado + WMO + M2 + agua) en UN GLB con texturas WEBP. `blender -b -P nucleo/atlas3d/mundo_glb.py -- <maps/azeroth> <salida.glb> 35_48 36_48 …` (12 casillas de Crestagrana = 132 MB) |

## Escena (JSON de una toma)
Claves de la escena: `de`, `a` (segundos), `sol`, `noche`, `camara` (lista de claves `{t, u, v, dist, incl, giro[, y, fov]}`; sin `y` mira al terreno promediado), `anclas`, `capas`, `ancho`, `alto`.
- **Cámara suave (2-dic v2):** las claves se unen con una curva monótona por parámetro (Fritsch-Carlson): pasa por cada clave SIN frenar y sin pasarse; solo frena al principio y al final de la toma. `"curva": false` vuelve al modo viejo (frena en cada clave).
- Coordenadas `u`, `v` = fracción del mapa (0,0 arriba a la izquierda).
- Cualquier valor animable acepta `[[t, v], …]`.

Capas (`tipo`):
- `mapa`: `textura`, `altura`, `relieve`, `gris`, `segs`.
- `losa`: polígono (de `mosaico.py` o `preparar.py zona`) + `elev`, `sale`, `op`, `gris`; la cara usa la textura del `mapa` → con `tinteK: .03` se ve el MAPA ORIGINAL de la zona (el tinte fuerte de la v1 la tapaba).
- `polvo`: bocanadas + terrones cuando algo sale de la tierra: `poligono` (borde de una losa), `area` [u0,v0,u1,v1] (relieve que crece) o `u, v, radio` (anillo: alguien que aterriza o brota); `n`, `trozos` (0 en anillos chicos: los terrones grandes tapan la cámara), `tam`, `vel`, `sube`, `vida`, `color`, `colorTierra`.
- `flecha`: cinta 3D gruesa con punta que se dibuja en arco (`de`, `a`, `t0`, `dur`, `ancho`, `dy`, `arco`, `curva`, `color`, `borde`, `brillo`, `op`).
- `arboles`, `luces` (faroles por un camino), `ruta` (`t0`, `dur`, `dy`), `niebla`.
- `modelo`:
  - `gltf`, `u/v` o `xyz` + `suelo`, `alto`, `anim`, `giro`, `t0`;
  - `entra="sube"`, `camina` (por la ruta; el modelo mira hacia donde avanza porque los de wow.export miran a +X → `frente` = −90 por defecto), `vuela [amp, vel]` + `fase`;
  - `aro`, `mancha: false`, `t1` (para cambiar de animación: dos capas del mismo modelo con `t0`/`t1`), `vel`;
  - edificios (WMO): `ancho` = lado mayor de la planta, centrado en su planta; `entra="crece"` (rebote, `durEntra`); `hunde`; `tono` (color para el WMO que sale sin texturas, p. ej. big_keep);
  - `brillo`, `fantasma`, `silueta` existen pero **no se usan con personajes** (el usuario: «se ven transparentes / morados / con filtro amarillo»).
- `mundo` (2-dic v4): el mundo REAL del GLB de `mundo_glb.py`. `gltf`, `marco` [x0, x1, z0, z1] = el rectángulo del mapa de papel de la zona en coordenadas del juego (WorldMapArea: Crestagrana `[-1570.83, -3741.67, -8575, -10022.92]` → [Y izq, Y der, X arriba, X abajo]), así u,v del mundo y del papel COINCIDEN y sirven los mismos modelos y cámaras; `relieve` (claves 0-1: crece desde plano, para el paso papel → mundo), `op`, `exag`. La altura del suelo sale de los vértices del terreno (rejilla 512); carga en ~7 s. El papel (`mapa` sin `altura`, con `op`) se desvanece encima mientras el mundo crece.
- Cámara `sobre`: mira a esa altura sobre el suelo EXACTO del punto (un personaje en una cima: el promedio de `sueloSuave` lo deja bajo y la cima tapa la toma).
- `region`: zona teñida pegada al relieve, `opMax`, `elev`.
- `bandera`: `emblema` montana/leon/ojo, `color`.
- `escritorio` (mesa, libro, tintero), `vela`.
- `corte`: montaña extruida con cámaras huecas.
- `luz`: luz puntual animada con halo.

## Capa 2D (`mg_atlas.py`)
- Elementos fijos:
  - `insignia` (arriba a la izquierda) y `capitulos(n, activo, t_cambio)` (sellos de cera I-II-III);
  - `banner` de capítulo.
- Anclados a un punto del 3D: `rotulo(xy, titulo, sub, lado=arriba|abajo|izq, color)`.
- Interfaz del juego, segunda tanda (v2):
  - `mision(titulo, texto, retrato, resaltar=[(frase, t)], boton=("Aceptar", t), objetivo)`: marco de misión con medallón, texto que se escribe, marcador amarillo que barre la frase clave y botón que se pulsa;
  - `carta(icono, nombre, texto, resaltar)`: objeto de misión (ranura + tooltip azul noche) · `vuela(a_xy, b_xy, icono)`: el ícono vuela en arco con estela;
  - `medallon(xy, retrato, nombre, sub, color)`: retrato redondo con anillo y placa de nombre, anclado al 3D (se ve la CARA);
  - `tarjeta_capitulo(numero, titulo, sub)`: pergamino abajo-izquierda con sello · `rastreador_capitulos(nombres, activo, t_cambio)`: guiones arriba-derecha;
  - `rotulo_zona(xy, titulo, etiqueta)`: rótulo + etiqueta roja/morada que se estampa («NO AYUDARÁ», «TOMADO») · `cartel_busca(xy, retrato, nombre, recompensa)`;
- Interfaz del juego (v1):
  - `dialogo` (NPC);
  - `rastreador(objetivos=[(txt, t_entra, t_hecho)])`;
  - `tooltip`.
- Marcas y explicación: `sello` (NEGADA, LO ERA…), `esquematico`, `conector`, `cita`.
- `tablero(cartas=[(retrato, nombre, sub, t_entra, sello, t_sello)])`.
- Acabado: `tiltshift` + `gradacion`.

Fuentes: Cinzel (OFL, en `nucleo/datos/fuentes_atlas/`), FRIZQT y MORPHEUS del juego, que se leen de `E:\FabricaAnimaciones\wowexport\fonts` y **no se versionan**.

## Flujo (copiar `videos/_kit_atlas3d/`)
1. **Voz:** `voz.py` genera frases sueltas con la VOZ DEL CANAL (Crónicas de Warcraft = Remy; `MOTOR="remy_eleven"`: el clon de Remy en ElevenLabs, cuentas 2-3, `eleven_v4_turbo`; Applio con Edge francés sale con acento: «A l'est», «Dragon») y `voz/frases.json` con duración y palabras de Whisper. Con eso los efectos caen en la palabra exacta: `w(i, "palabra")`.
2. **Mapas:**
   - mapas de ZONA de wow.export → `reescalar.py --lado 4096` → `mosaico.py` (8192 px) = el «mapa grande»; el relieve de cada zona = su mapa 4K + `preparar.py alturas`;
   - **empalme mosaico → zona sin corte:** cenital sobre el centro del rectángulo de la zona a distancia d (y = cara de la losa) = cenital de la toma de la zona en (.5, .5) a distancia d / ancho_uv de la zona; fundido de 0,6 s (`tomas.py`: `CENITAL_A`/`CENITAL_B`). Al volver, el relieve se aplana y la cámara sube a la misma cenital;
   - `preparar.py alturas`;
   - `preparar.py zona` por cada losa → `mapas/zonas_*.json`.
3. **Modelos:**
   - exportar con wow.export (build Forever) a GLB con animaciones, en `wx/` (no se versiona); personajes con equipo desde la pestaña Characters (cada exportación PISA `character/<raza>/male/<raza>male_hd.glb`: renombrar al momento a `wx/npc/`), luego `adelgazar.py` → `wx/npc_ok/`;
   - edificios: `world/wmo/azeroth/buildings/…` (Villa del Lago = redridge_*; Ventormenta entera = `stormwind/stormwind.glb`, 170 MB, carga bien);
   - retratos: el mismo modelo en una toma sin mapa con `--cuadros t --png`, cámara de frente (`giro` de cámara 90 con el modelo en 0) y recorte desde arriba → `retratos/`;
   - **el frente de los modelos es +X**: para que mire a una cámara con `giro` g, el modelo va en `giro` g − 90 (± 30 para 3/4);
   - en una tarjeta de personaje se ve la CARA (§R44).
4. **Tomas:** `tomas.py` escribe `tomas/*.json`; `render_todo.sh` las renderiza; revisar con `--cuadros`.
5. **Montaje:**
   - `montaje.py`: `TRAMOS` reparte las tomas en la voz con su transición («empalme» = fundido directo de 0,6 s cuando las cámaras coinciden; «zambullida» = zoom-blur de 0,45 s), `capa2d(img, g, A)` pone la 2D con las anclas; `tomas.py` escribe todo en segundos GLOBALES y `toma()` lo pasa a local;
   - audio: voz + OST oficial con *ducking* + SFX de la biblioteca;
   - `--cuadros t…` para revisar; sin argumentos sale el MASTER.

## Lecciones de la prueba
- v2 (opinión del usuario sobre la v1): personajes transparentes/morados/amarillos = fantasma/brillo → modelos reales con su textura; losas teñidas = no se veía el mapa → `tinteK .03`; cambio de mapa brusco al entrar a la zona → mosaico + empalme; cámara que temblaba con las montañas → objetivo promediado + curva monótona; bandera enterrada → `dy` que la saca de la tierra; «esos efectos sencillos son los que dan la diferencia» → `polvo` en todo lo que sale de la tierra; cada amenaza con SU pieza de interfaz, nunca la misma dos veces seguidas.
- Regiones teñidas: `opMax` ≤ .2 y que se apaguen antes de un acercamiento (de cerca son una sábana de color y sus bordes cruzan la cámara).
- El dato del mapa se comprueba en el mapa del juego antes de la voz: «por el sur» y «gnolls al oeste» estaban mal.
- Las losas van con contornos reales (`zona`), nunca a ojo.
- Con relieve, una losa plana se entierra: usar `region`.
- v3 (opinión del usuario sobre la v2): casas enterradas en la ladera → `aplanar` en la capa de mapa ([[u, v, radio]]: explanada a la altura media del disco, fundida hasta 1.6·radio), una por edificio; el fuerte va DONDE LO DIBUJA EL MAPA DEL JUEGO (Petravista arriba del cerro), aunque haya que aplanar la cima; los orcos caminaban de lado → `camina` resta 90°; dragones en el aire con `Fly`, nunca `Stand`.
- Dos rótulos o sellos juntos: separarlos ≥ 300 px; los rótulos cerca del rastreador van con `lado="izq"`.
- v4 (pedido del usuario: «exportar el mapa completo… fusionarlo con el kit»): Crestagrana REAL en las tomas B y F. Lo que costó: el complemento cuelga TODOS los modelos del nodo `adt_*` (la caja del terreno sale de su geometría sola, sin hijos); rayos contra 70 mil triángulos sin BVH tardaban > 5 min (→ vértices a rejilla); sin `marco` el mundo sale girado 180° respecto al papel; las crestas reales tapan a lo que camina: cámara alta (incl ≥ 65) que los siga, o claros reales (cenital con rejilla u,v: `render/_W/grid*.jpg`); con el mundo real sobran casas, fuerte, torre, árboles y faroles hechos a mano.

## Pendiente para el estilo propio
- SFX reales del juego (pestaña de audio de wow.export).
- Paleta y tipografía propias.
- Más emblemas de bandera.
- Retratos con iluminación de estudio.
- **Dioramas con modelos del juego (pedido del usuario, 2-dic):** de vez en cuando, y solo cuando el guion lo pida, montar una escena con modelos del juego como si fuera una cinemática. Referencia: «Riverglades» de Azeroth Mapped Out (`youtu.be/7flHDUYyEo4`), min 14:17: fogata de noche con lluvia, varios PNJ sentados, ruinas de piedra sobre terreno real y un personaje de espaldas en primer plano. Se mueve poco: fuego, chispas, lluvia y PNJ en pose. Piezas que faltan en el motor: capa de partículas de fuego y chispas, lluvia, luz puntual que parpadea y la fogata M2 del juego.
- **Mapa 3D completo con cámara libre:** HECHO en la v4 (capa `mundo` + `mundo_glb.py`). Falta: textura del terreno más nítida (exportar en «High 8K» si hay disco), agua animada, luces de los faroles reales de noche, y otras zonas (cada una con su `marco` de WorldMapArea).
