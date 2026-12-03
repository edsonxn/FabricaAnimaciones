# _atlas_yermo — DEMO del Kit Atlas 3D en Radio Yermo (Fallout · Pip-Boy)

**Qué es:** prueba de ~2:15 para que el usuario decida si el Kit Atlas 3D entra a Radio Yermo. **NO se sube a YouTube ni se
registra como video del canal.** Pedido por la sesión principal el 2-dic-2026 (la versión de Tamriel va aparte en
`videos/_atlas_tamriel/`).
**Tema:** «Fallout 3 nació de un mapa» (Emil Pagliarulo vio el Monumento a Jefferson junto a la Cuenca Tidal → el juego trata
del agua → Proyecto Pureza, Liberty Prime, Elder Lyons y el agua gratis, Bigsley la vende; Deacon la extraña en FO4).
**Voz:** el Locutor = Profeta (ElevenLabs `eleven_v4_turbo`) + filtro de radio modo B (sintonía antes del saludo y de la
despedida). **Música:** OST oficial de FO3. **Entrega:** `salida/atlas_yermo_PRUEBA.mp4` (1080p).

## En curso
- [x] Voz: 15 frases (`voz.py` → `voz/fNN.wav` + `voz/frases.json` con Whisper large-v3).
- [x] Línea de tiempo global (`linea.py`, 135,53 s).
- [x] Papel Pip-Boy y diorama (`mapas/pipboy.py` → `mapas/yc_pip.jpg`, `mapas/formas.json`, `mapas/dio/`).
- [x] 7 tomas 3D (`atlas/tomas.py` → `atlas/tomas/*.json`) renderizadas en `atlas/render/` (4,5 min en total).
- [x] Montaje (`montaje.py`): interfaz del Pip-Boy anclada, acabado CRT, mezcla (−15,1 LUFS).
- [x] MASTER `salida/atlas_yermo_PRUEBA.mp4` (1080p, 2:15,5, montaje ~15 min) + hoja de cuadros cada 3 s revisada; enviado por Rayo (WiFi) y SendUserFile (copia `salida/atlas_yermo_PRUEBA_liviano.mp4`, 720p, 26 MB).
- **Espera la decisión del usuario:** ¿entra el Kit Atlas 3D a Radio Yermo? (comparar con `videos/_atlas_tamriel/`).

## Cómo se rehace
```
python videos/_atlas_yermo/atlas/tomas.py                 # JSON de las 7 tomas
python videos/_atlas_yermo/_turno.py "python nucleo/atlas3d/render.py videos/_atlas_yermo/atlas/tomas/<t>.json videos/_atlas_yermo/atlas/render/<t>.mp4"
python videos/_atlas_yermo/montaje.py [--audio] [--cuadros 12.5 30 ...]
```
`_turno.py` espera a que no corra otro render ni voz (render.py, `fab.py … video/final/voz`, reescalar, whisper) y nunca mata nada.

## Formas 3D (para no repetirlas, §R51)
| Toma | Ventana (s) | Forma |
|---|---|---|
| papel_intro | 0 → 26,1 | papel inclinado → cenital con mira (★ «visto desde arriba») → losa cian de la Cuenca con glow; Jefferson con sello |
| potomac | 25,3 → 47,1 | recorrido lateral siguiendo el cauce, ruta-esquema discontinua, polvo en el cauce (★ «cauce seco»), charcos con trébol; losa ácida «encerrada» |
| diorama_pureza | 46,3 → 57,8 | **papel → diorama → papel**: maqueta de terminal (manzanas extruidas) sube en la cuenca, columna de luz del purificador, vuelve al papel |
| prime | 57,0 → 78,8 | región roja del Enclave, haz de la Ciudadela, ruta de Prime por el puente con huellas (★ «aplastando»), 3 novas naranjas (★ «tira piedras») |
| limpia | 78,0 → 92,6 | destello cian, pozo de agua limpia, arbustos que crecen en la orilla (★ «reverdecieron»), río ácido pasando el puente |
| reparto | 91,8 → 108,7 | flechas cian a 6 asentamientos (gratis) y ámbar encima (★ «vendiéndola») |
| boston | 107,9 → 135,5 | flecha que sale del mapa al NE (Boston), vuelta a cenital del mapa entero para el cierre |

## Animaciones nuevas (R48; todas en `montaje.py`, candidatas a `mg_fo`)
1. **Marcador del mapa del Pip-Boy anclado** (escuadras que se cierran, rombo, línea y rótulo con caja; sub con su tiempo).
2. **Mira de VISTA CENITAL** (escuadras grandes, regla, brújula N▲ dibujada).
3. **Liberty Prime colgado de la grúa** (cable y gancho; lo bajan sobre la Ciudadela) y **Prime caminando la ruta anclada** con bote por paso.
4. **Mininuke que vuela en arco** desde Prime hasta el punto de la explosión, girando.
5. **Barra de vida del Enclave** (V.A.T.S.) que cae con cada bomba y llega a 0 en el monumento.
6. **Sello de goma** doble (GRATIS cian → SE VENDE ámbar) que cae con rebote.
7. **Marco fijo del Pip-Boy** (pestañas con la elegida en escuadra, zona y año que rueda 2277 → 2287) con banda oscura degradada.
8. **Botón SUSCRIBIRSE del Pip-Boy** con cursor ▶ parpadeante que se pulsa.
9. **Acabado CRT de montaje**: brillo de fósforo, viñeta, barrido, encendido/apagado de pantalla e interferencia en cortes.

## Improvisaciones (★) nacidas de la frase
«visto desde arriba» → cenital + mira · «cauce seco» → polvo en el cauce · «colgado de una grúa» → Prime del cable ·
«aplastando» → huellas cada 0,45 s + barra del Enclave · «como quien tira piedras» → mininukes en arco y novas ·
«reverdecieron» → arbustos en la orilla · «vendiéndola» → flechas ámbar sobre las cian + sello · «Diez años después, en
Boston» → flecha fuera del mapa y año que rueda · «bebe de la cuenca, no del río» → BEBE DE AQUÍ / DE AQUÍ NO.

## Fuentes
- Mapa: mapa local del Yermo Capital de Fallout 3 (detalle y enlaces en `mapas/_fuentes.txt`).
- Origen del mapa: entrevista a Emil Pagliarulo (Edge); cita de Deacon (Fallout 4) comprobada en
  `videos/fo_yermo_capital/_investigacion.md`.
- Imágenes: Nukapedia (API `pageimages`; James, Catherine, Mirelurk) y pegatinas de `videos/fo_yermo_capital/pegatinas/`.

## Lecciones (subidas a `docs/estilo_atlas3d.md` §9)
- Mapa gris teñido con la rampa de mg_fo = Pip-Boy original sin repintar; `orla: 0` (la orla espejo sale gris).
- `preparar.py` no hace diorama de mapas grises → `mapas/pipboy.py` con el mismo contrato de archivos.
- Líneas rectas brillantes del mapa = costuras de teselas, no calles: la ruta de Prime va como esquema.
- Marcador anclado a un punto que la cámara deja atrás se sale de cuadro: anclar al que sigue visible.
- Bahnschrift no trae ▲/▶; avisos del HUD sin caja necesitan sombra difusa sobre el mapa claro.

## Sesiones
- 2-dic-2026 (sesión lateral de la principal): todo, de la voz al MASTER.
