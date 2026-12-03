# Kit ATLAS 3D: el mapa del juego se vuelve maqueta (2-dic-2026)

Réplica del lenguaje visual de «Azeroth Mapped Out» (referencias: `youtu.be/IA0yLY5hcW4` y `youtu.be/p1TG7lQpB7s`; el corte lateral del min. 7:40). Es la **base para rediseñar con estilo propio**. Primer canal destino: Crónicas de Warcraft. Prueba: `videos/_kit_atlas3d/` → `salida/kit_atlas3d_MASTER.mp4` (v2 del 2-dic: 80 s, voz del canal, modelos reales del juego).

## REGLA (usuario, 2-dic-2026): vista general = mapa de papel original; 3D solo la zona de la que se habla
Palabras del usuario al ver la vista general de Kalimdor con TODAS las zonas en relieve y cada una con su color: «se ve feo… hay que manejar el mapa ORIGINAL de Kalimdor, el que es como amarillo, de mapa viejo. Y solo cuando hablemos de las zonas importantes pasas al mapa 3D: el mapa de zona con su textura original SOBRE el mapa original». Referencia que aprobó: toma A de `videos/_kit_atlas3d/` (`render/arreglos_2dic/falla4_mesa.jpg`, cuadros 03.40 y 05.00).
- **Base de toda toma general (continente o mundo):** el mapa de PAPEL ORIGINAL del continente (pergamino amarillo del juego), PLANO (`relieve: 0`) y algo apagado (`gris` .25-.3). Nunca todas las zonas levantadas y coloreadas a la vez, nunca el recorte de teselas de zonas como base.
- **Solo sube la zona de la que habla la voz:** `losa` con su polígono, el mapa de zona ORIGINAL como `textura` (en las mismas u,v que la base), `tinteK .03`, canto oscuro; sube en la palabra, se hunde (`elev`→0, `sale`→0, `op`→0) cuando la voz pasa a otra. **Máximo 3 arriba a la vez.**
- **Lo que va encima sube con ella:** banderas, modelos, rutas, anclas y puntas de flecha usan `suelo()`, que ya cuenta las losas levantadas (`pisa: false` en una losa para que no cuente). Un pin que cae en la frontera se mete en su zona (`adentro()` en `tomas.py`).
- **Close-up de una zona** (relieve, ciudades, modelos): toma aparte con el mapa de zona y su `altura` (como la toma B de Crestagrana), no en la vista general.
- **Cómo se hace (copiar `videos/wow_bandas_9dic/atlas/papel/papel.py` + `PAPEL()`/`ZONA()`/`POLZ()`/`adentro()` de `atlas/tomas.py`):**
  1. Pintura del continente de Wowhead (`classicplus/maps/<idioma>/original/<id>.jpg`, mejor en español) → `reescalar.py` ×4.
  2. `papel.py` la alinea con el lienzo del mapa mundial de Wowhead (correlación de máscaras de tierra), borra rótulos de mar y letras del continente (de cerca son gigantes), y arma `<rect>_papel.jpg` en el MISMO rect que el recorte de teselas (así sirven los mismos pines y u,v); entre continentes funde en mar abierto. `<rect>_base.jpg` = el color del papel + el detalle fino del mapa de zonas en la tierra (si no, de cerca es un borrón).
  3. Contorno de cada zona = relleno hasta las líneas de frontera de la pintura original (semilla = un pin de la zona; letras del continente cerradas por su eje), suavizado ×4 → `zonas.json` en coordenadas del lienzo.
  4. En `tomas.py`: `PAPEL(rect)` de base y `ZONA(rect, zona, [(t_sube, t_baja), …], puntos=[…])` por cada zona nombrada (avisa si una bandera queda fuera de su losa). En el mapa del mundo, losa más baja (`elev 1.3, grosor .8`).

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
| `nucleo/atlas3d/mundo_glb.py` | MAPA REAL del juego: Blender sin ventana + complemento de wow.export arman las casillas OBJ de la pestaña Maps (terreno horneado + WMO + M2 + agua) en UN GLB con texturas WEBP. `blender -b -P nucleo/atlas3d/mundo_glb.py -- <maps/azeroth> <salida.glb> 35_48 36_48 …` (12 casillas de Crestagrana ≈ 115 MB; ~11 min). Quita los grupos INTERIORES de cada WMO y sus doodads (`--con-interiores` los deja); el modo de mezcla del juego viaja en el nombre del material (`_B<n>`). `-- --doodads <carpeta> <m1.obj> …` = un GLB por modelo suelto (utilería del escritorio: `videos/_kit_atlas3d/wx/utileria/`) |

## Escena (JSON de una toma)
Claves de la escena: `de`, `a` (segundos), `sol`, `noche`, `camara` (lista de claves `{t, u, v, dist, incl, giro[, y, fov]}`; sin `y` mira al terreno promediado), `anclas`, `capas`, `ancho`, `alto`.
- **Cámara suave (2-dic v2):** las claves se unen con una curva monótona por parámetro (Fritsch-Carlson): pasa por cada clave SIN frenar y sin pasarse; solo frena al principio y al final de la toma. `"curva": false` vuelve al modo viejo (frena en cada clave).
- Coordenadas `u`, `v` = fracción del mapa (0,0 arriba a la izquierda).
- Cualquier valor animable acepta `[[t, v], …]`.

Capas (`tipo`):
- `mapa`: `textura`, `altura`, `relieve`, `gris`, `segs`. Opciones del 2-dic (revisión de wow_bandas_9dic): `suavizar` (px de desenfoque del PNG de altura antes de leerlo: quita grumos y burbujas; 3-6 según el mapa), `aplanar` [[u, v, radio(unidades)[, h]]] (explanadas bajo ciudades y asentamientos), `orla` (fracción, p. ej. .35: el terreno sigue más allá del borde con el mapa en espejo, desaturado y oscurecido, y baja hacia afuera → la cámara nunca ve el vacío), `falda` (color del faldón).
- `losa`: polígono (de `mosaico.py` o `preparar.py zona`) + `elev`, `sale`, `op`, `gris`; la cara usa la textura del `mapa` → con `tinteK: .03` se ve el MAPA ORIGINAL de la zona (el tinte fuerte de la v1 la tapaba). `textura` propia (mismas u,v que el mapa base) = el mapa de zona sobre el papel del continente (REGLA de arriba). Desde el 2-dic una losa levantada es SUELO: lo que está encima sube con ella (`pisa: false` = no cuenta).
- `polvo`: bocanadas + terrones cuando algo sale de la tierra: `poligono` (borde de una losa), `area` [u0,v0,u1,v1] (relieve que crece) o `u, v, radio` (anillo: alguien que aterriza o brota); `n`, `trozos` (0 en anillos chicos: los terrones grandes tapan la cámara), `tam`, `vel`, `sube`, `vida`, `color`, `colorTierra`.
- `flecha`: cinta 3D gruesa con punta que se dibuja en arco (`de`, `a`, `t0`, `dur`, `ancho`, `dy`, `arco`, `curva`, `color`, `borde`, `brillo`, `op`). v2 (2-dic, acabado premium, todo opcional): `oro` (filete, #f2c862), `grosor` (canto, .2·ancho), `largoPunta` (2·ancho, punta de lanza heráldica), `cola` (desvanecido), `destello` (false = sin brillo que recorre), `cada` (s entre destellos, 3.2), `sombra` (false = sin sombra proyectada). Arco limpio (2-dic, por defecto): la altura es la recta entre el suelo de los dos extremos + `dy` + un arco que libra el relieve con `holgura` (.6); ya no copia cada bache. `sigue: true` = pegada al suelo como antes.
- `arboles`, `luces` (faroles por un camino), `ruta` (`t0`, `dur`, `dy`), `niebla`.
- `modelo`:
  - `gltf`, `u/v` o `xyz` + `suelo`, `alto`, `anim`, `giro`, `t0`;
  - `entra="sube"`, `camina` (por la ruta; el modelo mira hacia donde avanza porque los de wow.export miran a +X → `frente` = −90 por defecto), `vuela [amp, vel]` + `fase`;
  - `aro`, `mancha: false`, `t1` (para cambiar de animación: dos capas del mismo modelo con `t0`/`t1`), `vel`;
  - edificios (WMO): `ancho` = lado mayor de la planta, centrado en su planta; `entra="crece"` (rebote, `durEntra`); `hunde`; `tono` (color para el WMO que sale sin texturas, p. ej. big_keep);
  - `adjuntos` (personajes de wow.export: hombreras/arma/escudo/casco salen SIN piel en el origen y se quedaban tirados a los pies → se cuelgan solos de su hueso): `false` = esconderlos, `'tal cual'` = no tocarlos, `{hombroL: [x,y,z], hombroR, mano, manoI, cabeza}` = punto propio en el reposo;
  - `brillo`, `fantasma`, `silueta` existen pero **no se usan con personajes** (el usuario: «se ven transparentes / morados / con filtro amarillo»).
- `mundo` (2-dic v4): el mundo REAL del GLB de `mundo_glb.py`. `gltf`, `marco` [x0, x1, z0, z1] = el rectángulo del mapa de papel de la zona en coordenadas del juego (WorldMapArea: Crestagrana `[-1570.83, -3741.67, -8575, -10022.92]` → [Y izq, Y der, X arriba, X abajo]), así u,v del mundo y del papel COINCIDEN y sirven los mismos modelos y cámaras; `relieve` (claves 0-1: crece desde plano, para el paso papel → mundo), `op`, `exag`. La altura del suelo sale de los vértices del terreno (rejilla 512); carga en ~7 s. El papel (`mapa` sin `altura`, con `op`) se desvanece encima mientras el mundo crece.
- Cámara `sobre`: mira a esa altura sobre el suelo EXACTO del punto (un personaje en una cima: el promedio de `sueloSuave` lo deja bajo y la cima tapa la toma).
- `region`: zona teñida pegada al relieve, `opMax`, `elev`.
- `bandera`: `emblema` montana/leon/ojo, `color`.
- `escritorio` (v2, 2-dic): mesa de madera con normal/rugosidad, `utileria` = lista de `{gltf | tipo: libro|vela|tintero|pluma|copa|botella, u, v, giro, alto | escala, respaldo, sombra}` (sin ella va la de serie: dos pilas de tomos, copa y botella DEL JUEGO + tintero y pluma procedurales), sombra de contacto bajo el mapa y bajo cada pieza, el mapa como papel (`papel` claves 0-1: ondulado y esquinas levantadas; por defecto se aplana antes de la primera losa; `quema` en la capa `mapa` = borde raído y quemado), `vineta` (.55), `polvo` (false = sin motas). Va al final aunque esté primero en `capas`.
- `vela` (v2): `bigcandle` del juego con su llama + halo + PointLight que titila y proyecta sombras; `gltf`, `alto` (5.2·`escala`), `u, v | xyz`, `intensidad`, `op`.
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
- Arreglos 2-dic (hojas antes|después en `videos/_kit_atlas3d/render/arreglos_2dic/falla*.jpg`):
  - Armadura a los pies (Bolvar, orcos): wow.export 0.2.21 exporta hombreras/arma como mallas SIN piel colgadas de la raíz (no escribe el hueso de anclaje) → `colgarAdjuntos` las cuelga de ShoulderL/R, HandR/L y Head por nombre; el punto es estimado (los datos de anclaje del M2 no están en la caché CASC): si una pieza queda mal, `adjuntos: {…}` en la capa.
  - Interior de los edificios (columna negra, casa sin techo): el exportador glTF de Blender 4.2 ya NO saca MASK de `blend_method="CLIP"` → todo salía BLEND y three.js lo dibuja sin escribir profundidad (los muros dejaban ver lo de detrás). `mundo_glb.py` pone un nodo Math ROUND al alfa (= MASK) solo en los modos 1-2, opaco en el 0 (su alfa es máscara de brillo: con recorte abría agujeros), FrontSide salvo follaje/rejas recortadas y el agua; sin DoubleSide por el espejo del marco (three.js invierte las caras solo si el determinante es negativo); además quita los grupos interiores (buscando el nombre de grupo MÁS LARGO: «towerexterior020» es de «towerexterior02», no de «towerexterior»; con el prefijo corto la torre de magos desaparecía).
  - Flechas planas: `capaFlecha` v2 = degradado, bisel, filete de oro, canto con volumen, sombra real, punta de lanza heráldica y un destello que la recorre (aclarar en HSL, no hacia el blanco en lineal: salía pálida).
  - Mesa simple (el usuario: «ni sombras ni nada, modelos muy básicos»): utilería real del juego (doodads M2 → `mundo_glb.py --doodads`), la vela del juego con luz que proyecta sombras, sombras de contacto, madera con relieve, papel ondulado con borde quemado, viñeta y polvo. wow.export no tenía tintero ni pluma exportados: son procedurales; para cambiarlos exportar el M2 (Models → OBJ) y pasarlo a GLB con `--doodads`.

- Revisión de wow_bandas_9dic (2-dic; hojas antes|después en `videos/wow_bandas_9dic/atlas/render/_revision_2dic/`):
  - Relieve con grumos/burbujas y ciudades «derretidas» (Ventormenta): el PNG de altura trae ruido de alta frecuencia → `suavizar` en el mapa + `aplanar` en CADA ciudad o asentamiento que se nombra (radio ~2.5; ciudades grandes 6-9). Llamar `explanada()` antes del MAPA.
  - Flechas que suben y bajan con cada bache: el arco ya no sigue al suelo (ver `flecha`).
  - Vacío café al salir del mapa (vistas generales e incl < 45 cerca del borde): `orla` .35 en todos los mapas + cámaras generales más cerca (dist ≤ 90) y más cenitales (incl 60-74); comprobar con un render rápido con fondo y falda magenta (cuadros con magenta > 0.3 %) antes del render final.
  - Banderas de 2.6 se perdían en vistas generales → alto 4.5-6, y las anclas de rótulo suben con ellas (dy 5.3-6.8).
  - Vista general con todas las zonas en relieve y cada una de su color → el usuario: «se ve feo». Desde entonces: papel original del continente + solo la zona nombrada en losa (REGLA al principio). Las pinturas de Wowhead y las teselas del mapa mundial NO comparten coordenadas: se alinean por máscaras de tierra (score ≥ .7 y comprobar con la superposición). Ojo al tomar «grano» de la propia pintura para tapar un rótulo: un `np.roll` de la imagen entera copió «THE VEILED SEA» encima de «KALIMDOR»; usar un parche de mar limpio.
  - Corte lateral (`capaCorte`): los huecos (`camaras`) NO se pueden tocar, superponer ni salir del contorno de `montana`: la triangulación del ExtrudeGeometry se rompe (tapa una galería, deja celdas sin hueco). Un túnel → sala → nido va como UN solo polígono, no tres.

## Pendiente para el estilo propio
- SFX reales del juego (pestaña de audio de wow.export).
- Paleta y tipografía propias.
- Más emblemas de bandera.
- Retratos con iluminación de estudio.
- **Dioramas con modelos del juego (pedido del usuario, 2-dic):** de vez en cuando, y solo cuando el guion lo pida, montar una escena con modelos del juego como si fuera una cinemática. Referencia: «Riverglades» de Azeroth Mapped Out (`youtu.be/7flHDUYyEo4`), min 14:17: fogata de noche con lluvia, varios PNJ sentados, ruinas de piedra sobre terreno real y un personaje de espaldas en primer plano. Se mueve poco: fuego, chispas, lluvia y PNJ en pose. Piezas que faltan en el motor: capa de partículas de fuego y chispas, lluvia, luz puntual que parpadea y la fogata M2 del juego.
- **Mapa 3D completo con cámara libre:** HECHO en la v4 (capa `mundo` + `mundo_glb.py`). Falta: textura del terreno más nítida (exportar en «High 8K» si hay disco), agua animada, luces de los faroles reales de noche, y otras zonas (cada una con su `marco` de WorldMapArea).
