# Estilo «LÍNEA 3D» — transmisión de lanzamiento en alambre blanco sobre negro

Creado el 13-nov-2026 para `videos/cohete_crs30/` (prueba SIN CANAL para un canal nuevo de cohetería y exploración espacial).
Referencia: las animaciones de trayectoria de las transmisiones de SpaceX: todo es 3D real de líneas blancas, monocromo, con un
HUD de misión (reloj T+, arco de eventos, estado de motores). Nada de colores, nada de texturas, nada plano.

## Kit
- `nucleo/linea3d.py`: `Cam(pos, mira, arriba, fov, cerca, centro=)` (perspectiva real; `centro=(x, y)` coloca el punto mirado
  fuera del centro de pantalla: así se deja sitio para tablas y rótulos sin descentrar el mundo), `L3` (lienzo 2× con
  rellenos negros que ocultan lo de atrás, texto Bahnschrift tipo DIN, `final(t)` = brillo, viñeta y grano), `globo` (rejilla +
  costas mundiales con shapely, cacheadas en `nucleo/datos/costas_mundo_*.npz`, limbo exacto), `Sitio` (lat/lon → marco
  ENU en km; `gran_circulo` para trayectorias por rumbo), `cuerpo_revolucion`, `chorro` (pluma de partículas), `rejilla_suelo`,
  `circulo3d`, `etiqueta3d` (rótulo con guía hacia un punto 3D), `curva_suave` (tablas de trayectoria suavizadas).
- `nucleo/linea3d_cohetes.py`: Falcon 9 por partes en metros (etapa 1 con 9 motores, aletas de rejilla y patas; etapa 2 con MVac;
  Dragon con morro), Estación Espacial, torre, zona de aterrizaje. `Z_S2`, `Z_DRAGON` para piezas sueltas.
- Mundo en KM con el centro de la Tierra en el origen; el cohete en metros × 0,001.
- `nucleo/linea3d_espacio.py` (26-nov-2026, `videos/hera_dart_crater/`): `asteroide(lz, C, R, ejes, rot, sol, forma="huevo"|"trompo",
  semilla, crater=(dir local), aplanar, crater_r, crater_prof, rocas)` (malla de alambre con rocas sueltas, cráter y cara aplanada),
  `rot_ypr`, `caja`, `dart(lz, C, Rm, esc, rosa)` (paneles que se desenrollan con `rosa` 0→1), `hera(lz, C, Rm, esc, alas)`,
  `estrellas`, `eyeccion(lz, P, dir, t, largo, ancho, n, ritmo)` (chorro de material tras un choque). Mundo LOCAL en metros.
  Planos de ese video para copiar: sistema doble con reloj de la órbita, curva de luz (bajadas de brillo antes/después), barras
  de cifra mínima vs real, retroceso tipo cañón, ruta interplanetaria esquemática, antes/ahora del asteroide, anillo de satélites
  geoestacionarios con un asteroide que pasa por dentro (Apophis).

## Cómo se arma un video (copiar de `videos/cohete_crs30/`)
- `escenas.py` dibuja el cuadro entero en función del tiempo global (`cuadro(t)`), con planos (`PLANOS`) encadenados por fundidos
  de 0,3 s; `Mundo(Escena)` solo envuelve `cuadro`. `TRANSICIONES = [("continua", 0.5)] * (n-1)`, `ESTILO_VISUAL = "documental"`.
- **Reloj de misión** anclado a la voz: tabla `RELOJ` (segundo de video ↔ segundo de misión, con `ww(escena, frase, palabra)`);
  `mision(t)` interpola. Todo (posición, motores, etiquetas, HUD) depende del tiempo de MISIÓN, así el reloj T+ y la imagen
  nunca se contradicen. Los tiempos de los eventos, de la fuente oficial (NASA para CRS-30, en el docstring de `guion.py`).
- Trayectorias ESQUEMÁTICAS (forma plausible, sin cifras de altura/velocidad en pantalla); geografía real (costa OSM del Cabo,
  coordenadas OSM de SLC-40 y LZ-1, distancia comprobada).
- `_hoja.py t1 t2 … --out x [-f]` en la carpeta del video: hoja de cuadros 640×360 (~1 s/cuadro). Revisar CADA plano así.
- SFX: `eventos_sfx()` en escenas.py (lista de tiempos anclados a la voz) + `SFX_ELEVEN` en guion.py; `Mundo.preparar` emite
  los eventos de su escena. Música de la biblioteca (`mods_ia_fusion__lyria_1` = sintetizador tipo webcast).

## Errores encontrados y cómo no repetirlos (13-nov-2026)
1. **Cámara que se aleja con el foco moviéndose linealmente** (regreso, aterrizaje, cierre): a media subida el foco ya está lejos
   y la distancia aún es corta → el objeto sale del cuadro o la cámara queda BAJO TIERRA (cuadros negros 64-66 s). Regla: en un
   viaje logarítmico de distancia, el foco se mueve AL RITMO DE LA DISTANCIA: `kf = (dist - d0) / (d1 - d0)`.
2. **Curva suavizada que no llega al destino**: `curva_suave` promedia la tabla y el cohete «aterrizaba» a 10 m de altura y 40 m
   de la plataforma (flotaba). Para el final de una trayectoria que debe tocar un punto exacto, mezclar con un perfil analítico
   (`h = h0·q²`, `q = (t_fin - m)/Δ`).
3. **Objeto que cae desde km de altura con la cámara fija en el suelo**: cuadros vacíos con solo el rótulo. La cámara ACOMPAÑA al
   objeto desde arriba y el suelo (rejilla grande + mapa) sube a su encuentro; el lado del que mira la cámara importa: desde el
   mar hacia tierra se ve la costa detrás; al revés, solo negro.
4. **Foco de la pila mal calculado** (órbita): `p + a·(Z_S2+12)` dejaba la etapa 2 cortada en el borde; centrar en el centro de la
   pila real. Y un error de paréntesis en una mezcla `p + x·(1-k) + y·k` mandó la cámara a 4900 km (cuadros vacíos).
5. **Rótulos**: el ancla de un rótulo que baja con el objeto acaba encima del HUD (MECO); poner el rótulo con `dy` grande hacia
   arriba o del lado contrario a donde se mueve el objeto. Tablas a la derecha → objeto a la izquierda con `Cam(centro=)`.
6. **Capa vista de canto**: un plano (aire denso) con la cámara a su altura es invisible; subir la cámara para verlo como plano.

- **Anclas por prefijo (22-dic, `starship_vuelo16_captura`):** `ww` acierta con la primera palabra que EMPIEZA igual («uno» cayó en «unos segundos» y la cuenta 3-2-1 salió 7 s antes que la voz). Correr `_anclas.py` del video (copiarlo) antes del render: lista cada ancla de plano o sonido que cae en otra palabra; se arregla con el número de aparición `ww(..., "uno", 1)`.
- **Reconstrucción sin vacío (22-dic):** un objeto solo sobre negro da aviso NEGRO en `verificar`: abrir la cámara para que el destino (torre) salga desde el primer cuadro y trazar a rayas el camino que falta.

## Promesas visuales
`videos/cohete_crs30/promesas.md`: 22 frases con su segundo y la hoja `previews/promesas_a/b.jpg`. Todo lo que dice la voz se ve
(9 motores con vista inferior, Max Q con conos de choque y gráfica, MECO, separación, media vuelta con flecha de giro, cae de cola,
capa de aire denso, aterrizaje con patas y polvo, 9 KM en el mapa, SECO, Dragon que se suelta, Estación, 5 vuelos del B1080).

## Video real con capas encima (14-nov-2026, `videos/starship_vuelo15/`, 1.er video de T Menos Cero)
- `comun.real(t, clip, seg, lz, …)`: clip de la retransmisión a pantalla completa, recortado (zoom 1,2 quita el HUD de abajo),
  un poco desaturado, banda negra arriba (tapa rótulos de la retransmisión como «VIEWS BY STARLINK»), marco de esquinas, «VIDEO: SPACEX»,
  «RETRANSMISIÓN · T+…» con el tiempo de misión DEL CLIP (el reloj grande del HUD se oculta en esos planos: así nunca retrocede) y rótulo abajo.
- Sincronía: tabla seg del clip ↔ tiempo de misión (leer el T+ del propio clip en una hoja de cuadros); `np.interp` para cámara lenta en la ignición.
- «VIEWS BY STARLINK» = el video viaja por la red Starlink; NO son cámaras de los satélites.
- Localizar momentos: bajar la retransmisión entera a 360p (≈ 115 MB) y hacer hojas cada N s; luego `--download-sections` a 1080p
  solo de los tramos. No pasar URLs firmadas de googlevideo a ffmpeg (403 y la salida de error repite la URL kilométrica).
- Planos en 3 módulos (`planos1/2/3.py`, cada uno con `PLANOS` y `sfx()`) + `comun.py`: un video de 10 min sin un escenas.py de 3 000 líneas.
- Errores de cámara de esta vez: objetos diminutos en tomas lejanas (acercar a 0,15-0,2 km para la torre), cámara que mira un punto medio
  entre el objeto lejano y el destino (el objeto sale por la orilla: seguir al objeto y abrir solo al final), dos torres alineadas con la cámara (se tapan).

## REGLA: más video real, fotos y pegatinas (el usuario, 14-nov-2026, tras ver `starship_vuelo15`)
«Estuvo bien el video. Lo único que le cambiaría: hubo más escenas donde pudiste haber puesto un video real, como la explosión de la
etapa 1 en el mar, o cuando hablas de que en otras ocasiones sí se ha atrapado.» Para todos los videos de T Menos Cero:
- **Todo suceso real que nombre la voz = su video real en ese segundo** (yt-dlp de la retransmisión oficial o de medios: CNN,
  NASASpaceflight, VideoFromSpace…, con crédito). En `starship_vuelo15` faltaron: la explosión del B22 sobre el golfo (CNN
  `Ob1oxxIPWzk` seg ≈ 186 = T+6:52) y las capturas anteriores del propulsor (vuelos 5, 7, 8…) cuando la voz dice «otras veces sí se atrapó».
  El 3D explica el CÓMO; el video real prueba el QUÉ. Si la voz cuenta algo que pasó, va el video, y el 3D puede ir antes o encima.
- **Fotos y pegatinas como en Tamriel/Warcraft/Runa, adaptadas al kit:** foto real de cada persona, cohete, nave, lugar u objeto
  nombrado (Musk, Shotwell, el B22, la Ship 42, Starbase, Kennedy, la Luna de Artemis…) como pegatina en marco de alambre blanco
  (esquinas del HUD, rótulo condensado, línea guía al objeto 3D), entrando y saliendo animada; fotos del transbordador, Apolo, Saturno V
  cuando se comparan. Comprobadas por identidad (regla global).
- Densidad orientativa: ≥ 1 clip real o foto por minuto además de los planos de retransmisión; nunca más de ~40 s seguidos de 3D puro.
- La lista de PROMESAS se revisa también para esto: cada frase con un suceso real → ¿hay video real? Si no hay, foto; si no hay foto, Flow.

## Explicador con video real en cada suceso (14-nov-2026, `videos/starship_sin_patas/`, 2.º video de T Menos Cero)
- Primer video hecho con la REGLA de arriba: 30 planos de video real (SpaceX, VideoFromSpace, CNN, Space.com) de 12 clips + 8 fotos de
  Commons, alternados con 3D; ninguna racha de 3D pasa de ~30 s. Los clips oficiales cortos de SpaceX («Starship's Fifth/Sixth/Seventh Flight Test»,
  «How Not to Land an Orbital Rocket Booster», recaps de SN10/SN15) traen casi todos los sucesos sin HUD: buscarlos primero en `@SpaceX/videos`.
- Mundo LOCAL en metros (z arriba, `esc=1`, `cerca=0.5`) para explicadores sin geografía: mucho más simple que el marco ENU en km del vuelo 15.
- `comun.foto()` = pegatina de foto en marco de alambre con 4 entradas (barrido, zoom desde un ancla, deslizar, apertura con mira) y `con_foto(plano, …)`
  para pegarla sobre un plano 3D o de video. Cargar las fotos REDUCIDAS (≤ 1 400 px): a resolución completa en float32 el render se quedó sin memoria.
- La fuente Bahnschrift no tiene «≈» ni «→» (salen cajas): escribir «UNOS», «CASI», «>».
- `rp(clip, s0, ta, rot, sub, vel, tfin)` en `planos1.py`: plano de video real con su segundo inicial y tope (`tfin`) para no congelar el último cuadro.
- Render: máx. 2 `VideoCapture` abiertos por proceso (LRU en `frame_clip`) o se queda sin memoria con muchos clips; tras `final`, `blackdetect`
  sobre el MASTER: una lectura lenta del disco E: («Stream timeout» de OpenCV) dejó 3 s NEGROS sin ningún error (se rehízo con `video --rehacer`).
- **Orden de dibujo en las capturas (19-dic-2026, starship_vuelo16; el usuario: «el brazo se ve detrás de la nave»):** el dibujo es de pintor (lo último tapa), así que torre + vehículo en los brazos va en 3 pasos: `S.torre_captura(..., brazos="lejano")` → `S.nave()`/`S.super_heavy()` (su `cuerpo_revolucion` rellena el casco de negro y tapa lo de atrás) → `S.torre_captura(..., torre=False, brazos="cercano")` con los mismos argumentos. «Cercano» = el pivote más próximo a `lz.cam.pos`. Revisarlo en un RECORTE a resolución completa (en la hoja 640×360 no se distingue).
