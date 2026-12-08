# ORO al 60 en WoW Forever — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_warcraft · **mié 9-dic-2026 09:00 CDMX (2026-12-09T15:00:00Z)** · Overgear campaña 3, integración 4: http://overgear.s.gy/CRONICAS/9 · CRONICAS10
- estilo: secuencia_yt + KIT ATLAS 3D (≥ 50 % del tiempo en tomas de mapa, el usuario 5-dic) → docs: docs/estilo_secuencia_yt.md · docs/estilo_atlas3d.md (leer ENTERO antes de diseñar tomas) · copiar de `videos/wow_bandas_9dic/`
- etapa: ✅ voz + tiempo (28:31) · lo pesado el mar 8 (5-dic, cuota semanal al 96 %: hoy SOLO lo ligero; lo pesado el mar 8 tras el reinicio de las 11:59 CDMX)
- siguiente: mar 8: coordenadas Wowhead + diseño de las 12 tomas Atlas largas (bloques en el docstring de guion.py) → clips en segundo plano → efectos

## Sesiones
- alias: «el video de Warcraft del 9 de diciembre», «oro al 60»
- vista previa: ninguna (directo al MASTER)
- leer al empezar: este ESTADO.md · `videos/_investigacion_wow_oro_60.md` · `canales/formula/cronicas_warcraft.md` § FÓRMULA VIGENTE (2-dic) · docs/estilo_atlas3d.md

## Decisiones del episodio (5-dic, el usuario)
- Duración ≥ 24 min · ≥ 50 % Atlas 3D → **tomas LARGAS (~12 de ~60 s)** en vez de ~24 cortas (elegido por él tras el aviso: Bandas = 404 s de Atlas en 13 tomas y 3 días; aquí ~21 h entre el reinicio y la publicación).
- Tema: **ORO AL 60** (montura épica + consumibles de las bandas que abren el 9-dic). Él dudó de «mazmorras por nivel»: lo que funciona son guías de oro y de leveleo (ORO 39 mil, RUTA 38 mil, FARMEOS 15 mil/1 d). Riesgo aceptado: 3.er video de oro en ~3 semanas.
- Voces: como Bandas del 5-dic = Profeta 75 % / Remy Eleven 25 % en bloques (sin Humano: ya explicó el cambio en Bandas).
- Rutas de farmeo sobre el mapa = el esqueleto de las tomas Atlas; cada farmeo con zona y coordenadas de Wowhead (la investigación NO trae x,y: sacarlas el martes al diseñar tomas).
- Rigor: casi todo el farmeo al 60 es del juego original SIN confirmar en Forever → la voz no da oro/hora como hecho de Forever; cifras solo «estimación» con fuente; confirmados: montura (equitación 1 000 g + ~200 g la épica, Method.gg 21-oct; paladín/brujo gratis, hotfix 25-nov), tope 5 mazmorras/h (20-nov), hotfix 1-dic (+10 % daño en mazmorras 50+, +20 % mundo; botín Jarien y Sothos al grupo).

## En curso (checkpoint)
- ◐ 5-dic: investigación hecha (`videos/_investigacion_wow_oro_60.md`, subagente Sonnet). ✅ `guion.py` (subagente Opus): «ORO al 60 en WoW Forever: 15 FARMEOS para tu ÉPICA», 28 escenas, 151 frases, 4 203 palabras (Profeta 76 % / Remy 24 %: fer_1 fer_2 tue_1 strat_1 nofun_1 nofun_2), ~27 min; 12 bloques de mapa (sil_1 sil_3 ung_1 fer_1 tue_1 cuna_1 cuna_3 peste_1 strat_1 oeste_1 est_1 roca_1) con rutas en el docstring; «tela rúnica» (esMX) en vez de «paño rúnico»; `yt repetidos` OK. Lore puesto fuera de la investigación (revisar): Capilla de la Esperanza de la Luz, Crestagrana, Eldre'Thalas, vuelo del Refugio del Alguacil (Un'Goro), Arthas en Stratholme. ✅ voz 151/151 (1 596 s de voz; línea de tiempo 1 711 s = 28:31), `idioma_voz` OK, `tiempo` OK. 22 frases aprobadas con CER/TAIL_MAX_POR_FRASE tras revisar la transcripción a mano (nombres + el Profeta habla hasta el final); reescritas por sonar a inglés: intro_4/sil_1_5 («en esta versión»), sil_1_2, oeste_1_2, peste_2_3 (sin «The Blumer»); nofun_2_0 «hace poco» (Whisper oía «una semana»). ~4 700 créditos ElevenLabs (saldo ≈ 60 900). ✅ 5-dic noche: música OST (`musica_wow.py`, 16 tramos con tema por zona: Un'Goro, Peste del Oeste, Roca Negra bajados; `fab.py musica` OK, Overgear 305-397,5 s con musica_promo; `aparta` pendiente hasta tener `ambiente_por`) · `beats` 199 · `busquedas.json` (subagente Sonnet; dudosos: 007/106-110 transmutar, 180-181, 073/078/080, 175-177, 191-192, 132-135) · ✅ `bajar` 199/199; revisión de hojas (subagente Sonnet): 60 rechazados (retail/TBC/SoD, webcams, tablas y rótulos encima; 196/199 = TBC) con búsquedas nuevas en `busquedas.json` → ⏳ `bajar <60> --rehacer` + `medios` + `texto_clips` (logs `_bajar2.log`, `_texto.log`); al terminar, mirar las hojas de los rehechos. Comentarios candidatos: gracias @jorgesolersillero-bv1td @javicarrillo4594 @alexanderherrera8682 @Kaizerola @theblumer9688 · burla @españoleitorT1000 @srperiss (@rukiv0130 puede tener razón: tratar con cuidado) · antes de usar: `yt comentario <id>`.

- ◐ 5-dic noche (tramo de prueba 0-180 s, pedido del usuario: «los primeros 2-3 minutos renderizados por Rayo, ver el Kit Atlas funcionando»): ✅ `bajar` + `medios` (scene-010 = copia de la 015; scene-008 recortada) · ✅ toma Atlas **sil_1** (85-167,5 s, subagente): `atlas/tomas.py`, `atlas/render/sil_1.mp4`, hoja `previews/atlas_sil_1.jpg`, chequeo 0 ERROR/0 AVISO, 5 ★ (nidadas, Fuerte con luz, láminas de botín, ráfaga de arena, campamentos morado→rojo); campamentos y encaje de Silithus aproximados · ✅ `efectos.py` 0-180 (intro + sil_1 con 2 ventanas de clip W1 111,9-117,5 y W2 141,2-145 + inicio de sil_2) · ✅ `fx` + `mezcla` (0 SFX aún) · ⏳ `video --hasta 180.4` (log `_video180.log`) → Rayo. Faltan en el tramo: tarjeta con CARA del cultista (no hay `caras/`), íconos 2D de vendedor. **La scene-018 es retail: nunca en ventana.** · ✅ `texto_clips`: 28/199 con texto (`previews/texto_clips.json`; recortes sugeridos en `_texto.log`); mar 8: aplicar recortes y `bajar 5,35,40,89,109,126,130,198 --rehacer` (la 005 = nombres de jugador > 45 % del alto, está en la intro).

- ✅ 5-dic noche: tramo 0-180 s entregado por Rayo; el usuario: «va perfecto», salvo el clip de BC al final (scene-021 era Shattered Halls) → 021 y 026 fijados a mano en Silithus vanilla (`jh9MV2G0X_k`@198,5 y @160). Visto bueno tácito al estilo de sil_1.
- ◐ 5-dic noche (tramo 2, 180,4-480,8 s, pedido del usuario: «otros 5 minutos por Rayo»): ✅ efectos sil_2 + Overgear (copiado de Bandas, con fondo de marca) + tarjetas de comentario Jorge Soler (sil_2_4) y Kaizerola (ung_2_0) · modelos PNJ (devilsaurio, escorpión Pilapiedra, Twilight Avenger/Flamereaver) e íconos (escama, cuero basto, cuero de devilsaurio [esMX oficial: «demosaurio»], desuello) en `pegatinas/` · ✅ tomas Atlas sil_3 y ung_1 (devilsaurios = recortable del modelo real `npc_5239` → `atlas/papel/devilsaurio.png`; hoja `previews/atlas_ung_1_devis.jpg`) · ventanas W3 (030) y W5 (049) + `_clipW` (clip de otro beat encima de la toma: W4 032, 050) · la scene-037 es Orgrimmar retail → fondo de marca Overgear desde «el oro que más rinde» · ✅ fx + mezcla + tramo → `salida/wow_oro_60_AVANCE_2.mp4` (180,4-480,8 s, audio pegado a mano: `video --tramo` sale sin audio) por Rayo; sin negros ni congelados. Siguiente: tramo 3 desde 480,8 (ung_2 y fer_1…).
- ◐ 6-dic (tramo 3, 480,8-805,3 s, el usuario: «Si»): ✅ efectos fin de ung_2 + fer_2 + burla1 (tarjeta com de Españoleitor `UgyUwd8E2hPVUT9ReCN4AaABAg`, ROTULO «CINCO AGRADECIMIENTOS»); ojo: «con el ajuste del primero» sale 2 veces en el guion → ancla «Immol'thar y Tsu'zee vuelven». ✅ tomas fer_1 (502,5-572), tue_1 (617-689), cuna_1 (735-804,5) (subagente; 0 ERROR; aproximados: Plumaluna/Bahía del Botín dentro de su losa, sables/osos sin fuente, sustitutos sátiro/imp Wildspawn, oso Ice Claw, marinero en vez de barco, íconos sin verificar; reaplicar: `cp atlas/_tomas_antes.py atlas/tomas.py && python atlas/_aplicar.py fer1 tue1 cuna1`) · ventana W8 (066) + `_clipW` 062 (brujo; la 063 es mago), 073 (la 076 es retail), 090 (la 088 trae logo) · ✅ fx (102 efectos) + mezcla + `salida/wow_oro_60_AVANCE_3.mp4` (324,5 s) por Rayo (buzón 6-dic 01:23), sin negros ni congelados. Pendiente menor: la scene-057 abre el tramo con «Death Flayer <Four's Pet>» (recorte arriba 0,28 del `_texto.log`, el mar 8). **Clips prohibidos:** 018 004 052 037 076 079 (retail), 074 (TBC), 033 (Nagrand), 053, 088, 089, 091, 063, 064. Siguiente: tramo 4 desde 805,3 (cuna_2, cuna_3…).
- ◐ 6-dic (tramo 4, 805,3-1062,5 s, el usuario: «Si»; cuota semanal al 98 % → eligió «solo efectos y clips»): ✅ cuna_2 (tarjeta com Javi Carrillo `UgzHXX_phQkvtWZV7SN4AaABAg`), alq_1 (`M.enfriamientos` encima de las 107/109), peste_2 (com The Blumer `UgzUGwsaLfxwnm-UX2F4AaABAg`), ROTULO «LAS MATEMÁTICAS DUELEN». **PROVISIONAL:** cuna_3 (840-905) y peste_1 (952,5-1015) van con clips crudos + rotA/pt; las 099/104/116 (Northrend) tapadas con `_clipW` «PROV» (096, 095, 112) → el mar 8 se cambian por las tomas Atlas cuna_3 y peste_1 y se borran las líneas PROV. Íconos de enfriamientos sin mirar (inv_ingot_08, spell_fire_volcano). además 110 (Dalaran) → `_clipW` 105 y 121 (calabozo con orbe) → 021+026 Silithus vanilla. ✅ `salida/wow_oro_60_AVANCE_4.mp4` (257 s) por Rayo (buzón 6-dic 03:11); sin negros; congelado 2,6 s al final (scene-124, inicio de strat: revisar el mar 8). **Clips prohibidos +:** 099 104 116 (Northrend), 110 (Dalaran), 121. Siguiente: mar 8 tomas Atlas cuna_3, peste_1 y de 1062,5 en adelante.

- ◐ 8-dic 12:45: cuota renovada (semanal 1 %). Subagente Sonnet puliendo la inmersión v2 (fallas a-d) → `salida/PRUEBA_inmersion_v2.mp4` por Rayo. Hilo: piezas 2D P10/P12/P13/P14/P17/P18 en `mg_atlas.py`, después partes 3-4 y tramos 5-6. Publicación: mié 9-dic 09:00.
- ◐ 8-dic ~13:00 (queja del 6-dic: «no se ve atlas y casi no hay animaciones»): ✅ inmersión v2 entregada (commit 33bb3c9) · ✅ partes 3-4 con 8 MG nuevos en los tramos de clips: `cadena` DOS POR UNO (Kaizerola), `filas` LA MASACRE COMPLETA, `expediente` AJUSTE DEL 1-DIC (ancla «Con el ajuste del primero#2»: la #1 está en ~154 s), `tiempos` CÓMO SE ESCRIBIÓ LA TEORÍA + `votacion` LA TEORÍA, CONTADA (Españoleitor), `meta` LA DUAL DE JAVI, `subasta` Firewater/E'ko, `forja` TELA LUNAR, `contadores` DESUELLO EN LA PESTE · rastreador P13 «15 FARMEOS» (`farmeos()`) en cada farmeo 5-11 · W7/W9/W10 = ventana con marco P10 (`ventC`) · helpers `atl`, `ventC`, `farmeos`, `_ico` en `efectos.py` · hoja FINAL revisada · ⏳ render AVANCE_3 + AVANCE_4 → Rayo (`scratchpad/av34.sh`). Faltan las tomas Atlas cuna_3 y peste_1 (siguen PROV).

## Kit Plaguelands: aplicar el mar 8 (pedido del usuario, 7-dic: «apliques todo a lo ya hecho y lo que harás»)
Referencia: `docs/referencia_plaguelands_itdCdQPT9ug.md` (P1-P19) · reglas: `docs/estilo_atlas3d.md` §3.6 (inmersión) y §8.13. Orden, por lo que pidió el usuario:
1. **Construir las piezas 2D sin GPU** en `mg_atlas.py`, cada una con su hoja:
   - P10 `ventana_clip`
   - P12 `insignia` con punto de color
   - P13 `linea_tiempo`
   - P14 `mision_aceptada`
   - P17 `rotulo_vecina`
   - P18 medallones enlazados
   - P19 transición por desenfoque

   Las que sean nuevas cuentan para §R48.
2. **Partes 3 y 4 (lo ya hecho), sin rehacer el 3D:**
   - Sumar placas y rótulos encima de fer_1, tue_1 y cuna_1 (vecinas en placa negra, insignia con época y línea de tiempo del farmeo).
   - Cambiar las `VENTANAS`/`_clipW` de ≤ 6 s por `ventana_clip` con leyenda («WOW: FOREVER · <ZONA> – HOY»).
   - Meter 2-3 MG por cada pedazo de clips (lo prometido el 6-dic).
3. **Tomas ya hechas de las partes 1 y 2** (sil_1, sil_3, ung_1): lo mismo, solo 2D (el usuario ya dio el visto bueno a la parte 1; no tocar su ritmo).
4. **Inmersión: la prueba de 60 s ya existe** (7-dic, commit 2e32b0e; `videos/_kit_atlas3d/inmersion.py` → `tomas/I_inmersion.json`, hoja `render/prueba_inmersion_hoja.jpg`, enviada por Rayo). Funciona: la brasa (12 s), el revelado en círculo con borde quemado (14 s) y el contrapicado con fuego (47 s). Falta arreglar:
   - (a) 16-20 s: la cámara queda pegada a una ladera (plano oscuro); hay que bajarla sobre la calle, no detrás del cerro.
   - (b) 26-42 s: el naranja está sobreexpuesto; bajar la luz de relleno y la niebla y dejar ver la textura.
   - (c) 52 s: vuelve el día antes de cerrar el círculo; el ambiente tiene que apagarse después del revelado.
   - (d) 58 s: el terreno atraviesa el papel en manchas (z-fighting). Al cerrar, bajar `relieve` a 0 y ocultar el mundo.
   - (e) 404 sin identificar; ★ por toma.

   Después: visto bueno del usuario → **Construir P1-P5 (inmersión) en `atlas.js`/`viaje.py`** con UNA prueba → visto bueno del usuario por Rayo (§R54).
5. **peste_1 (952,5-1015) = la inmersión del video:**
   - Brasa → revelado radial → mundo de las Tierras de la Peste de noche, con niebla verde (P6) y la zona desaturada (P7) antes de subir.
   - El ★ y el umbral salen de la frase, no de Andorhal (U7).
   - Si P1-P5 no salen el martes, peste_1 va como diorama (§3.3) con niebla verde, y la inmersión pasa al siguiente video.
6. **Tomas nuevas** (cuna_3, strat_1, oeste_1, est_1, roca_1): nacen con P6/P7 donde el tema lo pida, minis con sombra, niebla y luz propia, y cuadros de pie (P9) si ya existen.
7. Reenviar AVANCE_3 y AVANCE_4 rehechos y seguir con el resto del pendiente (abajo).

## Animaciones nuevas (§R48)
- `M.factura` (mg_wow): la cuenta de 1 200 de oro que se va llenando línea por línea (intro f0).
- `M.transmuta` (mg_wow): transmutación con 5 marcas sincronizadas a la voz (intro f4).
- `M.enfriamientos` (mg_wow): barras de enfriamiento a escala contra 48 h, la gris se encoge a la verde (Hierro/Mitril 24 h → 1 h) y la Arcanita en rojo (alq_1).

## Falta
- [x] guion · [x] voz · [x] tiempo (28:31) · [ ] coordenadas + diseño de ~12 tomas Atlas largas (mar 8) · [◐] clips · [x] música · [ ] efectos · [ ] miniatura Flow · [ ] chequeo · [ ] render · [ ] verificar · [ ] subir --publicar 2026-12-09T15:00:00Z · [ ] monetización
