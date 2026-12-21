# Philly Special in 3D: Why It FOOLED New England — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: snap_theory (Snap Theory, EN) · meta: publicar ~mar 23-dic 15:00 UTC (lunes/martes = semana de playoffs en curso)
- estilo: Kit Atlas NFL 3D (jugada recreada = el clip; CERO metraje de la NFL) + MG del canal (holograma cian/naranja) → canales/formula/snap_theory.md · RGC §C14
- etapa: investigación + kit 3D
- siguiente: guion en inglés con `investigacion.md` → `fab.py nfl_philly_special voz`

## Sesiones
- alias: «el del Philly Special», «el primero de la NFL», «Snap Theory»
- leer al empezar: este ESTADO.md, `investigacion.md`, `canales/formula/snap_theory.md`
- Atlas: sesión vinculada **gavilan-nfl** (kit NFL §12 + toma de prueba + tomas del guion), checkpoints en § «Atlas»

## Decisiones sin el usuario (§R79)
- 20-dic ~18:30 · EL USUARIO cambió la dirección del 3D: jugadores → FICHAS (sin animación de caminar/lanzar), balón real con
  física, globo con la FOTO real del jugador al enfocarlo, pasto tipo «hair» y más partículas/efectos. Se le avisó: fotos de
  agencia NO (reclamo) → Wikimedia Commons con licencia libre (atlas/fotos/, créditos en atlas/fotos/CREDITOS.txt; solo los que
  salgan, por el tope de 5000 de la descripción); rehacer 7 tomas puede mover la subida al 24-dic. El modelo de BlendSwap sale
  de las tomas → quitar crédito de Hikky si no aparece (la estatua br13 es bronce procedural).
- 20-dic 15:20 · Modelos BlendSwap bajados por el usuario desde Chrome (Turnstile): jugador #22654 (CC-BY Hikky, rig Rigify 56
  huesos, sin animaciones) → atlas/modelos/jugador_22654.glb (9 MB, 9 texturas); casco #13688 y uniforme #20659 (CC0, sin rig)
  = utilería. Convertidor atlas/blend_a_glb.py. Crédito CC-BY ya en youtube.json (en y es). Recolor por equipo sin logos → Gavilán.
- 20-dic · Motor 3D = three.js con modo DÍA (≈ 1,5-2 h de GPU para 335 s) y no Blender (Eevee 6-8 h + migrar, Cycles 30-60 h:
  no caben antes del 23-dic). Modelos: el usuario inicia sesión en BlendSwap (#22654 jugador CC-BY Hikky, #20659 uniforme CC0,
  #13688 casco CC0) → .blend a GLB con Blender 4.2; MPFB2 descartado (otra descarga de cientos de MB sin necesidad).
- 20-dic 14:40 · EL USUARIO (viendo previews 3D): «más soleado, de día, sombras, pasto real, render realista con depth of field,
  tipo videojuego bien hecho; modelos de jugador más detallados». Se le avisó que el SB LII fue de NOCHE (17:30 CT, techo ETFE
  translúcido); él lo quiere de día → recreación con sol entrando por el techo. Pasado a Gavilán (HDRI día, PBR CC0, modelos
  CC0/CC-BY con rig, Eevee/Cycles si hace falta). Créditos CC-BY irán en la descripción.
- 20-dic · Tema = Philly Special (el usuario dio luz verde a la recomendación).
- 20-dic · Sin flujo `investigar-video`: canal sin datos propios y tema ya elegido con investigación de fuera (fórmula 20-dic);
  en su lugar UN agente Opus de hechos de la jugada → `investigacion.md`.
- 20-dic · Voz = **Hank – Deep and Engaging Narrator** `6F5Zhi321D3Oq7v1oNT4` (biblioteca pública, americana; ELEGIDA POR EL
  USUARIO entre 5 muestras de `videos/_muestras_voz_nfl_en/`, «opción 3 hank»; antes Claude había puesto Andrew Griffin).
  Alex queda para Mapped in Blocks (cada canal su voz).
- 20-dic · Duración meta 8-10 min; 3D ≥ 50 % (no hay clips permitidos: excepción a §R64/§R69/§R71 como §C22).
- 20-dic · Comentarios: canal sin comentarios de NFL todavía → sin agradecimientos/críticas en este video (§R18 no aplica: nunca inventar).
- 20-dic · Música propia sin reclamos (biblioteca/Lyria), nada de música de NFL Films → lol_worlds_2026 t1/t2, lol_worlds_tl_al t1,
  freno_enojo t2, lol_semana2 t8 (canal nuevo: nada con que repetirse).
- 20-dic · Tarjetas de jugador SIN foto (número de jersey en holograma): las fotos de jugadores son de agencias sin licencia; §R44 no
  aplica porque no hay imagen de persona.
- 20-dic · Whisper: 21 frases aceptadas con CER por frase (Peterson/Kelsey/Jeffrey/cifras), transcripciones leídas una a una.

## Animaciones nuevas (≥ 3, §R48)
- Kit nuevo `nucleo/mg_nfl.py` (nace aquí; hoja `previews/mg_nfl_hoja.jpg`):
  marcador de transmisión con FLIP del puntaje (15→22) · transcripción de banda con onda de audio (Foles/Pederson, Chung, Van Noy) ·
  lecturas de Burton (RUN tachado ×3 → PASS encendido) · genealogía de la jugada sobre una ruta naranja (2011→2018) ·
  ecuación de jerseys del anillo (30 + 88 + 9 = 127) · fichas de la línea (6 de 7, la que falta parpadea);
  además portada de partido, tarjeta de jugador holograma, contador, cintillo, claves, botón y sello.
- 20-dic 19:20 · `carpeta()` (carpeta manila del coach que se abre y DIBUJA la jugada: O, X y ruta naranja con punta) para «Press Taylor kept trick plays in a folder» (412 s) · `suma(total_primero=True)` · `arbol(k, solo_arriba)` al pie del cuadro.

## En curso
- 20-dic 20:10 · ✔ MASTER verificado (sin negros/congelados, Whisper CER 1,2 %, candados OK) y SUBIDO: https://youtu.be/_N2n1XPJt-g private → se publica 23-dic 15:00 UTC. Commit 9d213ac en GitHub. FALTA: miniatura ES en Studio > Idiomas + `yt miniatura_idioma _N2n1XPJt-g`.
- 20-dic 19:45 · ◐ MASTER EN RENDER (turno: video_paralelo --n 4 → final → verificar; log _master.log). Promesas: 47 ✔ / 0 ✘ / 4 dudosos aceptados (globos que entran en fundido #3/#25, «franjas» = marcas del pasto desenfocadas #49). chequeo OK (sin negros/congelados/franjas, voz 100 % inglés, candados OK; OCR = solo rótulos 3D propios). Nuevos MG: tarjeta Graham #55 + sello STRIP-SACK (504,8), carpeta Press Taylor. FALTA: mirar hoja de verificar, citas/sonidos con Whisper, subir private --publicar 23-dic 15:00 UTC, miniaturas por idioma, panel/bitácora, commit.
- 20-dic 19:20 · ◐ TODO el Atlas con FICHAS (9 tomas + 14 B-roll, ✔ revisor; br13 bronce). Medios 127/127 (atlas/llenar_medios.py; HUECOS reajustados: Pederson→br05, strip-sack→br14 a 502,5, br10 (FINAL 41-33) solo tras 507,5, estatua br13 desde 531). Revisión de promesas (subagente): 34 ✔ / 9 ✘ / 8 dudosos → MG arreglados (sello Philly x .25, suma total_primero, 505 dur .8, claves con título grande, carpeta nueva) y a Gavilán T1/T2b/T3a/T4b(→411,9)/T6 (en revisor). Créditos de fotos (11) en youtube.json en/es; crédito Hikky SIGUE (la estatua br13 usa su modelo). FALTA: mp4 de Gavilán → llenar_medios → promesas otra vez → fx hoja → chequeo → MASTER → verificar → subir.
- 20-dic 17:25 · ◐ T1 (0-42,5) LISTA y montada: atlas/render/T1_philly.mp4 (revisor ✔ tras v6/v11/v12), registrada en atlas/tomas/_lista.json. medios/ de scene-001..011 cortados de la T1 con atlas/llenar_medios.py (tomas + B-roll por hueco, sin repetir segundos). Prueba `video --borrador --tramo 0-42.5` = salida/tramo_0_42.mp4, hoja previews/tramo1_hoja.jpg mirada: MG sin choques con el 3D; avance 720p mandado al usuario. Audio cerrado (mezcla −14,2 LUFS). Gavilán: en fila T2/T3 arreglos, pruebas T4/T5/T6 y 12 B-roll de 28 s. FALTA: medios del resto (correr llenar_medios.py al llegar cada toma/B-roll), promesas.md, chequeo, MASTER, verificar, subir.

## Hecho
- 20-dic · video creado (`fab.py nuevo --yt`), voz elegida.

## Falta
- [ ] guion · [ ] voz · [ ] tiempo · [ ] tomas 3D · [ ] MG/efectos · [ ] promesas · [ ] música/SFX · [ ] MASTER · [ ] miniatura EN + idiomas · [ ] subir y programar

## Atlas (Gavilán, Kit NFL §13) — checkpoint
- ◐ en curso 20-dic: kit NFL en `nucleo/atlas3d/nfl/` (nfl.js capas `estadio_nfl` `jugadores_nfl` `holo_nfl`; nfl.py helpers) + gancho `E.modulos` en atlas.js (solo añadido). Demo `videos/_atlas_nfl/`.
- Datos de la jugada: `atlas/investigacion_jugada.md` (NFL Gamebook [F1] + Inquirer [F5] …). Toma de prueba `atlas/tomas/T1_philly.json` (17,5 s: jugada real 0-8 s, rebobinado 8-9,3 s, congelado + giro 9,3-17,5 s).
- 20-dic tarde: T1 REHECHA a 0-42,5 s atada a la voz de la intro (RELOJ escena→jugada: walk 5,9 · snap 11,3 · pase 16,4 · CONGELA 17,4-21,6 con giro alrededor de Foles · atrapa 22,9 · rebobina 26,9 · marcas O/X jugador a jugador 28,4-34,5 · rutas 35-39 · onda naranja 40). chequeo.py ✔ 0 ERROR (acepta capas de `modulos`); repetidos.py trata estadio/jugadores/holo como gramática. Doc `estilo_atlas3d.md` §13 escrito.
- PLAN DE TOMAS (mandado al director): T1 intro 0-42,5 · T6 contexto 79,2-88,4 (wheel a Clement) · T2a 150-197 · T2b 197-235 · T3a 235-288,8 · T3b 288,8-337,5 · T4a 338,05-380 (pizarra holo) · T4b 380,15-409 (Bears-Vikings, RECREACIÓN) · T5 444-468,6 (Brady) = 334,8 s ≈ 54 %.
- HUECOS PARA LOS MG DEL DIRECTOR (aprobado el plan, 20-dic): T1 = barra de marcador abajo-centro (y≈.89) 0,3-11 s → libre el 15 % inferior; sello «PHILLY SPECIAL» arriba (y≈.22) 27-35 s → libre arriba-centro; cintillo «Rebuilt in 3D» abajo-izq. · T2a = tarjetas a la DERECHA (x≈.83, y .15-.62) → acción en centro-izquierda · T2b = el conteo «seven… only six» es NUESTRO; él pone «ILLEGAL?» arriba (y≈.30) y cintillo abajo-izq. · T3a = tarjetas Roberts/Van Noy a la derecha; lecturas RUN/RUN/RUN/PASS a la IZQUIERDA (x≈.24) 297-315 s · T3b = SIN placa de marcador nuestra (él hace el flip 15→22 abajo-centro y «TOUCHDOWN» arriba).
- Pedido extra del director: B-ROLL 12 planos 12-20 s en `atlas/broll/br01_….mp4` (después del gancho y la jugada).
- (viejo) Siguiente: hoja de T1 v2 (`previews/_camara/T1_v2/`) → arreglos (líneas negras colgando del techo en planos bajos: diagnóstico sin haces / sin AO en `videos/_atlas_nfl/render/diag_*`) → revisor aparte (Opus) → render.
- 20-dic noche — LOOK DE DÍA (pedido del usuario vía director: soleado, sombras, pasto real, DOF, jugadores con detalle; el partido real fue de noche → RECREACIÓN): `Toma.estadio(dia=True)` = pasto con normales + 380 mil briznas 3D (fuera de las zonas de anotación), techo ETFE, cielo/entorno PMREM; sol [-56,46,40] fuerte (solK 4.2, relleno .3), DOF 8 px en lo cerrado (focoRango .14). Jugador = GLB `atlas/modelos/jugador_22654.glb` (Hikky, **CC-BY**, crédito en youtube.json) retargeteado sobre el esqueleto procedural; uniforme recoloreado por equipo (PHI #004C54 ×1.55 de albedo, pantalón blanco; NE blanco/navy). Etiquetas = escena HUD pintada DESPUÉS del DOF (`trasRender` en atlas.js, solo añadido). Utilería nueva en nfl.js: capa `utileria_nfl` (marcador LED, balón detallado, confeti).
- Revisor aparte (Opus, sin contexto del director) T1: ✘ v6 (10 puntos) → ✘ v11 (8) → ✘ v12 (1 bloqueo: vista alta 28-33 s dejaba a Clement/Foles fuera) → arreglado en v13 (anclas: rb y .73-.77). Criterio del director 20-dic: solo bloquean errores visibles; lo fino = «pulir».
- **revisión pre-render ✔ T1** (v12 + arreglo del único bloqueo, anclas comprobadas en v13). mp4 → `atlas/render/T1_philly.mp4` (+ `.anclas.json`).
- PULIR SI SOBRA TIEMPO (T1): jersey PHI aún muy oscuro de lejos; NE con costados/rodilleras oscuros; linieros de fondo cortados en el borde izq. 16,4-23,6 s; poste cortado a la derecha 0-1,5 s; mano de stance3 no llega del todo al pasto.
- B-ROLL: `atlas/broll.py` → `atlas/broll/tomas/br01…br12.json` (0 ERROR); hoja `atlas/broll/prev/broll_hoja.jpg`; br01/br04/br10 corregidos (techo, marcador cortado, 41-33 fuera de cuadro). Pederson SIN audífonos (silueta con gorra); sin logos.
- **20-dic, 18:20 — CAMBIO DEL USUARIO (vía director): FICHAS en lugar de jugadores.** `nfl.js` `fichaJugador` (peón de laca, casco liso, aro, número en pecho/espalda y disco arriba, aro de base holo cian/naranja; se desliza con inclinación por aceleración, rebote al frenar, se agacha en el stance y pulsa en el snap, estela) · `patadasPasto` (pasto/tierra en arranques y cortes) · `anillosAtrapada` · `pastoCapas` (16 shells «hair» cerca de la cámara, viento) · `luzYAire` (rayos por el techo, polvo, flare) · `E.bloom` en atlas.js (opt-in, 0 = igual que antes) · globo con FOTO (`atlas/fotos/<apellido>.jpg`, `NFL.FOTOS` en tomas.py; sin foto = número). `c.fichas === false` = muñecos (solo br13 estatua). Todos los mp4 con jugadores (T1, T2a-T3b, T5, T6, br03, br05-07, br14…) se REHACEN con fichas. T4a (servilleta) no lleva jugadores.
- ✔ T1 con fichas (v4, `previews/_camara/T1_fichas_v4/`): revisión pre-render ✔ T1 (revisor aparte) → `atlas/render/T1_philly.mp4` 42,5 s rehecho con fichas.
- ✔ TODAS las tomas con fichas (20-dic 19:01), revisión pre-render ✔ T1, T2a, T2b, T3a, T3b, T4a, T4b, T5, T6 (revisor aparte; T2a/T2b/T3a/T5 tras una ronda ✘): `atlas/render/*.mp4`, `_lista.json` con las 9 (T4a_servilleta nueva, 41,93 s).
- ✔ B-roll con fichas ✔ revisor: br03, br05, br06, br07 (v3), br12, br14. br13 bronce. ✔ br01/02/04/08-11 (sin jugadores) rehechos con el pasto/luz/bloom nuevos (mismo nombre, 28 s).
- ✔ Arreglos de PROMESAS (revisor de Tlacuache, 20-dic 19:22; ✔ revisor aparte): T6 jugada retrasada 1,75 s (balón en el aire en «fifty-five yards»), T2b conteo 1-6 termina en «six» + globo Jeffery y línea al juez a rayas, T4b alargada a 31,73 s (hasta 411,9, cola sin globos), T1 aro Foles 5,9 + aros del snap, T3a aros del snap + globo Burton 269,8. br12 con carpeta: NO (pieza nueva).
- Fotos que SÍ salen en globos (créditos): Foles, Clement, Burton, Ertz, T. Smith, L. Johnson, Chung, Brady, Amendola, Barkley, Jeffery (2019). White = su 28 (foto con logo), Meredith = su 81.
- Cambios de esta ronda: un solo globo con foto a la vez (el último que nombra la voz); sin destello de atrapada cuando el balón se cae (T5); rayos de luz más suaves; laca menos espejo; entrenadores = ficha con gorra y colores del equipo; `cuota.py` reconoce `snap_theory` (§C14: 3D ≥ 50 %, sin techo) — antes frenaba con «> 30 %».

### Decisiones sin el usuario (§R79)
- Balón entre hashes (z = 0): ninguna fuente da el hash. PHI ataca la zona AZUL MARINO (lado Patriots); sin fuente de cuál era.
- Defensa NE: los 11 = titulares de [F1] (4 DL, Van Noy #53, Roberts #52, Gilmore #24, Rowe #25, Chung #23, McCourty #32, Harmon #30); frente y cobertura por dirección. Con fuente: Van Noy llega tarde a Foles, Roberts sigue a Clement.
- Linieros PHI = titulares de [F1] (Vaitai, Wisniewski, Kelce, Brooks, Johnson); nadie los nombra en esta jugada.
- Cascos SIN alas (PHI) y SIN «Flying Elvis» (NE): candado de logos (§C14). Números/ribetes de jersey sin fuente: PHI números blancos con filete negro; NE números azul marino con filete rojo.
- Casco de PHI SIN alas aunque investigacion.md las cite: las alas son diseño registrado del club (§C14: sin logos). Verde medianoche liso metálico.
- T4b (Bears-Vikings 2017, «Oompa Loompa»): con fuente (NBC Sports Phila. 9-feb-2018, SI/MMQB) Langford en movimiento, Meredith reversa y pase, Barkley solo, Jeffery señuelo; 1:52 del 2.º C, 3.ª y gol en la 2, 17-0. SIN fuente y decidido aquí: alineación exacta de Barkley, lado y punto de la atrapada, números (Barkley 12, Langford 33, Meredith 81, Jeffery 17, Thompson 14) y uniformes genéricos (CHI blanco/pantalón navy, MIN morado/pantalón blanco), sin escudos.
- T5 (Brady, 3.ª y 5 en la 35 de PHI): NE ataca hacia −x; punto de la atrapada fallida (LOS−14, z 15,5) y la cadena White→Amendola→Brady por dirección; el balón cae y rebota (segmento `cae`). T6 (wheel de Clement, 1.º C): LOS PHI 37 → NE 8 con Richards #37 detrás; lado derecho sin fuente.
- T4a: servilleta dibujada a mano (DETROIT '11 / CLEMSON '12 / MONEY 5 / FOLES) = RECREACIÓN del origen contado por la voz, sin pizarra real.
- Tomas nuevas en `atlas/tomas2.py` (T6_wheel, T4a_servilleta, T4b_bears, T5_brady; 0 ERROR). Revisión: T2a/T2b/T3a/T3b ✘ (un bloqueo cada una: Johnson tapado, línea bajo el sello, estatura al revés por perspectiva, Burton bajo la tarjeta) → cámaras corregidas, anclas OK; re-revisión en curso.
- B-ROLL a 28 s por plano (pedido de Tlacuache: huecos suman ~281 s): cámaras de grúa/órbita/dolly largo; mp4 en `atlas/broll/brNN_*.mp4`.
- FICHAS (20-dic, pedido del usuario vía Tlacuache): colores de ficha sin fuente oficial de tono = PHI verde medianoche #003c44 / aro blanco; NE blanco / aro navy #0b2347; CHI navy / aro naranja; MIN morado / aro oro; árbitro negro / aro blanco. Entrenadores = ficha del equipo con visera. br13 (estatua) sigue en BRONCE. Fotos de los globos = `atlas/fotos/` (Wikimedia, bajadas por Tlacuache); Meredith sin foto → círculo con su 81.
- Globos: si dos jugadores se nombran casi a la vez, solo el ÚLTIMO lleva globo con foto (dos globos grandes se tapaban en T2a 22 s y 42 s).
