# Kit ATLAS 3D: el mapa del juego se vuelve maqueta (2-dic-2026)

Réplica del lenguaje visual de «Azeroth Mapped Out» (referencias: `youtu.be/IA0yLY5hcW4` y `youtu.be/p1TG7lQpB7s`; el corte lateral del min. 7:40). Es la **base para rediseñar con estilo propio**. Primer canal destino: Crónicas de Warcraft. Prueba de 89 s: `videos/_kit_atlas3d/` → `salida/kit_atlas3d_MASTER.mp4`.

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
| `nucleo/mg_atlas.py` | Capa 2D en PIL, todo `f(img, t, …)` |

## Escena (JSON de una toma)
Claves de la escena: `de`, `a` (segundos), `sol`, `noche`, `camara` (lista de claves `{t, u, v, dist, incl, giro[, y]}`; sin `y` mira al terreno), `anclas`, `capas`, `ancho`, `alto`.
- Coordenadas `u`, `v` = fracción del mapa (0,0 arriba a la izquierda).
- Cualquier valor animable acepta `[[t, v], …]`.

Capas (`tipo`):
- `mapa`: `textura`, `altura`, `relieve`, `gris`, `segs`.
- `losa`: polígono de `preparar.py zona` + elevación.
- `arboles`, `luces` (faroles por un camino), `ruta` (`t0`, `dur`, `dy`), `niebla`.
- `modelo`:
  - `gltf`, `u/v` o `xyz` + `suelo`, `alto`, `anim`, `giro`, `t0`;
  - `entra="sube"`, `camina` (por la ruta), `vuela [amp, vel]` + `fase`;
  - `aro`, `brillo`/`brilloK`, `fantasma` (color), `silueta`, `mancha: false`.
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
- Interfaz del juego:
  - `dialogo` (NPC);
  - `rastreador(objetivos=[(txt, t_entra, t_hecho)])`;
  - `tooltip`.
- Marcas y explicación: `sello` (NEGADA, LO ERA…), `esquematico`, `conector`, `cita`.
- `tablero(cartas=[(retrato, nombre, sub, t_entra, sello, t_sello)])`.
- Acabado: `tiltshift` + `gradacion`.

Fuentes: Cinzel (OFL, en `nucleo/datos/fuentes_atlas/`), FRIZQT y MORPHEUS del juego, que se leen de `E:\FabricaAnimaciones\wowexport\fonts` y **no se versionan**.

## Flujo (copiar `videos/_kit_atlas3d/`)
1. **Voz:** `voz.py` genera frases sueltas (Johnny, `eleven_v4_turbo`) y `voz/frases.json` con duración y palabras de Whisper. Con eso los efectos caen en la palabra exacta: `w(i, "palabra")`.
2. **Mapas:**
   - mapa del continente/zona de wow.export → `reescalar.py` a 4K;
   - `preparar.py alturas`;
   - `preparar.py zona` por cada losa → `mapas/zonas_*.json`.
3. **Modelos:**
   - exportar con wow.export (build Forever) a GLB con animaciones, en `wx/` (no se versiona);
   - **el frente de los modelos es +X**: `giro -60` los deja de 3/4 mirando a cámara;
   - en una tarjeta de personaje se ve la CARA (§R44).
4. **Tomas:** `tomas.py` escribe `tomas/*.json`; `render_todo.sh` las renderiza; revisar con `--cuadros`.
5. **Montaje:**
   - `montaje.py`: `TRAMOS` reparte las tomas en la voz, `capa2d(img, g, A)` pone la 2D con las anclas, zoom-blur de 0,45 s entre tramos;
   - audio: voz + OST oficial con *ducking* + SFX de la biblioteca;
   - `--cuadros t…` para revisar; sin argumentos sale el MASTER.

## Lecciones de la prueba
- El dato del mapa se comprueba en el mapa del juego antes de la voz: «por el sur» y «gnolls al oeste» estaban mal.
- Las losas van con contornos reales (`zona`), nunca a ojo.
- Con relieve, una losa plana se entierra: usar `region`.
- Dos rótulos o sellos juntos: separarlos ≥ 300 px; los rótulos cerca del rastreador van con `lado="izq"`.

## Pendiente para el estilo propio
- SFX reales del juego (pestaña de audio de wow.export).
- Paleta y tipografía propias.
- Más emblemas de bandera.
- Retratos con iluminación de estudio.
