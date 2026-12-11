# 15 ENEMIGOS ocultos de New Vegas que casi nadie vio — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: radio_yermo (7.º largo) · meta: dom 13-dic-2026 12:00 CDMX (2026-12-13T18:00Z; 72 h tras fo_commonwealth_despues 10-dic 18:01Z → usar 18:02Z)
- estilo: secuencia_yt + Kit Atlas 3D Pip-Boy (mapa ORIGINAL del Mojave, ≤ 30 % y solo al inicio) + clips reales de New Vegas (yt-dlp) · kit `nucleo/mg_fo.py` · voz el Profeta + filtro radio modo B · OST oficial de New Vegas → docs: docs/estilo_secuencia_yt.md · docs/estilo_atlas3d.md §9
- etapa: guion ✔ (100 frases, 2 245 palabras) → voz
- siguiente: `fab.py fo_nv_enemigos voz` → seleccionar/tiempo (fila) → clips; antes era: con investigacion.md → guion.py (forma de `videos/fo_enemigos_ocultos/guion.py`, Atlas como `videos/fo_mojave_despues/`) → «## Tomas Atlas (pedido)» → `fab.py fo_nv_enemigos voz`

## Sesiones (UNA sesión directo al MASTER, regla 5-nov) — «continúa el video fo_nv_enemigos»
- alias: «enemigos ocultos de new vegas», «nv enemigos», «radio yermo enemigos»
- leer al empezar: este ESTADO.md · `canales/formula/radio_yermo.md` § «FÓRMULA VIGENTE — 8-dic» (tema 2) · plantillas `videos/fo_enemigos_ocultos/` (lista) y `videos/fo_mojave_despues/` (Atlas + Mojave)
- sesión vinculada: «Atlas Pip-Boy: fo_nv_enemigos» (local_20af0a2b…) hace SOLO las tomas Atlas → `atlas/render/T<n>.mp4` + § «## Atlas».
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | investigación → guion → voz → clips/pegatinas → Atlas → efectos → MASTER → subir | ◐ investigación | el usuario (10-dic): «Arranca el de Radio Yermo: 15 ENEMIGOS ocultos de New Vegas» |

- ⚠ 11-dic: §R70: `yt subir` exige youtube.json → "idiomas" → "en" con título, descripción y miniatura (archivo hecho); tras subir, miniatura EN en Studio > Idiomas y `python fab.py yt miniatura_idioma <id>`.
## Decisiones del episodio
- tema y título: el usuario (10-dic), tema 2 de la FÓRMULA 8-dic · «15 ENEMIGOS ocultos de New Vegas que casi nadie vio» (51 car.)
- duración: ~15 min (el de Fallout 15:23 dio 48,9 % visto) · 15 puestos + reservas · solo New Vegas + sus DLC; NO repetir los 6 de NV de fo_enemigos_ocultos
- MONETIZACIÓN: el usuario mandó la solicitud del YPP el 10-dic → en revisión. Este video: nada de clips con cara/voz/marca de otro creador, narración y MG propios encima de todo clip; `"monetizado"` sigue en false hasta la respuesta (anotado en canales/radio_yermo.json → monetizacion).
- comentarios que encajan: @mekatemeoperoteamo (Fantasma de Ella, yao guai en llamas), @belmont4559 (nido de mutascorpio gigante), @joeljosuelopezchanaga7047 («los mutascorpios albinos no son raros» → crítica con datos); comprobar ≤ 10 días y ✗ con `yt comentarios`.

## En curso (checkpoint)
- 10-dic: `nuevo` hecho · investigación en marcha (subagente) · sesión Atlas abierta.
- 10-dic: guion ✔ (yt repetidos OK) · pedido Atlas escrito y avisado · voz 100 frases (2 784 créditos, saldo ≈ 12 218) · 49 pegatinas ✔ hoja mirada (e8_amigo era una carta de Magic y e7_corvega el logo → cambiadas) · EN MARCHA: seleccionar+idioma+tiempo (fila), OST NV (_bajar_ost.py), subagente de tramos de clips → `_fuentes_clips.json`.
- 10-dic 22:30: ◐ voz ✔ 100/100 (998,75 s) · beats ✔ · anclas ✔ (3 que caían en otro puesto corregidas: excarvador, bláster, puesto 1) · bláster repetido → MG nueva «arsenal capitán» · música OST ✔ (p10: doctor_is_in solo 30 s + out_of_business 165; knock_on_my_cazador con canto, fuera) · `_clips.py`: fuentes sin voz (FroBro y 2 en árabe fuera), Searchlight = KfKwG6aiHYc@1692 (PK_BQ solo 480p), ventanas U13 del Atlas fijas, cortes sin repetir (< 7 s) · _LUGARES ✔ · fx --seco ✔ (117 FX) · 1.ª bajada: 7 fallos de ffmpeg → 2.ª bajada EN FILA (`_bajar2.log`) · Atlas T1-T6 ✔ renderizadas (127 s = 13 %), re-render T3 + HUD T2 en fila · miniatura: `prompt_miniatura.md` ✔ (ES+EN).
- 10-dic 19:25: ◐ OST NV ✔ (19 pistas, `armar_musica_ost.py` listo sin correr) · 9 tarjetas de comentarios ✔ (Antoine censurado «p*ta») · efectos.py ✔ (106 FX, 23 sonidos; anclas SIN validar: falta timeline.json) · 4 MG nuevas en mg_fo.py ✔ · `_clips.py` y `_promesas.py` escritos (corren tras `tiempo`) · idioma: p13_2/p3_1/p7_5 reescritas (p7_5 dos veces: «Como tu razón, que sí la tienes…»; +120 créditos, saldo ≈ 10 671) · 16 frases con CER/cola altos = nombres/números que Whisper escribe distinto → CER/TAIL_MAX_POR_FRASE en guion.py · EN FILA: seleccionar+idioma+tiempo (`_sel.log`).
- 10-dic ~13:50: APAGÓN de la PC (reinició 14:09); investigacion.md no se había escrito → subagente REANUDADO desde su historial 14:1x. Base del Atlas ✔ (§ Atlas).

- **11-dic 10:10 ◐** Revisión de hojas de clips (subagente) → ~45 beats corregidos en `_clips.py` § REVISION (Royez/Gaius, ROUS, reina, Ironbelly, arnés, abuelas, platillo…; 0 cortes repetidos < 7 s); 64 rebajados; 8 con 403 → `_cortar_mano.py` (video completo en `_full/` + ffmpeg). 050 tenía HUD de mod (OCR) → TaA4G@34. Gnomo sin clip → pegatina grande en p13_5. Revisión de fx (subagente, 17 puntos) aplicada: Ulises = retrato real (antes una sala vacía), Sierra recortada, nave Zeta, cazador 11,6 s, ramas con 3 marcas, escala roedor 3 s, contador reinas → nota, ficha geco 25/385/115, av/ob a la derecha, letras de brújula/tamaños/ramas más grandes en `mg_fo.py`, ABADDON. Falta: medios nuevos mirados → chequeo + fx hoja + promesas con hoja → MASTER.

- **11-dic 11:35 ◐** 2.ª y 3.ª revisión de clips aplicadas (23 + 9 cortes a mano, 0 repetidos) · chequeo limpio (Atlas 13 %, sin negros, candados OK) · promesas miradas: `_BIEN`/`_VISTO_FILA`/`VISTO_ESC` llenos (frenesí y copias del oso = dudosas aceptadas, sin clip en las fuentes) · camafeos Royez (intro) y Supervisora (`e14_supervisora_cara`) · youtube.json ✔ (`_youtube.py`, idiomas.en) · miniatura ES/EN ✔ (Flow, Nano Banana 3, 0 puntos) · RENDER en la fila (`_master.log`, luego `_master2.log` = fx + rehacer 92-98 + final + verificar). Falta: citas Whisper + citas_audio.mp3 → avisar → yt subir --publicar 2026-12-13T18:02:00Z → miniatura EN en Studio.
- **11-dic 12:05 ✔ CERRADO:** MASTER 16:39 (`verificar`: CER 0,43 %, candados OK; 3 «barras» = mira telescópica y bordes de cueva, falsos positivos) → SUBIDO **bFfLK_NG_7o**, privado, programado dom 13-dic 12:02 CDMX (2026-12-13T18:02Z) · .srt · título/descripción EN · miniatura EN en Studio > Idiomas ✔ (`yt miniatura_idioma` hecho) · pantalla final ✔ (video «mejor opción», Suscribirse, canal Crónicas de Tamriel «¿Lo tuyo es Skyrim? Pasa aquí») · sin citas de audio (la voz no manda escuchar nada) · monetización del canal en revisión: nada de Anuncios hasta que la aprueben.
- Lecciones: (1) `--download-sections` da 403 (reto «n» de deno) → `_cortar_mano.py` baja completo ≥ 720p y corta con ffmpeg; si falla, reintentar. (2) Medir la duración de la fuente antes de fijar `desde` (OTWHA dura 1025 s; 1030/1045 dieron clips vacíos). (3) Pegatina de cuerpo entero (300x700) en `pv` deja la cara diminuta → recorte de cara + `cam`.
## Animaciones nuevas (§R48, ≥ 3)
- `F.tamanos` (escala del Yermo: siluetas recortadas a escala con etiqueta; geco ×2, reina vs Corvega) · `F.interruptor` (casilla de rasgo YERMO SALVAJE que enciende/apaga y cambia la lista: ratas, alienígenas↔YCS) · `F.brujula` (brújula del Pip-Boy con marcadores conocidos y el «?» sin marcador: la madriguera) · `F.ramas` (árbol de decisión de Ulises: misiles → RNC/Legión/ninguno con foto del jefe). En nucleo/mg_fo.py, prueba en previews/prueba_mg.jpg.

- ⚠ 10-dic (regla nueva §R69, del usuario): cada enemigo muestra EN PANTALLA al enemigo que se narra, aunque el clip sea feo: en `busquedas.json` cada beat del ítem lleva `{"url","desde"}` de un video donde SE VE (no paseos genéricos del Mojave); revisar beat por beat en `medios`.
## Falta
- [x] investigación · [x] guion · [◐] voz (selección) · [◐] clips (`_fuentes_clips.json`; falta `_clips.py`+bajar) · [x] pegatinas · [◐] Atlas · [x] MG nuevos · [◐] OST (bajado)/mezcla · [ ] render · [ ] miniatura Flow · [ ] subida

## Lecciones de este video (solo lo no obvio)

## Tomas Atlas (pedido) — hilo director, 10-dic (guion.py cerrado: 18 escenas, 100 frases, 2 245 palabras ≈ 16 min)
Cuota §R64: total ≈ 100-120 s (≤ 12 % del video), 5 tomas en el primer 35 % y una corta (T6) a mitad; NADA después del puesto 7.
Cada toma arranca en el pergamino/Pip-Boy del Mojave y vuelve al mapa sin corte; la ventana exacta la da `timeline.json` tras `tiempo`.
| toma | frases (id: ancla de la voz) | qué se ve | lugar (marcador Pip-Boy / coordenadas en investigacion.md) |
|---|---|---|---|
| T1 GANCHO | intro_1..intro_3: «En New Vegas hay un coronel…» → «…no todo lo que ves de ese oso es real.» | 3 golpes en el mapa: (1) Long 15 (fuera del mapa, al sur-oeste: flecha/borde + losa con Royez), (2) colina al norte de la granja Horowitz = platillo estrellado + 3 alienígenas, (3) Zion (borde noreste, mapa DLC) = oso en llamas | Long 15 / Mercenary camp (sin marcador, N de Horowitz farm) / Zion Canyon |
| T2 | p15_1..p15_2: «En Guardian Peak, junto al lago Mead…» → «…setenta de daño por golpe.» | cámara al lago Mead, sube la losa de Guardian Peak, cueva con nidos de huevos | Camp Guardian caves (Guardian Peak) |
| T3 | p14_1..p14_2: «El Refugio treinta y cuatro…» → «…mezcla de resplandeciente y segador.» | losa del Refugio 34 con glow verde de radiación, despacho y 2 torretas | Vault 34 (SO de Nellis AFB) |
| T4 | p13_1: «Al sur del mapa, cerca de la mina Searchlight East…» | sur del mapa, Fire Root Cavern + geco de fuego | Fire Root Cavern (SE de Searchlight East gold mine) |
| T5 | p11_1..p11_2 (hasta «…criatura más grande de todo el Mojave.») | junto a la Franja: granja en ruinas → hormiguero, la reina debajo (corte en la losa NO: sube la losa) | Ant mound (S de Camp McCarran, NO de REPCONN HQ) |
| T6 corta | p7_1: «Al sur de la parada de Nipton Road… Ni marcador, ni nombre.» | el lugar SIN marcador: zoom a un punto vacío del Pip-Boy, aparece el agujero (el chiste es que no hay ícono) | Scorpion burrow (S de Nipton Road pit stop, cerca de Crescent Canyon west) |

## Atlas (sesión vinculada «Atlas Pip-Boy: fo_nv_enemigos»; solo escribe esta sección)
- 10-dic 13:45 · base LISTA: `mapas/mojave_pip.jpg` (+ `_6k`, `_original`, `lugares.json` 191 marcadores, hoja mirada; `mapas/_fuentes.txt`) · DLC originales de la wiki en `atlas/dlc/` (Sierra Madre, Zion, Divisoria, Big MT + marcadores; hoja `_ver_dlc_640.jpg` mirada; a 4K y teñidos solo si el guion los pide) · andamiaje `atlas/tomas.py` (ayudantes + contrato del HUD) y `atlas/hud.py` (marco fijo del Pip-Boy de NV).
- 10-dic 14:15 · tras el apagón de 13:50: base revisada INTACTA (mapas, DLC, JSON, tomas.py corre); no corría nada pesado del Atlas.
- Espera: § «## Tomas Atlas (pedido)» del hilo director → toma del gancho → visto bueno por la tele → las demás.
- 10-dic ◐ T1 GANCHO escrita (`atlas/tomas.py` `_T1`, 33,6 s con timeline PROVISIONAL de 2,5 pal/s = `atlas/_tl_provisional.py`, se cambia solo al real cuando exista `timeline.json`): capas nuevas en `nucleo/atlas3d/atlas.js` bloque «fo_nv_enemigos · _nv» (`misil_nv`, `platillo_nv` ★, `figuras_nv`) y piezas nuevas en `atlas/hud.py` (`terminal`, `espejismo`, `interferencia`); mapa de Zion teñido `atlas/dlc/zion_pip.jpg` (ESRGAN ×4 en fila por turno; mientras, Lanczos). chequeo 0 ERROR · repetidos 0 reciclajes. Cuadros de prueba en fila de GPU → `atlas/_prueba/`. 1.ª ronda vista (18:05): misil, cráter, platillo y Zion bien; arreglado: alienígenas salían tarde (`toma()` no pasaba a local el tiempo de `puntos` de `figuras_nv`), la flecha a Utah enseñaba el vacío fuera del mapa (cámara dentro, NE=[.90,.12]) y fuego de Ghost Den más grande. Zion ya con ESRGAN (mediana 32 vs Mojave 33). 2.ª ronda en fila.
- 10-dic 20:xx ◐ 2.ª ronda T1 vista: alienígenas OK, cámara dentro del mapa; halo del fuego se cortaba contra la losa → `haloEncima` (opcional) en `capaFuego`. T1 listo salvo render completo (espera `timeline.json`).
- 10-dic ◐ T2 GUARDIAN escrita (25,3 s prov.): capas nuevas `rastros_nv` ★ (14 rastros que se apagan, 1 llega al fondo), `ondas_nv` (lago Mead), `nidos_nv` (nidos + el rey sale del suelo); HUD nuevo `misiones` (SIN MISIÓN) y `ficha_vats` (NV 18 · PV 300 · DAÑO 70). Ventana: rey en VATS (bAzYOZTieRI @179). Cuadros de prueba en fila.
- 10-dic ◐ T3 REFUGIO 34 escrita (24,9 s prov.): losa-ENGRANAJE, `radiacion_nv` ★ (inundación verde con burbujas y luz Geiger), `torretas_nv` (plataforma + 2 torretas que disparan + Supervisora); HUD nuevo `brujula` (gira a SO), `explorado` (se atasca en 23 %), `mezcla` (RESPLANDECIENTE + SEGADOR → NECRÓFAGA NARANJA). Ventana: Supervisora en VATS (qyAXDCMgOnM @62). chequeo 0 ERROR · repetidos 0 reciclajes.
- 10-dic ◐ T4 FIRE ROOT (10,7 s: `chevrones_nv` ★ marcador de misión que baja, busca y se apaga), T5 HORMIGUERO (27,2 s: `hormiguero_nv` + losa que SUBE a 2,6 y `escala_nv` ★ reina + regla + silueta del Mensajero, `aliento` del kit, HUD `cota` y `quemadura`; ventana: reina real QlmjBQjj7Qo @23) y T6 AGUJERO (13 s: `agujero_nv` ★ grietas + agujero, HUD `sin_icono` MARCADOR/NOMBRE tachados) escritas. Total Atlas ≈ 135 s prov. (≈ 13 %; 90 % en el primer 35 %; nada tras el puesto 7). chequeo 0 ERROR · repetidos 0. Cuadros de prueba T2, T3, T4-T6 en fila (`atlas/_prueba*`).
- **Ventanas de clip que pide T1 (U13; el hilo elige el clip):** «cabeza de oso disecada» → Royez real (jYYw8I0OZkE @86) · «y no sabe usarlo» → el capitán en VATS (HbTBlnw9Uus @48). Tiempos exactos en `atlas/tomas/_ventanas.json` (se recalculan con `tiempo`).
- ⚠ `pegatinas/e1_blaster.png` = **F3Firelance** (Fallout 3) según su URL en `pegatinas/_fuentes.txt`: identidad dudosa para el bláster de NV (R32); T1 no la usa.
- Entrega: `atlas/render/T<n>.mp4` = render 3D crudo · **`atlas/final/T<n>.mp4` = con la interfaz Pip-Boy encima (la que entra en efectos.py)**; ventanas globales en `atlas/tomas/_lista.json`.
- **10-dic 21:43 ✔ T1-T6 RENDERIZADAS con el `timeline.json` REAL** (`atlas/final/T<n>.mp4` = con HUD, la que entra; `atlas/render/` = cruda). Hojas de cuadros miradas (`atlas/_revision/hoja_T*.jpg`): T3 tenía la cabeza de la Supervisora fuera de cuadro → cámara más alta y abierta, T3 re-render + HUD de T2 (ficha V.A.T.S. bajada de las pestañas) ✔ 22:01, mirados en `atlas/_revision/hoja_rehacer.jpg` (Supervisora entera, ficha bajo las pestañas). **ATLAS ENTREGADO: las 6 en `atlas/final/`.** chequeo 0 ERROR · repetidos 0 reciclajes · `cuota.py` OK: Atlas 127 s = 13 %, 91 % antes del s 350, nada tras el s 699.
- 10-dic 22:00 · visto bueno de T1 preguntado en la tele (p1210214429, con el video): SIN respuesta en 15 min → sigue la entrega sin esperar (§R66: se decide con datos); si luego pide cambios, T1 se rehace sola (`render.py` + `hud.py T1_gancho`). ⚠ ElevenLabs: cuentas 1, 2 y 3 sin créditos; la voz de la tele ya sale de la cuenta 4.
- **Ventanas para efectos.py (GLOBALES, s) y lugar/rótulo para `_LUGARES`:**

| toma | archivo | [t0, t1] | dura | lugar / rótulo `_LUGARES` | ventana de clip real (U13) dentro de la toma |
|---|---|---|---|---|---|
| T1 | `atlas/final/T1_gancho.mp4` | [8.48, 40.44] | 32.0 s | «LONG 15 · CARRETERA 15» → «COLINA SIN NOMBRE · N DE LA GRANJA HOROWITZ» → «ZION · UTAH» (Ghost Den) | [12.80, 15.68] Royez real (jYYw8I0OZkE @86) · [27.26, 29.14] capitán en VATS con bláster (HbTBlnw9Uus @48) |
| T2 | `atlas/final/T2_guardian.mp4` | [53.64, 76.88] | 23.2 s | «GUARDIAN PEAK · LAGO MEAD» (cuevas de Camp Guardian) | [67.83, 70.10] rey de los acechadores en VATS (bAzYOZTieRI @179) |
| T3 | `atlas/final/T3_refugio34.mp4` | [96.92, 120.81] | 23.9 s | «REFUGIO 34 · VAULT-TEC» (despacho del Supervisor) | [113.83, 116.46] Supervisora en VATS «Overseer: Head» (qyAXDCMgOnM @62) |
| T4 | `atlas/final/T4_fireroot.mp4` | [143.65, 154.09] | 10.4 s | «MINA SEARCHLIGHT EAST» → «CAVERNA FIRE ROOT» | — |
| T5 | `atlas/final/T5_hormiguero.mp4` | [261.19, 287.27] | 26.1 s | «SUR DE McCARRAN» → «HORMIGUERO» (a pocos minutos de la Franja) | [277.83, 282.38] reina real «Giant Ant Queen» (QlmjBQjj7Qo @23) |
| T6 | `atlas/final/T6_agujero.mp4` | [479.42, 491.04] | 11.6 s | «PARADA DE NIPTON ROAD» → «IVANPAH · LECHO SECO» | — |

- **Animaciones nuevas del Atlas (§R48; suman al kit `atlas.js` bloque «_nv» + `atlas/hud.py`):** 3D: `misil_nv`, `platillo_nv`, `figuras_nv`, `rastros_nv`, `ondas_nv`, `nidos_nv`, `radiacion_nv`, `torretas_nv`, `chevrones_nv`, `hormiguero_nv`, `escala_nv`, `agujero_nv` · HUD: `terminal`, `espejismo`, `interferencia`, `misiones`, `ficha_vats`, `brujula`, `explorado`, `mezcla`, `cota`, `quemadura`, `sin_icono`.
### Formas 3D (previos del canal: _atlas_yermo, fo_mojave_despues T1-T11, fo_commonwealth_despues T1-T12)
| toma | modo | escenario | encuadre / cámara | ★ |
|---|---|---|---|---|
| T1 | mapa + losas | Long 15 → colina Horowitz → Zion (DLC) | misil cruza el mapa, cielo con platillo; cámara dentro del mapa al NE | `platillo_nv` |
| T2 | losa óvalo | Guardian Peak, lago Mead | ondas del lago → rastros por la cueva → nidos, el rey sale del suelo (incl 46-48) | `rastros_nv` |
| T3 | losa ENGRANAJE | Refugio 34 | se inunda de radiación; plataforma con torretas y Supervisora (cámara alta) | `radiacion_nv` |
| T4 | losa óvalo | Searchlight → Fire Root | marcador de misión que baja, busca y se apaga (cerca, dist 17-19) | `chevrones_nv` |
| T5 | losa que SUBE a 2,6 | sur de McCarran | hormiguero → reina con regla y silueta del Mensajero, aliento de fuego | `escala_nv` |
| T6 | losa óvalo | lecho seco de Ivanpah | grietas que se abren en agujero, sin icono ni nombre en el mapa | `agujero_nv` |
