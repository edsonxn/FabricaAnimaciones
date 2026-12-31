# Fórmula — Crónicas de Call of Duty (`cronicas_cod`)

> **CAMBIOS 12-dic-2026 (análisis en Studio del 11-dic, aprobado por el usuario: «sí a todo»):** META = SUSCRIPTORES: 420 de 1 000 con 3 040 de 4 000 h (las horas salen solas, +3,5 mil/28 d). Gana ~6 subs por mil vistas (Radio Yermo ~10). → Zombies con la fórmula que pegó (Mandela Zombies 23,5 mil/108 mil impresiones; ELIMINADAS 6,3 mil); pedir suscripción con la META («faltan N para los 1 000») a la mitad y al cierre + comentario fijado; pantalla final al Mandela Zombies (2IMKj6fClXM). La alarma `nucleo/alarma_arranque.py` (tarea de Windows cada hora 9-23 h) avisa si un largo va < 35 % de su primer día normal.


## EDICIÓN: piezas grandes del Ajolote (21-dic-2026) — usarlas en el siguiente video
`import mg_expediente as X` (`nucleo/mg_expediente.py`; la cabecera trae los parámetros; `mg_cod` sigue igual para lo demás).
1. **Anuncio de la lista:** `X.anuncio` con 3 pruebas reales a pantalla completa; la última, el objeto del puesto 20. Ya no `C.contador`.
2. **Puestos 20-18:** la prueba a pantalla completa; si hay dos versiones, `X.comparador` con `acerca=1.75` (las dos ENTERAS al final).
3. **Cierre:** `X.cierre` desde que la voz nombra el recomendado, con `clip` de ese video (guardarlo antes de `limpiar`).
4. **Letra:** `X.legible("objetivo", …)` para las piezas viejas de letra chica; nada por debajo de ~34 px a 1080p.
5. **Clips del arranque:** `python nucleo/mg_expediente.py luz <v>` antes de `video`; los OSCURO se cambian de tramo.
- `C.rumor` ya no inventa «VECES CONTADO»: solo sale con `veces=` y una cifra con fuente.
- **A medir** (§R77) en el video donde se estrenen: puntos por minuto del anuncio, puestos 20-18 y cierre, contra los del 18-dic.
- No repetir las tres tal cual en cada video (§R28, §R48): cambian las pruebas, los encuadres y el remate.

## FÓRMULA VIGENTE — nota del 2026-12-29 (`ideas` del 25-dic, < 7 días; §R45)
- **Lo nuestro** (`cronicas_cod_2026-12-29.json`): **1 310 subs** (+200 en 4 d) · SIN RESOLVER **32 162** (ya pasa a MANDELA Zombies, 24 939) · MITOS 8 536 ·
  ELIMINADAS 8 388 · EASTER EGGS 6 448 a ≈4,8 d (ret. 10 % 0,668, final **0,326**: la mejor curva de 14-16 min) · CAMBIOS 5 696 ·
  PERTURBADORES 4 545 a ≈1,8 d (sin curva; lectura formal el 3-ene). El cierre corto se confirma por 2.ª vez (CAMBIOS 0,297, EASTER EGGS 0,326).
- **Lo de fuera (yt-dlp, 29-dic, vistas totales):** «fuera del mapa» despega en 5 canales: ThatWasAwesome (Outside Kino 661 mil, Outside TranZit 658 mil,
  «15 Dev Tricks» BO2 321 mil, «15 Oddities» BO2 209 mil / WaW 127 mil, BO1 99 mil…) · Ripped Robby «SECRET ROOMS NEVER SEEN» 322/273/219 mil ·
  Boundary Break Black Ops 436 mil · Slippy Slides WaW 522 mil · andreshouse (ES) «salir mapa Kino» 1,28 M. **En español no hay lista de toda la saga.**
- **Tema elegido (Claude, §R79): «Los 20 lugares PROHIBIDOS de los Zombies de CoD»** (`cod_prohibidos`, jue 31-dic 19:04Z). Variable única contra
  SIN RESOLVER: el objeto (un misterio → un LUGAR que se ve). Igual: toda la saga, 20 puestos, ≈15 min, Damián, cierre corto.
- Descartado: «20 secretos de TranZit/Kino» (un solo mapa: BO3 ×0,71). Queda en cartera.
- **Miniaturas (A/B de EASTER EGGS, cerrada 29-dic):** ganó el personaje grande sobre el mapa (Panzer «NI LO INTENTES») 38,1 %; mono 32,9 %; la normal «24 DÍAS» quedó última con 29 %. Es 1 de las 3 pruebas que piden para hacerlo regla; siguen PERTURBADORES y `cod_prohibidos`.
- **H-29dic (lectura 7-ene, 7 d):** ✓ si ≥ 9 mil a 7 d y ret. 10 % ≥ 0,64 → «lo que hay fuera del mapa» rota con «sin resolver»; ✗ si < 5 mil.
- Comentarios (42 nuevos): corrigen con dato (@deathgun1557, @emmanuelpazsilva3875: Dempsey en Verrückt), traen pistas de LUGARES (@JoseSandi-b4m: botellas en
  los elevadores de Die Rise; @123cirius: sección extra en Kino de celular) y olas de «soy el suscriptor N».

## FÓRMULA — nota del 2026-12-25 (`ideas` actualizado hoy, §R45; análisis `canales/analisis/cronicas_cod/2026-12-25.md`)
- **Lo nuestro** (`cronicas_cod_2026-12-25.json`, 1 110 subs): MANDELA Zombies 24 558 (×4,03) · SIN RESOLVER **23 278 a 7 d (×3,82)** · ELIMINADAS
  7 890 · MITOS 7 699 · CAMBIOS 4 969 a 4 d · EASTER EGGS 3 755 a ≈1 d (H-22dic se lee el 31-dic: aún no cuenta como ganada).
- **Descartado: Mandela Zombies 2 con recuerdos de la gente.** Mandela 1→2 = 0,59× a 7 d (hoy, totales: 13 715 → 6 094 → 2 643), y «recuerdas mal»
  ya lleva cinco entregas de Zombies y campaña. Los recuerdos buenos (@silvioespinoza1010 ♥5, @king7w714, @soullogic3083, @mrcliver0) entran
  DENTRO de los puestos. También descartado «misterios 2»: 9 días después y con banco chico.
- **Lo de fuera (búsqueda del 25-dic, vistas totales, no solo 60 días):** el ángulo OSCURO de Zombies despega en 4 canales: TheExceptionalGamer «The
  Horrors of… Zombies» 1,19 M (WaW, F8PKPzmcy9I) · 1,96 M (BO1, dNgQo-IsDo0) · 1,87 M (BO2, CEjTrpzptXc); Leon Talks a Lot «The Subtle Horror
  of Kino der Toten» 950 mil (-7NZyOLQ3QQ) y «Verrückt is NIGHTMARE FUEL» 520 mil; WatchMojo Español «Top 10 zombis más PERTURBADORES»
  1,07 M (lQ_UqFSBSIE); y en los últimos 60 días El Gallagher «EASTER EGGS y MISTERIOS de TERROR» ×6,22 (otro juego). En español no hay
  lista larga de secretos oscuros de toda la saga: hueco. **Límite:** los grandes en inglés son ensayos de 30-90 min, no listas.
- **Cruce:** lo inquietante es además lo que mejor retiene en nuestros videos (susurros de Kino, canto de la Luna, profecía de Yuri).
- **Tema elegido (Claude, §R79): «Los 20 secretos más PERTURBADORES de los Zombies de CoD»** (`cod_perturbadores`, dom 27-dic 19:02Z).
  Variable única contra SIN RESOLVER: la emoción (nadie lo explica → da escalofrío y sí tiene explicación). Igual: toda la saga, 20
  puestos, ≈15 min, Damián.
- **Otros 2 temas en cartera:** «20 lugares PROHIBIDOS de los Zombies» (fuera de mapa; El Gallagher 35 mil) · «20 secretos de TranZit/Kino»
  (un solo mapa: riesgo de alcance, BO3 ×0,71).
- **H-25dic (lectura 3-ene, 7 d):** ✓ si ≥ 0,6× SIN RESOLVER a 7 d (≥ 14 mil) y ret. 10 % ≥ 0,64 → «inquietante» entra como familia que rota con
  «sin resolver»; ✗ si < 7 mil → lo que ganó fue «NADIE ha resuelto», no el escalofrío.
- **Esvásticas del decorado (26-dic):** Kino, Der Riese y Verrückt las enseñan medio segundo; cada clip de esos mapas se mira a 3 cuadros por
  segundo ANTES de `video` (costaron rehacer 32 s del MASTER).

## FÓRMULA — nota del 2026-12-22 (sigue la investigación del 17-dic; `ideas` tiene 5 días: sin `--actualizar`, §R45)
- `yt metricas cronicas_cod 90` del 22-dic (`canales/metricas/cronicas_cod_2026-12-22.json`): **908 subs** (577 el 18-dic: +331 en 4 d,
  ≈83/día) · **SIN RESOLVER 12 091 a ≈4,0 d** (MITOS ≈4 194 a 3,96 d → **≈2,9×**; ret. 10 % **0,66** / mitad 0,463 / final 0,239) ·
  MITOS 6 380 · ELIMINADAS 7 203 · CAMBIOS 2 837 a ≈1 d (sin curva).
- **H-17dic (tema 1) ✓ claro:** ≥ 0,8× MITOS y ret. 10 % ≥ 0,62 → «sin resolver» entra como ángulo ganador del eje Zombies de toda la
  saga. H-MITOS: 6 380 a ≈8 d contra ELIMINADAS 5 399 a 7 d → ✓ (≥ 1,0×). H-gancho: SIN RESOLVER 0,66 ✓ al 10 % (meta 0,64), final
  0,239 (meta 0,25, casi).
- Comentarios (76 nuevos desde el 18-dic): olas de «soy el suscriptor N» (776-884), piden easter eggs (búsquedas más largas, Origins,
  tutoriales) y más misterios. 1 crítica real con insulto a la voz («no hace falta q hables como un down»): contraburla al argumento,
  nunca al insulto.
- **Tema elegido (Claude, §R79): «Los 20 EASTER EGGS más difíciles de los Zombies de CoD»** (`cod_easter_eggs`, sale jue 24-dic
  19:01Z) = hermano del ganador: lo que COSTÓ resolver (récord, fecha, cifrado), no «parte 2» (Mandela 1→2 = 0,59×; banco de misterios
  abiertos chico) ni otra entrega de «recuerdas mal» (CAMBIOS salió el 21). Fuera: evanf1997 ×4,74 y Grrudge3 ×1,44 con easter eggs
  resueltos (informe `ideas` 17-dic). Variable única contra SIN RESOLVER: el desenlace (abierto → resuelto).
- **H-22dic (lectura 31-dic, 7 d):** ✓ si ≥ 0,8× SIN RESOLVER a 7 d y ret. 10 % ≥ 0,62 → la pareja «sin resolver / costó resolver» rota
  con «recuerdas mal» y «nunca viste»; ✗ (< 0,4×) → el pico fue del tema «misterio», no del eje.

## FÓRMULA — nota del 2026-12-18 (sigue la investigación del 17-dic; `ideas` tiene 1 día: sin `--actualizar`, §R45)
- `yt metricas cronicas_cod 90` del 18-dic (`canales/metricas/cronicas_cod_2026-12-18.json`): **577 subs** (+45 desde el 17-dic) ·
  MITOS 4 981 a ≈5,3 d (ELIMINADAS 5 399 a 7 d → proyección ≈1,0-1,05×: **H-MITOS va a ✓**, la familia «recuerdas mal» aguanta) ·
  `cod_sin_resolver` 595 vistas a ≈7 h de salir (18-dic 19:00Z; sin curva aún).
- Comentarios: 23 nuevos desde el 17-dic (`yt comentarios cronicas_cod 10`): metas de suscriptor (540, 556, 560), correcciones de
  @ElHouseTV, @perryelornotologo6844 y @AzumiAndreaSantacruz (comprobar con fuente antes de la voz), @LCMendez-n1v (SKS de MW2, tema
  «cambios») y la 2.ª queja de voz IA (@josegaiming5225, en tono de piropo: va al usuario, la voz no se cambia sola).
- Noticias ≤ 3 días (§R49): ninguna nuestra (la prueba gratis de MW4 18-21 dic y los COD Points ya ordeñados) → tema atemporal.
- **Lecciones del análisis semanal §R77 (18-dic, `canales/analisis/cronicas_cod/2026-12-18.md`, 6 videos):** se pierde en el gancho
  (−30 a −36 pp), en los puestos 20-18 (−9 a −16) y en el cierre (30-46 % de lo que quedaba); el cuerpo casi no pierde (1,3-2,1 pp/min) y
  las bisagras «Número X» pierden menos que el puesto medio. (1) Gancho: prueba visual en ≤ 6 s + «no es lo único» con 3 imágenes; meta
  ≥ 0,79 a 30 s. (2) Anuncio en UNA frase que termina con el adelanto del n.º 20 (22 pp/min contra 35-51 sin adelanto); nada de «Empezamos
  en <mapa>» ni explicar fuentes. (3) 20-18 = Zombies clásicos reconocibles con veredicto rápido; lo técnico, al medio. (4) Comentarios
  dentro del punto (neutros o mejores), NUNCA anunciados como pausa (+2,6-3,5 % de pérdida). (5) Cierre ≤ 15 s: siguiente video y
  suscripción ANTES de «Expediente cerrado»; sin lista de nombres. (6) Duración 14:30-15:00 se queda. Mejora: lista de reproducción
  «Expedientes de los Zombies»; doblaje automático sin confirmar en Studio (no tocar sin preguntar).
- **Tema elegido (Claude, §R79): el tema 2 «Los 20 CAMBIOS de los Zombies de Call of Duty»** (`cod_cambios_zombies`, sale lun 21-dic
  19:00Z). El tema 1 ya salió ayer (`cod_sin_resolver`) y H-MITOS proyecta ✓ → según la regla de § 9 el tema 2 sube. Variable contra
  MITOS: el mecanismo (recuerdo falso → cambio REAL entre versiones, con las dos versiones en pantalla). Atlas ≤ 10 % solo al inicio.

## FÓRMULA VIGENTE — investigación del 2026-12-17 (RGC §R45: lo nuestro × el mundo abierto)
> Siguen en pie los CAMBIOS del 12-dic (meta = SUSCRIPTORES; Zombies; nada de personajes) y el tope de Atlas del 9-dic (≤ 10 % y solo al inicio, §R64).

Fuentes: `yt metricas cronicas_cod 90` (`canales/metricas/cronicas_cod_2026-12-17.json`, 17-dic 18:12Z) + las fotos del 3, 8, 9 y
12-dic **interpoladas a la misma edad** · `ideas cronicas_cod --actualizar` de hoy (`canales/metricas/ideas/cronicas_cod.md` y `.json`;
el anterior era del 9-dic) + una pasada en inglés de 10 búsquedas, región US, solo lectura (≈2 100 de cuota entre las dos; crudos en
el scratchpad de la sesión, no versionados) · `yt comentarios cronicas_cod` (128 de 21 días, 32 nuevos desde el 12-dic) · búsqueda
web y `yt-dlp` de noticias del 14 al 17-dic. **Corregida el mismo día** tras revisión: cifras recalculadas desde los json, `yt-dlp` de
los 24 comentarios de MITOS (KG1vEAJ9RE8) y de las noticias, y el guion de `cod_misterios` releído.
**Sin datos de:** vidIQ y Nexlev (no cargados en la sesión) · impresiones, CTR y tráfico por video (la herramienta no los trae: no se
separa miniatura de tema) · el post de X de Call of Duty y los artículos completos de egw, Xboxygen y TalkEsport (error 403) · el
texto de CharlieIntel.

### 1. Lo nuestro (532 subs; 90 d: 74 322 vistas, 44,1 % visto, 7:02 de media, +530 / −32 subs)
- **La meta de suscripción convierte (no es racha de subs al día):** **subs por cada 1000 vistas del canal: ≈4,4-7,2 en todos los
  tramos entre fotos (9-nov → 12-dic) → 16,4 (12 → 17-dic)**, con las MISMAS ≈1 300 vistas/día (suma de lo que sube cada video; 9 → 12-dic
  también ≈1 300). Subs/día hoy 21,4 (+111 en 5,19 d), pero NO es récord: 29-nov → 3-dic fue 23,5/día (+93 en 3,95 d) y 3 → 9-dic,
  13,6/día; el «4,6/día» y las «≈650 vistas/día» del 8-9-dic salían de una ventana de solo 20 h. Hoy: MITOS 4 194 en 3,96 d · BO3
  cortado ≈222/día · el resto del canal junto ≈272/día (Mandela Zombies ≈50, ELIMINADAS ≈54).
- Tráfico: **exploración 84,9 %**, sugeridos 10,2 %, página del canal 1,6 %, otros 1,5 %, otras páginas de YT 0,9 %, **búsqueda 0,6 %**,
  notificaciones 0,13 %, **pantalla final 18 vistas (0,02 %)**. Solo el 3,1 % de las vistas son de suscriptores (48,2 % visto contra
  43,9 % de los no suscritos) → el canal vive de que YouTube lo empuje: gancho y miniatura mandan; la búsqueda no; la pantalla final a
  Mandela Zombies casi no mueve nada.
- Público: ≈98 % hombres (25-34 56,5 %, 18-24 29,3 %); MX 45 %, AR 9,7, CO 7,7, ES 7,5, CL 5,8; móvil 45 %, **tele 32 %**, escritorio 22 %.
- Retención (mediana de 12 videos): 0,606 al 10 % · 0,42 a la mitad · **≈0,36 al 90 %** · **0,209 al final: el último 10 % se come
  ≈40 % de lo que quedaba** (0,209/0,356 = −41 %; mediana por video −39 %); el gancho pierde ≈40 % en el primer 10 %. Entre los de
  14-16 min, ELIMINADAS tiene la mejor curva a la mitad y al final (0,475 / 0,253), pero al 10 % gana Mandela 2 (0,673 contra 0,655).
- Búsquedas sin video nuestro (solo desempate; toda la búsqueda es el 0,6 %): «cod cold war zombies die maschine» 4 · «evolution call
  of duty» 3 · «bo7 zombies gameplay» 2 · «call of duty modern warfare 3» 2.

### 2. Registro (× sobre la mediana de 4 050 de los 11 que pasan de 7 días, informe `ideas` del 17-dic; R11 y `docs/que_funciona.md`)
| Video (dur.) | Variable probada | × total | % visto | Subs/1000 | Ret. 10 % / mitad / final | Lectura |
|---|---|---:|---:|---:|---|---|
| **MANDELA de los Zombies (15:30)** | universo Zombies | **×5,88** (23 820) | 42 | 5,0 | 0,614 / 0,405 / 0,169 | el eje gana |
| 20 EFECTOS MANDELA (14:21) | tema Mandela | ×3,29 | 40 | 2,3 | 0,594 / 0,388 / 0,147 | el tema despega |
| 20 cosas ELIMINADAS de Zombies (14:44) | «lo que nunca viste», toda la saga | ×1,62 | 48 | 5,9 | 0,655 / 0,475 / 0,253 | mejor mitad y final de 14-16 min |
| Cómo murió cada villano (17:32) | personajes de campaña | ×1,52 | 40 | 10,0 | 0,585 / 0,401 / 0,191 | convierte |
| Mandela 2 (15:27) | parte 2 | ×1,44 | 43 | 7,2 | 0,673 / 0,412 / 0,208 | 0,59× la parte 1 a 7 d |
| 25 SECRETOS de MW4 (17:00) | arranque, canal en 0 | ×1,00 | 50 | 4,2 | 0,67 / 0,504 / 0,277 | sin público aún |
| **20 secretos CORTADOS de BO3 Zombies (14:19)** | alcance: UN juego | **×0,78** (3 150 a 7,09 d) | **41** | 6,0 | 0,587 / 0,406 / 0,21 | **H-9dic ✗** |
| 30 MISTERIOS (24:11) | largo y genérico de todo CoD (14 de 30 puestos eran de Zombies) | ×0,69 | 57 | 4,8 | 0,71 / 0,569 / 0,386 | retiene, no empuja; precedente PARCIAL del tema 1 |
| Mandela 3 (16:36) | parte 3 + intruso | ×0,62 | 46 | 2,8 | 0,645 / 0,468 / 0,214 | cansancio |
| 20 VILLANOS de los Zombies (15:07) | personajes de Zombies | ×0,60 | 44 | 8,3 | 0,56 / 0,433 / 0,246 | **H-3dic ✗** |
| Cómo acabó cada protagonista (16:28) | personajes, 2.ª vez | ×0,36 | 38 | 1,4 | 0,542 / 0,389 / 0,17 | falla |
| **20 MITOS de los Zombies (14:34)** | ángulo «lo que recuerdas mal» en toda la saga + **meta de suscripción** | sin madurar: 4 194 a 3,96 d (≈×1,04 de la mediana total) | 45,7 | **19,7** | 0,598 / 0,468 / 0,206 | récord de conversión |

**MITOS a la misma edad (3,96 d, interpolado):** ≈1,07× ELIMINADAS como mucho (≈3 918; la interpolación lineal se queda corta, así que
el × real es algo menor) · **≤ 1,7× BO3 (TOPE:** la recta entre 1 998 a 1,90 d y 3 150 a 7,09 d da ≈2 455, pero la curva es cóncava
—≈1 050/día al principio, 222/día al final— y subestima a BO3; lo real anda más cerca de ≈1,5×) · **≥ 2,0× VILLANOS Zombies** (2 084 ya a
4,41 d) · **≈0,66-0,76× Mandela Zombies** (no hay foto a la misma edad: la primera es 7 773 a 4,85 d; la recta desde 0 da ≈6 350 a 3,96 d
→ 0,66×, y como iba acelerando —2 535/día entre 4,85 y 8,81 d— lo real es ≥ 5 500 → ≤ 0,76×; el «0,54×» de la primera versión era contra
la foto de 4,85 d).
Proyección a 7 d: ≈5 600-6 300 (sale de 52 vistas en 1,8 h: ruidosa) = ≈1,05-1,15× ELIMINADAS.

**Lectura:**
- **Gana «lo que recuerdas mal» dentro de Zombies y con TODA la saga** (Mandela Zombies ×5,88; MITOS ≤ 1,7× BO3 a la misma edad), luego
  «lo que nunca viste» de toda la saga (ELIMINADAS ×1,62). MITOS es **compatible** con que la caída de BO3 venga del **alcance de un solo
  juego** y del ángulo «cortado», pero **no lo aísla**: entre BO3 y MITOS cambiaron a la vez el ángulo, el alcance, la hora (16:00Z →
  19:07Z), la temperatura del canal y la meta de suscripción. Lectura probable, no probada.
- **Fallan:** un solo juego (BO3 ×0,78, el % visto más bajo de los Zombies), los personajes (VILLANOS Zombies ×0,60, Protagonistas ×0,36;
  peor gancho, 0,54-0,56), las partes 2/3 (Mandela 3 ×0,62) y lo genérico de todo CoD (MISTERIOS ×0,69; ojo: 14 de sus 30 puestos ya eran
  misterios de Zombies, así que cuenta como precedente parcial del tema 1 de § 9).
- **La familia «recuerdas mal» PODRÍA decaer por entregas (indicio, no prueba):** el único dato firme es Mandela 1 → 2 = 0,59× a 7 d
  (≈4 090 contra ≈6 880, fotos del 13, 17 y 24-nov); MITOS va ≈0,66-0,76× Mandela Zombies (sin foto a la misma edad). Otra entrega del
  mismo ángulo arrancaría probablemente más abajo: mejor un ángulo hermano; la lectura H-MITOS del 20-dic lo afina.
- **Títulos:** gana «Los/Las 20 + MAYÚSCULA + de los Zombies de Call of Duty» con MANDELA, ELIMINADAS y MITOS; falla con VILLANOS,
  «secretos CORTADOS de Black Ops 3», «parte 3» y «Cómo acabó/murió REALMENTE». Manda la palabra del tema, no el largo (ganadores
  43-54 c., perdedores 42-54).
- **Miniaturas (solo patrón, sin CTR):** ganan concepto con sello + objeto icónico (Ray Gun + «MITO»; «NUNCA PASÓ» con Shisa y Ray Gun;
  ELIMINADO con la Torre Eiffel). BO3 llevaba sello CORTADO sobre el Siervo Apoticón y no rindió: el sello no rescata un tema chico.
  Flojas: un personaje oscuro al centro (Monty, Price).
- **Duración:** los 7 últimos duran 14:19-15:30 con ganadores y perdedores → no separa; se queda **14:30-15:00**. Lo largo retiene y no
  empuja (MISTERIOS 24 min: 57 % visto, ×0,69).
- **Meta de suscripción (desde el 12-dic):** MITOS 19,7 subs/1000 contra 6,0 (BO3), 5,9 (ELIMINADAS) y el récord anterior 10,0; el
  canal entero pasó de ≈4,4-7,2 a 16,4 subs/1000 con las mismas vistas/día → señal fuerte, de un solo video. **Vino SIN comentario
  fijado:** `yt-dlp` del 17-dic leyó los 24 comentarios de KG1vEAJ9RE8 (= `commentCount`) y no hay ninguno fijado ni del canal; el fijado
  del `ESTADO.md` de MITOS (línea 6, «siguiente») nunca se puso. Lo que trajo los números (441, 501, 520…) fue la VOZ del cierre
  («si te suscribes, deja tu número en los comentarios… los mejores salen en el siguiente», `guion.py` l. 235). **Pendiente para el
  hilo:** corregir esa línea del `ESTADO.md` de `cod_mitos_zombies` (esta revisión no toca `videos/`) y decidir si se fija ahora.

### 3. Lo de fuera (× = vistas ÷ mediana del canal, informe `ideas` del 17-dic + pasada en inglés; ventana 60 días = desde el 18-oct)
| Señal | Canal (subs, idioma) | Video | × | Vistas | Vistas/día | Dur. | Enlace |
|---|---|---|---:|---:|---:|---:|---|
| **Misterios sin resolver de UN mapa** | BlackOpsAmazing (701 k, EN) | Der Riese Still Has Mysteries Nobody Can Explain (8-dic) | ×2,38 | 50 944 | 5 812 | 32 min | https://youtu.be/Kt84Uijjv8g |
| Misterios de toda la saga (CONTRASEÑAL) | BlackOpsAmazing (EN) | The Mysteries Black Ops Zombies Never Explained (10-dic) | ×0,99 | 21 182 | — | largo | https://youtu.be/lJx97dyYYUA |
| Misterios de toda la saga (CONTRASEÑAL) | BlackOpsAmazing (EN) | 20 Minutes of Mysteries Hidden in Zombies (6-nov) | ×0,75 | 16 137 | — | 20 min | https://youtu.be/2Z1u5C6Un1M |
| Misterios de un mapa (contraseñal) | BlackOpsAmazing (EN) | Five Has Hidden Mysteries (27-oct) | ×1,01 | 21 605 | — | largo | https://youtu.be/N5vGEvx27YQ |
| «Nunca explicado» (corto, contraseñal) | VsLon (EN) | Treyarch Never Explained This Power-Up.. (1-dic) | ×1,06 | 215 111 | — | corto | https://youtu.be/N6LjLUQp0Js |
| Caja misteriosa (contraseñal, ES) | zKarma (ES) | ¿La CAJA MISTERIOSA de COD Zombies es realmente ALEATORIA? (24-oct) | ×0,46 | 14 760 | — | 9 min | https://youtu.be/fv5qq1KHXvc |
| **Formato «la historia de X»** (resuelto, no misterio) | evanf1997 (369 k, EN) | The Story of the HARDEST Zombies Easter Egg (Blood of the Dead, BO4: «took over FIVE DAYS to solve») · The Confusing Story of Zombies' Golden Era | ×4,74 / ×2,73 | 225 113 / 129 518 | 7 782 / — | 29 min / largo | https://youtu.be/H1ANFDCNzx4 · https://youtu.be/tmnG_Mkgvic |
| Easter egg RESUELTO (corto) | Grrudge3 (19,7 k, EN) | This Easter Egg took 6 YEARS to find in COD Zombies! (14-nov) | ×1,44 | 29 771 | — | corto | https://youtu.be/GQi0R93KDZ0 |
| Curiosidad explicada (corto, ES) | MrAnsed23 (158 k, ES) | ¿Por qué está Nacht der Untoten en TranZit? | ×2,03 | 112 632 | 2 165 | 1 min | https://youtu.be/y8YQMlq6JPM |
| **Cambios en Zombies** | The Rabbit Hole (8,4 k subs, EN; mediana de largos 46 406: mucho alcance, NO es chico replicable) | 100 Things CHANGED In COD Zombies | ×1,89 | 87 584 | 2 579 | 92 min | https://youtu.be/qopC3DjzwPc |
| Secretos de Zombies (tierlist) | FlapixTV (146 k, FR) | Tierlist de los 62 secretos de Zombies | ×2,03 | 17 701 | 412 | 57 min | https://youtu.be/pQGLk2TUUng |
| **«Saber raro» de Zombies (formato)** | zKarma (15,4 k, ES) | ¿De qué están hechas las BEBIDAS de Zombies? (3 cortos en una semana) | ×6,08 / ×2,61 / ×1,76 | 109 k / 47 k / 32 k | 16 k / 25 k / 6,5 k | < 1 min | https://youtu.be/5LcAy36JQoM · https://youtu.be/CLsAOGqk1sU · https://youtu.be/0EjyQzQhxrY |
| «Saber raro» de Zombies (formato) | zKarma (ES) | Secretos de los maniquíes de Nuketown | ×6,05 | 108 565 | 11 221 | 1,4 min | https://youtu.be/6IPuNfrqYg4 |
| Zombies, un juego | zKarma (ES) | Platinar Infinite Warfare Zombies fue MASOQUISMO | ×5,33 | 170 612 | 4 411 | 34 min | https://youtu.be/B_Po4prLvKU |
| Zombies, un juego | zKarma (ES) | El platino de Advanced Warfare Zombies | ×4,57 | 146 170 | 25 546 | 27 min | https://youtu.be/lhAnDLvj7EU |
| Ranking «del PEOR al MEJOR» | zKarma (ES) | Zombies · mapas · ARMAS ESPECIALES (14-dic) | ×3,41 / ×2,73 / ×1,51 | 109 k / 87 k / 48 k | 2 237 / 2 745 / 17 354 | 20-30 min | https://youtu.be/g7NWyprNIfA · https://youtu.be/OWRg7XSQCIw · https://youtu.be/qbWhHpeZvcw |
| Ranking de personajes | J. NARANJITO (83,5 k, ES) | Todos los villanos de CoD de peor a mejor | ×5,40 | 51 934 | 4 018 | 29 min | https://youtu.be/Blwyq_PAOcU |
| MW4, ensayo de campaña | J. NARANJITO (ES) | El final de MW4 canonizó el de MW3 | ×9,36 | 90 077 | 2 579 | 10 min | https://youtu.be/ftSlb1f1RQM |
| Polémica | J. NARANJITO (ES) | Verdades incómodas de Call of Duty | ×4,73 | 45 525 | 1 472 | 23 min | https://youtu.be/rBeRBK8JNuU |
| MW4, personajes | J. NARANJITO (ES) | Hadir y Archer · Ghost (14-dic) · redención de Price | ×2,82 / ×2,48 / ×2,24 | 27 k / 24 k / 22 k | 2 730 / 8 163 / 441 | 11-27 min | https://youtu.be/v2Ie7SlufDs · https://youtu.be/ZZ01lNoE8WM · https://youtu.be/H9p_O77QlwU |
| MW4, personaje (corto) | Jaewoo (9,4 k, EN, chico) | ¿Por qué Ghost usa la máscara de calavera? · ¿Makarov ganó en MW4? | ×5,66 / ×4,47 | 391 k / 309 k | 9,3 k / 5,5 k | 0,5 min | https://youtu.be/aEsKkKJMh0A · https://youtu.be/PwxrnCKKXhA |
| MW4, mecánicas ocultas (corto) | CODRITH (188 k, EN) | El retrato · el comandante Ri | ×13,42 / ×4,16 | 4,8 M / 1,5 M | 83 k / 26 k | < 1 min | https://youtu.be/4MhpF3HiQZI · https://youtu.be/NOdPS1qQ2Oo |
| MW4, secretos (falso hueco: ya hecho) | Inkslasher (1,19 M, EN) | Secretos de la campaña de MW4 | ×5,49 | 425 195 | 7 211 | 25 min | https://youtu.be/ViJ6PJqh5As |
| DMZ, salas secretas | Doughnuts (173 k, EN) | 10+ SECRET ROOMS in DMZ (15-dic) | ×2,54 | 56 015 | 29 901 | 25 min | https://youtu.be/HS5RmKqseCw |
| Recopilación (no replicable) | Noble4Games (51,5 k, ES) | Ghost reaccionando a las muertes… | ×15,13 | 204 524 | 3 661 | 17 min | https://youtu.be/ELXvnHOnav8 |

- **«Misterios SIN RESOLVER» NO es señal de tema (corregido el 17-dic):** en la pasada en inglés solo BlackOpsAmazing lo trae, y solo
  despegó el de UN mapa (Der Riese ×2,38); sus videos de misterios de toda la saga rinden en su mediana o debajo (×0,99, ×0,75, ×1,01), y
  «Treyarch Never Explained…» de VsLon da ×1,06. Se buscó un 2.º canal con título «unsolved / nobody can explain / never explained» por
  encima de ×1,5 en el crudo: no hay. evanf1997 (×4,74) y Grrudge3 (×1,44) cuentan easter eggs RESUELTOS («la historia del más difícil»,
  «tardó 6 años en encontrarse»): otro ángulo, y evanf1997 es señal de FORMATO («la historia de X», ×4,74 y ×2,73). MrAnsed23 es una
  curiosidad con respuesta. En español: zKarma «¿La CAJA MISTERIOSA es realmente ALEATORIA?» ×0,46. → **Hueco en español con respaldo
  de UN canal (y de un solo mapa)**: respaldo **medio-bajo**.
- **Señales de TEMA (≥ 2 canales):** (1) «Del PEOR al MEJOR» en Zombies (zKarma ×3,41/×2,73/×1,51 y Ray Gun; Grrudge3 EN; FlapixTV FR):
  **tomado en español por zKarma**, que el 14-dic sacó las armas especiales → el tema 3 del 9-dic es falso hueco. (2) Ghost/Price de MW4
  (4+ canales ES y EN): personajes = nuestro eje que peor rinde.
- **Señales de FORMATO (un canal que repite):** zKarma, «saber raro» de Zombies en corto (bebidas ×3 en una semana, maniquíes ×6,05);
  **no hay largo en español** de «qué hay detrás de cada bebida». J. NARANJITO, ensayo largo de la campaña de MW4 (×9,36, ×4,73…).
  evanf1997, «la historia de X» de Zombies en largo (×4,74 y ×2,73).
- **Hueco parcial EN:** «100 Things CHANGED In COD Zombies» (The Rabbit Hole ×1,89; 8,4 k subs pero mediana de largos de 46 406, o sea,
  canal de mucho alcance, no «chico replicable»): un solo canal; es primo directo de nuestro «lo que recuerdas mal».
- **Fuera de fórmula:** salas secretas de DMZ (Doughnuts ×2,54, 29,9 k/día; en español solo cortos de llaves de jarskate): exige
  gameplay actual de MW4, no lore; la prueba gratis del 18-21 dic incluye DMZ completo (mw4.gg, sin confirmación oficial vista). Reserva.
- **Ruido:** ALLEN23 ×4,37/×3,53/×2,65 son 276-454 vistas sobre una mediana de 104 (× inflado, no es señal). Sancruje no publicó en 60
  días; Nith, El Gallagher y MikelRid casi solo traen otros juegos (GTA 6, Tarkov, Marvel).
- **Competidores (propuesta, SIN aplicar):** retirar a Sancruje (0 videos en 60 días) → 14 fijos en español. **No** sumar canales en
  inglés como fijos: §R45 pide fijos EN ESPAÑOL del nicho (y la cuenta habría sido 15 + 5 − 1 = 19, no 20). Los de inglés que sirven de
  referencia (Jaewoo `UC5LCYfHUQ8AFvHyjMrXjWtw`, evanf1997 `UCxx7Jc8K3YRtViasIX2M4jA`, BlackOpsAmazing `UCCXAlAMxATj0u6wthJaWtow`,
  Inkslasher `UCfCQLMC4L4oB0sUlYZhaYjQ`, Grrudge3 `UCL0W7q0lGT1i-t_D2ZM4hGA`) van por la vía `busquedas_en` (§ 8, mejora), que no gasta
  lugares de los 25 por corrida de `nucleo/ideas.py`.

### 4. Noticias ≤ 3 días (§R49; CoD es canal de actualidad): una, pero no es nuestra → tema sin fecha
- **Activision devuelve los COD Points que quitó a los dueños del BlackCell de MW4, más 10 saltos de nivel del pase** (MW4 + Warzone):
  **15-dic-2026, hace 2 días** (cuenta oficial de CoD en X según egw.news y Xboxygen; el post no se pudo abrir). Cifras sin cerrar (el
  BlackCell trae 1 100 puntos según soporte de Activision; los descuentos citados van de 200 a 1 000; ni la cifra del error ni el texto
  literal están confirmados). Vistas fuera (EN, comprobadas con `yt-dlp` el 17-dic): WhosImmortal «Call Of Duty ACTUALLY DID The RIGHT
  THING!» 48,2 mil, 15-dic (https://youtu.be/1_CPQCuoCOI) · TheXclusiveAce «They Gave the CoD Points Back & More!» 52,2 mil
  (https://youtu.be/NNQEdGfQ084) · de la retirada (8-dic): Tridzo «COD Points REMOVED From PLAYERS...» 47,9 mil
  (https://youtu.be/T5qbsGTTRgY; canal en inglés, YouTube muestra el título traducido) y AlphaSniper97 46,4 mil
  (https://youtu.be/4edJPSQtghE). Quitadas por no tener fuente: «WhosImmortal 91,8 mil» y «M3RKMUS1C 85 mil» (ese video, «WTF is Call of
  Duty Doing...», 16-dic, no consta que sea de los COD Points). **En español ya la ordeñó Soki** (1,84 M subs; «ACTIVISION se CAGA y
  DEVUELVE los COD POINTS», 15-dic, 14,9 mil, https://youtu.be/9rB3IBGZQtg; y la retirada: 26,6 mil). **Encaje malo**: dinero
  de MW4, no Zombies; el 85 % de nuestras vistas es exploración, no búsqueda de la noticia. → **Solo como dato** dentro de otro video.
- 4+ días o sin fuente oficial, solo como dato: prueba gratis de MW4 18-21 dic (mw4.gg 11-dic, 6 días; sin confirmación oficial vista)
  · Ranked Preseason (11-dic) · T1 Recargada de MW4 (2-dic, 15 d: DMZ PvE, War on Christmas) · T2 sin fecha (estimada 6-7 ene) · CoD
  2027 de Sledgehammer: teaser 3-dic + filtraciones 12-13-dic sin confirmar, ya cubierto por Soki, M3RKMUS1C, Tridzo y WhosImmortal
  · «CoD 2027 sin Zombies» = RUMOR (Vice) · Rex Infernus de BO7 = de hace meses, no es noticia.

### 5. Fórmula del cruce (17-dic)
- **Se queda:** eje **Zombies con TODA la saga** · cuenta regresiva de 20 · **14:30-15:00** · SECUENCIA YT + `mg_cod` + clips reales
  (gameplay puro, §R71) + OST oficial · voz Damián plana · título «Los/Las 20 + MAYÚSCULA del tema + de los Zombies (de Call of Duty)»
  de 44-55 c., la clave en los primeros ~40 · miniatura con sello + objeto icónico · Atlas ≤ 10 % y solo al inicio · **meta de
  suscripción con cifra a la mitad y al cierre** («faltan ~470 para los mil», recalcular el día de la voz) **+ comentario fijado** (en MITOS NO se
  puso: esta vez sí, y se comprueba con `yt-dlp` al salir).
- **Ningún tema gana el cruce con claridad (corregido el 17-dic).** Candidato: **MISTERIOS SIN RESOLVER de los Zombies**, respaldo
  **MEDIO-BAJO**: fuera solo hay UN canal y de UN mapa (BlackOpsAmazing ×2,38, Der Riese); sus misterios de toda la saga rinden en su
  mediana (×0,99 / ×0,75), y evanf1997/Grrudge3 son easter eggs resueltos (otro ángulo); en español no hay largo (hueco). Lo nuestro: el
  eje Zombies de toda la saga (Mandela Zombies ×5,88, ELIMINADAS ×1,62, MITOS ≤ 1,7× BO3 y 19,7 subs/1000), pero **30 MISTERIOS
  (×0,69) es precedente parcial**: 14 de sus 30 puestos fueron misterios de Zombies (los más famosos, varios ya resueltos) hace 5 semanas.
  Por eso el tema 1 solo va si la lista de ≥ 25 candidatos limpios con fuente sale ANTES de `nuevo` (§ 9); si no, el tema 2.
- **UNA variable (si va el tema 1):** el ángulo («lo que recuerdas mal» → «lo que NADIE ha resuelto»). Eje, alcance, número, duración,
  plantilla de título, meta de suscripción y voz quedan como en MITOS, para leerlo contra MITOS a la misma edad (§ 8).
- **Gancho = palanca n.º 1** (meta ≥ 0,64 al 10 %; MITOS 0,598, BO3 0,587): el misterio más fuerte con su imagen en ≤ 10 s, elemento
  nuevo cada 2-3 s, sin presentación. **Cierre = palanca n.º 2** (el último 10 % pierde ≈40 %): el n.º 1 ocupa el último tramo, la
  meta y la pantalla final en ≤ 15-20 s; la pantalla final no trae vistas (18 en 90 d): no gastar el cierre en anunciarla.
- **Urgencia:** el hueco está libre desde el 16-dic 19:07Z (72 h tras MITOS) y la meta convierte como nunca (subs por cada 1000 vistas
  del canal ≈6 → 16,4 del 12 al 17-dic, con las mismas ≈1 300 vistas/día): publicar cuanto antes a las 19:00Z. **Overgear:** nunca «CoD/Zombies está muerto» ni «no lo compres».

### 6. Evitar (17-dic; suma a lo del 9-dic)
- **Un solo juego como alcance** (BO3 cortado ×0,78; H-9dic «sin decidir» por su regla, ✗ por retención; causa probable, no aislada) y el ángulo «cortado» como tema propio. La idea de @sebsstnn («top de
  armas eliminadas/canceladas») y lo cortado de BO1/BO2 (@ArmandoGarcia-c8j) quedan como dato o agradecimiento, no como tema.
- **Personajes** (H-3dic ✗ confirmada: VILLANOS Zombies 0,42× ELIMINADAS a 7 d, ret. 10 % 0,56): Richtofen, Ghost/Price de MW4 (aunque
  despeguen fuera), Crosby de BO2 (@Yahel115-f9e: como mucho, respuesta en la voz).
- **«Del PEOR al MEJOR» de Zombies:** tomado en español por zKarma (armas especiales el 14-dic, mapas, todos los Zombies, Ray Gun).
- **Secretos de la campaña de MW4 / pistas del final / mecánicas ocultas de MW4:** ya hechos en `cod_mw4_secretos` y `cod_protagonistas`
  y en español por J. NARANJITO; lo de CODRITH es corto y en parte ya lo contamos.
- **La noticia de los COD Points como gancho** (2 días, pero Soki la cubrió el 15-dic y no es Zombies) y **«Las decisiones de Activision
  que MATARON a Zombies»**: «MATARON» da el modo por muerto (Overgear y los hechos), y «CoD 2027 sin Zombies» es rumor.
- **Salas secretas de DMZ** como tema: fuera de fórmula (gameplay actual, no lore); solo si algún día se prueba otro universo a propósito.
- **Otra entrega de la familia «recuerdas mal»** (Mandela Zombies 2, MITOS 2): indicio de que decae por entregas (un solo dato firme:
  Mandela 1 → 2 = 0,59× a 7 d; MITOS ≈0,66-0,76× Mandela Zombies sin foto a la misma edad). El tema 2 de § 9 es primo directo: va
  marcado como 5.º de la familia, no como plan B seguro.
- **Repetir puestos ya contados:** los 30 de `cod_misterios` (14 son de Zombies: chicle de Shadows of Evil, Russman, fuego verde de Dead
  of the Night, retratos en sombra de Kino, esfera del Golden Gate, nombre del Hombre Sombra, concierto de IX, calavera con escopetas de
  BO2, Blundell en Morse, voz de Samantha, cara y cifrado de Alcatraz, corazón del castillo y el Easter egg imposible; fuera de Zombies, p. ej., las voces del
  cementerio de Sanctuary y el mensaje de Ironclad), los 20 de
  MITOS (bomba de Buried, cerdo del Pentágono, mono en la ventana, nevera de la granja, ruta B del autobús, Double Tap, Deadshot, Max
  Ammo guardado, escalera y salida secreta de Kino, PhD en Die Rise, mensaje oculto de los mapas, armas fantasma de Der Riese,
  escopeta→Ray Gun, rituales de la caja, perro de la Luna, búnker de Nuketown, teléfonos de Ascension, ronda 162), los de Mandela
  Zombies y ELIMINADAS, y lo de BO3 ya vetado el 9-dic.
- La burla a la «voz IA» (va al usuario) · la corrección de la Thundergun · títulos «parte 2/3», «Cómo acabó/murió REALMENTE» y la
  palabra MISTERIOS sola sobre todo CoD · Atlas > 10 % · cambiar de voz en el mismo video que cambia el ángulo.

### 7. Comentarios (§R18/§R50/§R46; ventana de 10 días; fecha = caducidad en pantalla, UTC; cruzados con `comentarios.usos()` y grep de autores en `videos/`)
**Corregir (comprobar con su fuente ANTES de la voz; si tienen razón: corrección aceptada, con su captura, sin burla):**
- @Soren4BP (`Ugy3VoVtRDswePzSJnp4AaABAg`, **caduca 20-dic**): el corazón del Margwa sí revive a los compañeros (en el 13:36 de BO3
  cortado). El `ESTADO.md` de MITOS lo dejó «sin prueba». Si sale después del 20-dic, solo en la voz.
- @3313884509aht: «¿La mark 2 está en revelaciones???» → pregunta; contestar con fuente si cabe.
- Voz IA: @abrahamcuadras789 (`Ugyv0r464TijZUNupbx4AaABAg`, 10-dic, «Stop the ai slop»; y otro del 4-dic fuera de ventana) → **al
  usuario**: la voz no se cambia sola y la burla a la voz IA está en «Evitar». (@diegolupercio393 y @lopezzinedine1213 son ELOGIOS,
  falsas alarmas del clasificador.)
**Críticas reales para contraburla: 0 (corregido el 17-dic).** Este video lleva MENOS burlas que el mínimo de 2-3: §R18 (5-dic) dice
«pedido o duda = cariño» y «nunca se fabrica un crítico de un comentario inocente». Las únicas críticas de la ventana son las de la voz
IA, que van al usuario. Antes de la voz, otra ronda de `yt comentarios` por si llega una crítica de verdad.
- @JuanRubalcava-z9r (`Ugwg8MsHaJ_QoOLd-cB4AaABAg`, caduca 26-dic; texto real leído con `yt-dlp`): cuenta que en BO1 acuchillar al
  comprar en la caja le daba la ballesta o la Ray Gun, y él mismo duda («nosé si era vrdd o si si es miro»). Es una DUDA, no una crítica →
  **agradecimiento o pregunta con cariño** e ironía ligera a su favor (p. ej. «tu memoria y la de medio planeta»), con el dato del n.º 6
  de MITOS en una línea; sin ridiculizarlo.
**Agradecimientos con remate (≥ 4; todos sin usar y en ventana; como tarjeta dentro del punto, sin anunciar pausa):**
1. @diegolupercio393 ♥2 (`UgzHP3BbrgFClQZyR7N4AaABAg`, caduca 24-dic): «llegué por casualidad… la voz seductora del locutor. Nuevo
   suscriptor» → el locutor contesta halagado; sin tocar el tema IA. El de más ♥ de la ventana.
2. @barF0G (`UgzypAlzc3CEJGCkO5V4AaABAg`, caduca 23-dic): «se vería mejor si se llamara expediente 115» → remate 141 (Task Force 141)
   contra 115 (Elemento 115). (No @JohnOropeza-ky4ow: autor ya citado.)
3. @xJavole (`Ugyoiz_kiP5a22xZBCN4AaABAg`, caduca 23-dic): «pensaba que el canal tenía muchos más suscriptores… el número 441».
4. @eltrapitouwu5424 (`UgwdGA0CMfuzuWpiZHZ4AaABAg`, caduca 25-dic): «El algoritmo me sonrió hoy… suscriptor 501» → «el algoritmo nunca
   sonríe».
5. @ivanr4778 (`UgyyBYao-chjRB5A1vZ4AaABAg`, caduca 26-dic): «llevo semanas viendo… ya somos 520» → semanas de mirón (este, no su otro
   de la IA).
6. @lopezmatias2375 (`UgzRFnM866TilR1V2qB4AaABAg`, caduca 24-dic): «un gran bidé» (por «video»), con cariño, sin humillar; su dato
   (tope de 12 claymores en BO2 Zombies, la 13.ª revienta la 1.ª) solo si se comprueba.
7. @elspiterman-l3j (`UgwAIdog3f7zbqZ_kWB4AaABAg`, caduca 23-dic): el juego se reinició en la ronda 40 antes del ritual y el video del
   amigo «se le borró» → «la prueba que siempre se borra» (encaja con el tema 1).
8. @MxReMex: UNO solo, mejor `UgwwNpEJO0RVaVE5qzZ4AaABAg` (15-dic, los sonidos de las cabinas de cuerpos en Verrückt).
- Reservas: @lopezzinedine1213 (`Ugxv-HjjFW67QZyAhwd4AaABAg`, pronunciación del alemán; su anécdota de Five y el Nacht «extendido»,
  comprobar) · @fernandofrancopereagarcia7706 (`Ugw_HJJXSNCF7Cs2FvN4AaABAg`, Salazar en «Odysseus» de BO2; comprobar en wiki) ·
  @LCMendez-n1v (`Ugzv4BHJsHZgBBxcV8t4AaABAg`, caduca 19-dic, la SKS en MW2). @soloalaya no: su remate se parece al de
  @miuthugam3rotv739 (usado en MITOS).
- **Promesa pendiente (la hizo la VOZ del cierre de MITOS, no un comentario fijado):** «si te suscribes, deja tu número en los
  comentarios… los mejores salen en el siguiente» (`cod_mitos_zombies/guion.py` l. 235). El comentario fijado NO se puso (`yt-dlp`
  17-dic: 0 fijados y 0 del canal entre los 24). Números recibidos: 441, 442, 452, 467, 471, 501, 520 → cumplirla con 2-3 de ellos (los
  n.º 3, 4 y 5 de arriba) junto a la meta («de 441 a 532 en cuatro días; faltan ~470», recalcular el día de la voz).
- **Para el tema 1, comprobar antes de usar:** @AshleyVT92 (`UgzxENj9HdVXErZM-gJ4AaABAg`): un jefe secreto en Kino si disparabas a las
  cajas eléctricas en orden. Sin prueba = pregunta o agradecimiento, nunca puesto (§R46).
- **Ideas de espectadores (no tema):** @AlexE.ElliottCaldentey (mitos del multijugador; otro universo, sin señal de fuera medida) ·
  @sebsstnn ♥1 y @ArmandoGarcia-c8j (cortado; ver «Evitar») · @lisperoza y @SargentoCaboose (autores ya citados: solo como dato).
**Fuera (§R46: ya usados o autor ya citado):** @darkscavenger313, @JohnOropeza-ky4ow, @lisperoza, @IJNLoverraa, @user-Geo_INFNT,
@miuthugam3rotv739, @ericlh2756, @SargentoCaboose, @syphonfilterseductiongamep9304, @rhp664, @LuisArturoAngulo, @v5x777cod_rdr_fan0,
@christianbarrios2276 (efecto Manuela, usado en bo3_cortado) · ids ya usados: @ricardoarias5563, @YeroviUrenoDelgado,
@DavidLoredoMartinez, @Eldelosbonais38, @danielzunigazaragoza2382, @aronchavi9004, @emiliosieck6429, @titeritorealg8554,
@operacionandroid5345, @urielromero5532. La lista de § 7 del 9-dic queda vieja (casi toda se usó en bo3_cortado).
**Antes de la voz:** `fab.py yt repetidos <v>` y otra ronda de `yt comentarios` si el video sale después del ~20-dic.

### 8. Hipótesis (lecturas de hoy y la siguiente; misma edad, base nombrada)
**Lecturas del 17-dic:**
- **H-3dic ✗ CONFIRMADA:** VILLANOS Zombies ≈2 260 a 7,0 d (interpolado entre 2 162 a 5,28 d y 2 306 a 7,77 d) = **0,42× ELIMINADAS**;
  ret. 10 % 0,56 → personajes a «Evitar», firme.
- **H-9dic = SIN DECIDIR por la regla registrada; ✗ por la retención.** BO3 cortado 3 150 a 7,09 d = 0,58× ELIMINADAS en bruto. La
  regla del 9-dic pedía, para ✓, índice ≥ 1,42 **y** ret. 10 % ≥ 0,62, y para ✗, índice < 0,89: dio índice 9,1 (3 150 / 346 al día) y
  ret. 0,587 → ni ✓ ni ✗. Se lee ✗ solo por la retención (0,587 < 0,62). **Cambio de método HACIA ADELANTE** (no reescribe esta
  lectura): el índice se infla cuando el canal se enfría (el resto del canal cayó de 3 049 a ≈346/día), así que desde hoy se mide en bruto
  a la misma edad contra la base nombrada, con la temperatura del canal como contexto, no como divisor. MITOS (≤ 1,7× BO3 a la misma
  edad) es **compatible** con que pese el alcance de un juego + el ángulo «cortado», pero no lo separa: cambió también la hora (16:00Z →
  19:07Z), la temperatura y la meta de suscripción.
- **H-MW2:** no se corrió (sin video).
- **H-gancho ✗ en los dos nuevos:** BO3 0,587 / 0,21 · MITOS 0,598 / 0,206 (meta 0,64 / 0,25). Sigue abierta.
- **Meta de suscripción ✓ (señal fuerte, un solo video):** MITOS 19,7 subs/1000; el canal, de ≈4,4-7,2 a 16,4 subs por cada 1000
  vistas con las mismas ≈1 300 vistas/día. Vino con la meta en la VOZ (mitad y cierre) y **sin** comentario fijado (no se puso).
**Pendientes con fecha:**
- **H-MITOS (lectura el 20-dic ≈19:07Z, 7 d):** contra ELIMINADAS 5 399 a 7 d. ✓ si ≥ 1,0× → «lo que recuerdas mal» + toda la saga
  queda como el patrón de la casa; proyección hoy ≈1,05-1,15×.
- **H-17dic (el tema que salga de § 9; respaldo medio-bajo en los dos):** «el ángulo hermano (tema 1) / el 5.º de la familia (tema 2)
  rinde como MITOS».
  ✓ si a 7 d ≥ 0,8× MITOS a 7 d **y** ret. 10 % ≥ 0,62. Tema 1 ✓ → «sin resolver» entra como 2.º ángulo del eje (rotar con «recuerdas
  mal» y «nunca viste»); ✗ (< 0,5× MITOS) → el eje vive de «recuerdas mal» y el siguiente es el tema 2. Tema 2 ✓ → la familia aguanta
  una 5.ª entrega con mecanismo comprobable; ✗ → la decaída por entregas pasa de indicio a dato (2.º dato firme) y se cierra la familia
  por un tiempo. Entre 0,5× y 0,8×: sin decidir, y se anota la temperatura del canal (vistas/día del resto, suma por video).
- **H-meta (cada video):** subs/1000 ≥ 10 → la meta con cifra se queda; anotar si el comentario fijado se puso (MITOS: NO; si el
  siguiente lo lleva y sube de 19,7, el fijado suma).
- **H-gancho (todos):** ret. 10 % ≥ 0,64 y al final ≥ 0,25.
- **Mejora (R05):** que `nucleo/ideas.py` acepte `busquedas_en` (pasada en inglés aparte, sin gastar lugares de competidores) y marque
  solo los huecos en español; y que `yt metricas` guarde la suma por video del resto del canal para leer la temperatura sin cuentas a mano.

### 9. Los 3 temas (orden CONDICIONADO; hueco libre desde el 16-dic 19:07Z; publicar cuanto antes a las 19:00Z). Ninguno es noticia.
> **Corregido el 17-dic:** ningún tema tiene señal de TEMA en ≥ 2 canales; los tres son de respaldo medio-bajo o bajo. **Regla de
> elección:** el tema 1 va SOLO si la lista de ≥ 25 candidatos con fuente y fecha («¿lo sabía el jugador normal?» + «¿sigue sin resolver
> HOY?») sale ANTES de `nuevo` y deja ≥ 20 limpios, fuera de los 14 de Zombies que ya gastó `cod_misterios` y de los 20 de MITOS. Si no,
> **el tema 2 pasa a recomendado** (no como plan B seguro: es el 5.º de la familia). La lectura H-MITOS del 20-dic también pesa: MITOS
> ≥ 1,0× ELIMINADAS a 7 d → la familia aguanta y el tema 2 sube.

**1. CONDICIONAL — Los misterios de Zombies que NADIE ha resuelto (toda la saga). Respaldo MEDIO-BAJO.** No es noticia; sin fecha.
- Nuestra: eje Zombies de toda la saga — Mandela Zombies ×5,88, ELIMINADAS ×1,62 (mejor mitad y final de 14-16 min), MITOS ≤ 1,7× BO3 a
  la misma edad y 19,7 subs/1000. **En contra:** 30 MISTERIOS ×0,69 es precedente PARCIAL del mismo tema (14 de sus 30 puestos eran
  misterios de Zombies, los más famosos, y varios ya están resueltos: el cifrado de Alcatraz, IX por el código, el corazón del castillo);
  además cambiaba todo CoD, 30 puestos y 24 min, así que no lo refuta del todo, pero el banco de misterios abiertos sin usar es chico.
- Fuera: **un solo canal y de un solo mapa:** BlackOpsAmazing «Der Riese Still Has Mysteries Nobody Can Explain» **×2,38**, 8-dic
  (https://youtu.be/Kt84Uijjv8g); el mismo canal con misterios de TODA la saga rinde en su mediana: «The Mysteries Black Ops Zombies Never
  Explained» ×0,99 (https://youtu.be/lJx97dyYYUA) y «20 Minutes of Mysteries Hidden in Zombies» ×0,75 (https://youtu.be/2Z1u5C6Un1M). En
  español no hay largo (hueco), y zKarma «¿La CAJA MISTERIOSA es realmente ALEATORIA?» dio ×0,46. evanf1997 ×4,74 y Grrudge3 ×1,44 son
  easter eggs RESUELTOS (otro ángulo, no respaldo de este).
- Variable: el ángulo («recuerdas mal» → «nadie ha resuelto»); todo lo demás igual que MITOS.
- Duración: **14:30-15:00**. Abrir con el misterio más fuerte en ≤ 10 s; el n.º 1 en el último tramo.
- §R46: cada candidato con dos líneas y su fuente: «¿lo sabía el jugador normal?» (no: hace falta archivo, beta, entrevista, datamine o
  debate de la comunidad) y «¿sigue sin resolver HOY?» (fuente con fecha). Fuera los easter eggs que se resuelven jugando y todo lo ya
  contado (§ 6). No rellenar con misterios ya contados ni bajar a 15 (cambiaría otra variable).
- Títulos (número al inicio, §R08; pasan `revisar_titulo`): **«Los 20 misterios de los Zombies que NADIE ha resuelto» (53)** · «Los 20
  ENIGMAS de los Zombies de Call of Duty» (45; la plantilla ganadora exacta) · «Los 20 misterios SIN RESOLVER de los Zombies de CoD» (51).
- Miniatura: sello «SIN RESOLVER» o un «?» enorme sobre un objeto icónico de Zombies que no sea la Ray Gun de MITOS (p. ej. el Pack-a-Punch
  o la caja misteriosa), nunca un personaje.
- Comentarios del tema: @elspiterman-l3j (la prueba que se borra) y @AshleyVT92 (solo si se comprueba).
**2. Las 20 cosas que CAMBIARON en los Zombies sin que lo notaras (versiones, ports y remakes). Respaldo MEDIO-BAJO; 5.º video de la
familia «recuerdas mal».** No es noticia; sin fecha. Pasa a recomendado si el tema 1 no junta 20 limpios.
- Nuestra: Mandela Zombies ×5,88 — varios de sus puestos eran justo cambios entre versiones (Rebirth, el filtro en blanco y negro, el avión
  del primer mapa) — y MITOS. Es la familia que más gana, **y su riesgo es el mismo**: para el espectador vuelve a ser «lo que recuerdas
  distinto». Indicio de decaída por entregas: Mandela 1 → 2 = 0,59× (único dato firme); MITOS ≈0,66-0,76× Mandela Zombies.
- Fuera: The Rabbit Hole «100 Things CHANGED In COD Zombies» **×1,89** (8,4 k subs pero mediana de largos de 46 406: mucho alcance, no
  es fácil de copiar; 92 min; https://youtu.be/qopC3DjzwPc). Un solo canal, en inglés → hueco en español.
- Variable: el mecanismo del ángulo (recuerdo falso → cambio REAL comprobable entre versiones: el original contra Rezurrection, Zombies
  Chronicles, los remakes de BO4, consola contra PC o Wii). Eje y alcance, iguales.
- §R46: cada puesto con la versión concreta que cambió (parche, port, remake) y la prueba en video de las dos versiones; nada que se vea
  en la primera partida. Excluir los de Mandela Zombies (Rebirth, filtro, avión, golpes con Juggernog, Quick Revive, puente de TranZit,
  Tombstone…) y ELIMINADAS (Fire Sale de Samantha, TranZit sin lava, jingle de Juggernog).
- Duración: 14:30-15:00. Títulos (número al inicio; pasan `revisar_titulo`): **«Los 20 CAMBIOS de los Zombies de Call of Duty» (45)** ·
  «Las 20 cosas que CAMBIARON en los Zombies y no notaste» (54).
- Miniatura: el mismo objeto en dos versiones (antes / después) con sello «CAMBIÓ», no un personaje.
**3. Los 20 secretos de las BEBIDAS de los Zombies (las perks de toda la saga) — apuesta de formato, respaldo BAJO.** No es noticia.
- Nuestra: eje Zombies; las perks salen en nuestros ganadores (MITOS p10, p13, p14; Mandela Zombies p6, p10, p11, p15; ELIMINADAS p19,
  p20) — prueba que el público las reconoce, y también que media lista ya está contada.
- Fuera: zKarma «¿De qué están hechas las BEBIDAS de Zombies?», 3 cortos en una semana **×6,08 / ×2,61 / ×1,76**
  (https://youtu.be/5LcAy36JQoM · https://youtu.be/CLsAOGqk1sU · https://youtu.be/0EjyQzQhxrY) y los maniquíes de Nuketown ×6,05
  (https://youtu.be/6IPuNfrqYg4) = señal de FORMATO de un canal (español), no de tema en ≥ 2 canales; **no hay largo en español**.
  Riesgo: zKarma puede sacarlo en largo antes.
- Variable: el alcance (toda la saga → un sistema que cruza toda la saga: las bebidas). Ojo: achicar el alcance es lo que probablemente
  hundió a BO3 (lectura no aislada).
- §R46: solo lo que no se ve jugando (lore de los archivos/terminales, datos de la beta o del código, entrevistas de los compositores,
  bebidas descartadas con prueba); fuera lo ya contado arriba y la mecánica de cada perk.
- Duración: 14:30-15:00. Títulos (número al inicio; pasan `revisar_titulo`): **«Los 20 secretos de las BEBIDAS de los Zombies de CoD»
  (52)** · «Las 20 BEBIDAS de los Zombies y sus secretos» (44).
- Miniatura: una lata/botella icónica (Juggernog) con sello «SECRETO», sin personaje.
**Reserva (fuera de fórmula, solo como prueba de universo a propósito):** salas secretas de DMZ con la prueba gratis del 18-21 dic
(Doughnuts ×2,54, https://youtu.be/HS5RmKqseCw; en español solo cortos); cambia universo y formato a la vez → no por ahora.


---

# Historial (fórmulas anteriores; no se borran)

## Nota 12-dic-2026 (la fórmula del 9-dic sigue; `yt metricas cronicas_cod 90` del 12-dic, `ideas` del 9-dic aún vigente < 7 días)
- Canal: 421 subs (Studio 6-dic: 420/1 000 y 3 040/4 000 h → el muro para monetizar son SUSCRIPTORES; gana ~6 subs/1 000 vistas).
  BO3 cortado (jw-mbSLdx34): 1 998 vistas a ~1,8 d (lectura H-9dic a los 7 d, ≈17-dic). Análisis Studio 11-dic (sesión madre): CTR 6,2 %
  y 7:32 de media del último = bien; el tema BO3 es más chico que Mandela Zombies.
- Decisión del usuario (12-dic): Zombies con la fórmula de Mandela Zombies + ELIMINADAS; nada de personajes. Ángulo elegido con datos:
  **MITOS que todos creímos** (= «lo que recuerdas mal», el que más gana, sin «parte 2»). Fuera: ttzach123 «I Busted 40 Myths» 153 k ·
  MrTLexify «Busting 40… Myths» 300 k · The Rabbit Hole «35 OG Zombies Myths We ALL Believed» 39 k (8,4 k subs) · JuggerWicho (ES)
  «Top 5 teorías falsas» 298 k (viejo) · TEHnewREGO (ES) solo cortos → sin largo reciente en español. Video `cod_mitos_zombies`.
- En cada video desde ahora: la meta de suscripción con cifra («faltan ~580 para los mil») a la mitad y al cierre, sin anunciar pausa,
  + comentario fijado con la meta; pantalla final al mejor video (Mandela Zombies).

## Fórmula del 9-dic-2026 (historial; la sustituye la del 17-dic) — investigación del 2026-12-09 (RGC §R45: lo nuestro × el mundo abierto; corregida el mismo día)
> **ATLAS CASI FUERA (el usuario, 9-dic-2026; RGC §R64):** el Kit Atlas no encaja con Expediente 141: como máximo el 10 % del video y SOLO al inicio (todo dentro del primer 30 %); el resto, clips reales + MG del canal. Lo revisan solos `fab.py <v> chequeo`, `fab.py <v> mapa` y `nucleo/atlas3d/chequeo.py`.

Fuentes: `yt metricas cronicas_cod 90` (`canales/metricas/cronicas_cod_2026-12-09.json`, 10-dic 01:43Z) + las 8 fotos de métricas
(9-nov → 10-dic) **interpoladas a la misma edad** con la hora real de `publicados` · curvas al 1 % de
`canales/metricas/ret_comentarios_cronicas_cod.json` (30-nov, 8 videos) · `ideas cronicas_cod --actualizar` (hoy, ≈851 de cuota;
`canales/metricas/ideas/cronicas_cod.md`) + `canales/metricas/ideas/cronicas_cod_fuera_2026-12-03.json` + 9 búsquedas extra (6 ES,
3 EN; ≈1 000 de cuota) + 6 búsquedas `yt-dlp` del 9-dic para la corrección (lo cortado fuera de Zombies y BO3 en español; crudos de
todo esto en el scratchpad de la sesión, no versionados) · `yt comentarios cronicas_cod` (112 de 21 días, 2 nuevos desde el 8-dic) ·
búsqueda web 6-9 dic.
**Sin datos de:** Nexlev y vidIQ (no cargados en la sesión), impresiones/CTR/tráfico por video (la herramienta no los trae: no se
separa miniatura de tema), el blog oficial de CoD (ECONNRESET, como el 3-dic) y los × de los videos de fuera hallados con `yt-dlp`
el 9-dic (solo vistas, fecha y subs; sin mediana de su canal).
**Corrección del 9-dic (revisión de la propuesta):** cifra de vistas/día rehecha con la suma por video; «mejor curva» corregida;
@alexmaker261 y @darkscavenger313 recolocados; H-9dic replanteada con el canal frío; tema 3 de MW4 retirado (repetía lo nuestro) y
cambiado por lo cortado de Modern Warfare 2 (2009); pruebas de fuera depuradas (fechas, formato y doblaje).

### 1. Lo nuestro (401 subs; 90 d: 65 266 vistas, 43,8 % visto, 7:02 de media)
- **El canal se enfría por no publicar:** vistas/día por **suma de lo que sube cada video** entre fotos: ≈3 900 (29-nov 15:33Z →
  3-dic 14:23Z) → ≈2 020 (→ 9-dic 04:58Z) → **≈650 en las últimas ~21 h** (559 vistas en 20,75 h). El contador público del canal va
  atrasado y marca menos (3 601 → 2 391 → 451): no se usa para medir. Subs/día (contador público, exacto por debajo de 1 000):
  23,5 → 13,6 → 4,6. **5,3 días sin video** (ciclo de 3 d; hueco libre desde el 7-dic 19:05Z). Hoy, por video: Mandela Zombies
  ≈317/día, VILLANOS Zombies ≈90, ELIMINADAS ≈64, Mandela 1 ≈57 (el resto ≤ 34).
- Público: ≈98 % hombres (25-34 55 %, 18-24 29 %); MX 44 %, AR 10, CO 7,7, ES 7,4, CL 6,1; móvil 45 %, **tele 32 %**, escritorio 22 %.
- Tráfico: **exploración 85,3 %**, sugeridos 10,0 %, otros 1,5 %, página del canal 1,4 %, **búsqueda 0,5 %**; solo el 2,3 % de las
  vistas son de suscriptores → el canal vive de que YouTube lo empuje; el gancho y la miniatura mandan, la búsqueda no.
- Retención por segundos (mediana de las curvas al 1 % de 8 videos, `ret_comentarios_cronicas_cod.json` del 30-nov; sin ELIMINADAS
  ni VILLANOS Zombies): 0,755 a 30 s, **0,642 a 1 min (se va el 36 %)**, 0,456 a 5 min. Por fracción (mediana de los 10 de la foto
  del 9-dic): 0,627 al 10 %, 0,41 a la mitad, 0,352 al 90 %, **0,203 al final: el cierre pierde el 42 % de lo que quedaba**.
  ELIMINADAS: **la mejor retención a la mitad entre los de 14-16,5 min (0,466), empatada con Mandela 3 (0,465)**; al 10 % está en la
  media (0,641 contra la mediana 0,627; por encima, Mandela 2 0,671 y Mandela 3 0,642).
- Búsquedas sin video nuestro (1-4 vistas; solo desempate): Die Maschine/Cold War Zombies 4 · «evolution call of duty» 3 · BO7
  Zombies 3 · MW3 2 · Extinction 2 · Advanced Warfare 1 · MW1 1 · Reznov 1.

### 2. Registro (× sobre la mediana; R11 y `docs/que_funciona.md`)
«× a 7 d» = contra la mediana a 7 d de los 9 maduros (4 088). «× total» = contra 5 668 (mediana del informe `ideas`; edades distintas).
| Video (dur.) | Variable probada | A 7 d | × a 7 d | × total | % visto | Ret. 10 % | Subs/1000 | Com./1000 | Lectura |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 25 SECRETOS de MW4 (17:00) | arranque, canal en 0 | 103 | ×0,03 | ×0,70 | 49,6 | 0,668 | 4,3 | 0,8 | sin público aún |
| 20 EFECTOS MANDELA (14:21) | tema Mandela | 6 881 | ×1,68 | ×2,27 | 39,3 | 0,593 | 2,3 | 1,3 | el tema despega |
| 30 MISTERIOS (24:11) | largo y genérico | 759 | ×0,19 | ×0,44 | 56,7 | 0,707 | 4,4 | 1,2 | retiene, no empuja |
| Mandela 2 (15:27) | parte 2 | 4 088 | ×1,00 | ×1,00 | 42,6 | 0,671 | 7,1 | 1,1 | 0,59× la parte 1 |
| Cómo murió cada villano (17:32) | personajes de campaña | 5 295 | ×1,30 | ×1,05 | 39,9 | 0,582 | **10,1** | 1,5 | convierte |
| Mandela 3 + Turbo (16:36) | parte 3 + intruso | 2 023 | ×0,49 | ×0,41 | 46,1 | 0,642 | 2,6 | 4,3 | cansancio |
| **MANDELA de los Zombies (15:30)** | universo Zombies | 13 278 | **×3,25** | **×4,05** | 42,2 | 0,614 | 5,0 | 1,7 | **el eje gana** |
| Cómo acabó cada protagonista (16:28) | personajes, 2.ª vez | 1 274 | ×0,31 | ×0,24 | 37,5 | 0,546 | 0,7 | 6,7 | falla |
| 20 cosas ELIMINADAS de Zombies (14:44) | «lo que nunca viste» | 5 399 | ×1,32 | ×1,07 | 47,0 | 0,641 | 6,0 | 4,7 | 0,41× Mandela Zombies |
| 20 VILLANOS de los Zombies (15:07) | personajes de Zombies (+4 tomas Atlas) | ≈2 300* | ≈×0,56 | inmaduro | 42,3 | **0,543** | 8,3 | 7,4 | **H-3dic va a ✗** |

\* Proyección: 2 162 a 5,28 d al ritmo de ~90/día. A 5,25 d: ELIMINADAS 4 545, Mandela Zombies 8 787, mediana 3 503 → VILLANOS
Zombies = **0,48× ELIMINADAS**, 0,25× Mandela Zombies, 0,62× la mediana a la misma edad. **Con el canal frío descontado** (vistas a
5,25 d ÷ vistas/día del resto del canal en su semana, suma por video sin el nuevo: ELIMINADAS 4 545 / 3 049 = 1,49; VILLANOS 2 160 /
1 649 = 1,31) queda en ≈0,88× ELIMINADAS. El «resto del canal» es sobre todo la caída natural de Mandela Zombies, así que el ajuste
no es limpio: la parte de canal frío no se puede separar del todo del tema flojo.

**Lectura:**
- **Gana el saber oculto de Zombies** (Mandela Zombies ×3,25, ELIMINADAS ×1,32). Fallan lo genérico de todo CoD (MISTERIOS ×0,19),
  las partes repetidas (Mandela 2 = 0,59× la parte 1; la 3 ≈0,29×) y **los personajes por segunda vez** (Protagonistas ×0,31,
  VILLANOS Zombies ≈×0,56). Ángulos: «lo que recuerdas mal» > «lo que nunca viste» > «cómo acabó cada uno».
- **Personajes = peor gancho del canal** (ret. 10 % mediana 0,546 contra 0,642 del resto), aunque convierten (10,1 y 8,3 subs/1000).
  Esto se sostiene aunque el ×0,48 de VILLANOS Zombies baje con el canal frío descontado.
- **La racha de Zombies cae en serie**, como Mandela 1→2→3: Mandela Zombies → ELIMINADAS (0,41× a 7 d) → VILLANOS Zombies (0,48× de
  ELIMINADAS a la misma edad; ≈0,88× descontando el canal frío). **No se separa** si es cansancio de tres Zombies seguidos, tema más
  flojo o canal frío; VILLANOS Zombies además fue el único con Atlas 3D (otra variable mezclada). → El cansancio de Zombies solo lo
  separa un video que cambie de universo con el mismo ángulo (tema 2 de § 9), no otro Zombies (ver § 8).
- **Títulos:** «Los/Las 20 + MAYÚSCULA + de los Zombies de Call of Duty» gana con MANDELA y ELIMINADAS y falla con VILLANOS: la
  plantilla no carga sola, carga la palabra del tema. Fallan «parte 2/3», «Cómo acabó/murió REALMENTE…» y lo genérico. El largo
  no separa (ganadores 48-54 c., perdedores 42-54); lo que sí pide `docs/publicacion.md` § TÍTULOS: la clave en los primeros ~40.
- **Miniaturas (sin CTR, solo patrón):** ganan concepto con sello + objeto icónico («NUNCA PASÓ» con Shisa y Ray Gun; sello ELIMINADO
  con la Torre Eiffel); flojas = centradas en un personaje oscuro (Price K.I.A., Monty «POR UNA PIZZA»).
- **Duración:** todo lo que gana dura 14:21-15:30, pero VILLANOS Zombies (15:07) falló dentro de la ventana → **la duración no rescata
  un tema flojo**; se queda 14:30-15:30 por defecto. Lo largo retiene y no empuja (MISTERIOS 24 min: 56,7 % visto, ×0,19).

### 3. Lo de fuera (× = vistas ÷ mediana del canal, del informe `ideas` del 9-dic o del JSON del 3-dic; **ventana 60 días = desde el 10-oct**; lo más viejo va marcado)
| Señal | Canal (subs, idioma) | Video | × | Vistas | Dur. | Enlace |
|---|---|---|---:|---:|---:|---|
| Zombies, historia/ranking | zKarma (12,3 k, ES) | Jugué TODOS los COD Zombies para descubrir cuándo MURIÓ la saga | ×15,1 | 541 546 | 24 min | https://youtu.be/6h_jejYgF7I |
| Zombies, ranking | zKarma (ES) | Clasifiqué TODOS los COD ZOMBIES del PEOR al MEJOR | ×2,68 | 96 172 | 27 min | https://youtu.be/g7NWyprNIfA |
| Zombies, ranking | zKarma (ES) | Clasifiqué los MAPAS de COD ZOMBIES del PEOR al MEJOR | ×2,04 | 73 047 | 30 min | https://youtu.be/OWRg7XSQCIw |
| Zombies, ranking (corto) | zKarma (ES) | Todas las Ray Gun de peor a mejor (9-dic) | ×4,61 | 24 211 (informe) | corto | https://youtu.be/gKzAVEg8d-Q |
| Zombies, un juego | zKarma (ES) | Platinar INFINITE WARFARE Zombies fue MASOQUISMO | ×4,05 | 145 253 | 34 min | https://youtu.be/B_Po4prLvKU |
| Zombies, cambios | The Rabbit Hole (8,4 k, EN) | 100 Things CHANGED In COD Zombies | ×1,84 | 84 198 | 92 min | https://youtu.be/qopC3DjzwPc |
| Ranking de **personajes** (no de formato) | J. NARANJITO (83,4 k, ES) | Todos los Villanos de Call of Duty de Peor a Mejor (4-dic) | ×4,51 | 43 296 | 29 min | https://youtu.be/Blwyq_PAOcU |
| MW4, final | J. NARANJITO (ES) | El Final de MW4 Canonizó el Verdadero Final de MW3 (12-nov) | ×9,3 | 89 092 | 10:19 | https://youtu.be/ftSlb1f1RQM |
| MW4 / Price | J. NARANJITO (ES) | Hadir trató de Advertirnos sobre Archer y el Capitán Price (7-dic) | ×1,83 | 7 832/día | — | https://youtu.be/v2Ie7SlufDs |
| MW4 / Price | J. NARANJITO (ES) | La Redención Perfecta… Capitán Price MW4 | ×2,16 | — | 27 min | https://youtu.be/H9p_O77QlwU |
| MW4, resumen | El Gallagher (128 k, ES) | Resumen de la historia de MW4 | ×1,35 | — | 10 min | https://youtu.be/LKxssajTEfY |
| MW4, **muerte de personaje** (corto) | Noble4Games (49,7 k, ES) | La Muerte del Capitán Price (19-oct) | ×3,34 | 505 719 | 46 s | https://youtu.be/z0giHWWgAD0 |
| MW4, **formato muertes** («cómo acabó cada uno») | BEQA (92 k, EN) | Task Force 141 ALL Members Death Scenes (18-oct) | ×33,1 | 2 814 150 | 35:18 | https://youtu.be/w1-ypky5MPE |
| MW4 | Inkslasher (1,19 M, EN) | Ending Explained | ×6,76 | — | 45 min | https://youtu.be/rMoXpMc-FNs |
| Secretos MW4 | Inkslasher (EN) | All The Secrets You Missed In The MW4 Campaign! | ×5,52 | 423 841 | 25 min | https://youtu.be/ViJ6PJqh5As |
| Secretos MW4 (corto) | El Gallagher (ES) | EL DETALLE MAS HUMILLANTE DE MW4 | ×1,72 | 588 108 | corto | https://youtu.be/iOvjHQMTxeo |
| Polémica | J. NARANJITO (ES) | Verdades Incómodas de Call of Duty que Nadie Acepta | ×4,72 | 45 178 | 23 min | https://youtu.be/rBeRBK8JNuU |
| Polémica | MikelRid (ES) | ¿QUÉ TAN MALO FUE BLACK OPS 6? | ×1,29 | — | — | https://youtu.be/C-9O_u2PSAw |
| Cortado de BO3, en ventana | The Ozzy Lobby (1 k, EN; mediana ≈2 900) | Der Eisendrache (31-oct) · Zetsubo (9-nov) · Gorod Krovi (15-nov) Cut Content | ×6,2 · ×4,7 · ×3,8 | 17 964 · 13 671 · 11 037 | — | (JSON del 3-dic) |
| Cortado de BO3, **fuera de los 60 d** | The Ozzy Lobby (EN) | Shadows of Evil Cut Content (27-sep, 73 d) / BO3 Zombies Cut Content (5-oct, 65 d) | ×23,4 / ×4,9 | 67 921 / 14 167 | 21:36 / — | https://youtu.be/LEhXKgjxxHo · https://youtu.be/75VMJ0nU5yU |
| Cortado de BO3 en español | Reish (ES) / Zombie Zero (ES) | 5 ELEMENTOS ELIMINADOS DE BLACK OPS 3 (2016) / TODO LO QUE OCULTA SHADOWS OF EVIL (2023) | — | 52 158 / 377 | 3:07 / 6:58 | https://youtu.be/MoQU-EIfJ5I · https://youtu.be/0G2ACLAXFuE |
| Cortado fuera de Zombies, EN | SleeperAgent + Fellow (EN) | What Was Removed From Modern Warfare 2? (12-jun-2026) | sin × | 106 262 | 18:21 | https://youtu.be/KdznN-Wa40g |
| Cortado fuera de Zombies, EN | Fellow (7,65 k, EN) | Uncovering Black Ops 2's Lost Content (17-may-2026) | sin × | 175 564 | 29:02 | https://youtu.be/TOV_dMhs9Rw |
| Cortado fuera de Zombies, EN | Inkslasher (1,19 M, EN) | The Deleted Modern Warfare Missions Change Everything! (feb-2025) | sin × | 259 603 | 16:49 | https://youtu.be/ABVVGhK_ZHE |
| Cortado fuera de Zombies, ES | Zephyr (328 subs, ES) | El contenido descartado de Call of Duty 4 (31-dic-2025) | sin × | 9 046 | 30:33 | https://youtu.be/zSyz2Sksg-8 |
| Cortado fuera de Zombies, ES | J. NARANJITO (ES) | La VERDAD del CONTENIDO ELIMINADO de MODERN WARFARE (2019; 10-mar-2025) | sin × | 13 055 | 15:57 | https://youtu.be/uEaScaMK3DA |
| Cortado fuera de Zombies, ES | Lalogri (277 k, ES) | Así eran los ZOMBIES CANCELADOS de MODERN WARFARE (8-jul-2020) | sin × | 103 899 | 12:13 | https://youtu.be/Ihi-vvA415Y |

- **Efecto Mandela fuera: flojo** (Fellow ×0,95 corto; DestiZesty ×2,91 corto con 193 subs; Exitium Corner ×1,29 en francés). Con
  nuestra parte 3 en ×0,41, la serie Mandela genérica está agotada; la de Zombies, no medida aún en parte 2.
- **Lo cortado de BO3 en español:** no hay un largo; solo un corto de 2016 (Reish, 3:07, 52 158 vistas) y uno de 2023 con 377 vistas
  (Zombie Zero, 6:58); lo de The Ozzy Lobby existe además con doblaje automático es-US. La prueba fuerte (Shadows of Evil ×23,4 y BO3
  ×4,9) tiene más de 60 días; en la ventana quedan Der Eisendrache ×6,2, Zetsubo ×4,7 y Gorod Krovi ×3,8 (3 de 3, mismo canal).
- **Lo cortado fuera de Zombies:** en inglés rinde en 2026 (SleeperAgent + Fellow MW2 106 k; Fellow BO2 175 k con 7,65 k subs). En
  español: MW2019 ya está hecho (J. NARANJITO, mar-2025) y **los Zombies cancelados de MW2019 también** (Lalogri, 2020, 104 k): no es
  hueco. CoD 4 lo hizo un canal de 328 subs (9 046 vistas, dic-2025). **MW2 de 2009 en español: ningún largo nativo** en las búsquedas
  del 9-dic (lo que sale con título en español es doblaje o traducción automática de SleeperAgent y ReticularTricks).
- **OJO, falsos huecos:** (1) «secretos de la campaña de MW4 que no notaste» sale como hueco en español, pero **ya lo hicimos** el
  3-nov («Los 25 SECRETOS que Modern Warfare 4 te escondió», `cod_mw4_secretos`) con el video de Inkslasher como fuente principal;
  (2) **las «pistas del final de MW4»** también: la parte con spoilers de `cod_mw4_secretos` ya contó el «going dark» de Gaz, el
  «¿estás roto?» al revés, el Arquero ejecutando a Gaz como Zakhaev, la muerte de Price con Ghost y su «mantén la línea»;
  `cod_protagonistas` cerró con Price y con Laswell borrando los expedientes; y J. NARANJITO lo tiene en español (×9,3).
- Ruido: campañas completas y escenas sueltas, cortos de armas, llaves de DMZ, GTA 6 y otros juegos.
- Competidores fijos: 15 (11 en español) → §R45 cumplido. **APLICADO 9-dic-2026 con su OK:** sumados MrAnsed23
  `UCxJPEazKO0L3NP5ag_iYjow` (158 k, cortos de Zombies ES), Noble4Games `UCPU59yeQ9oga7Q513vFaGMQ` (49,7 k, MW4 ES; su prueba es
  un corto) y ALLEN23 `UCCtCyyEyXj01m8OdFxGbN4Q` (15,3 k, teorías; para vigilar), y las búsquedas «modern warfare 2 historia
  explicada», «contenido eliminado call of duty» y «cod zombies del peor al mejor».

### 4. Noticias ≤ 3 días (§R49): ninguna → tema atemporal
- Nada de CoD con fecha y fuente del 6 al 9-dic que sirva al formato. De 4+ días, solo como dato: T1 Recargada de MW4 (2-dic, 7 d)
  · imagen «?» con logo de Sledgehammer en la subasta de la CoD Endowment leída como teaser de 2027 (3-dic, 6 d; especulación, sin
  confirmar por Activision) · CoD Mobile T11 con Fallout (anunciada el 3-dic; móvil, fuera) · CDL Major I (6-dic; esports, fuera)
  · «MW4 −32 % en Xbox» (sin fecha ni cifra base: no usar sin verificar) · «CoD 2027 sin Zombies» = RUMOR.
- **Prueba gratis de MW4 (18-21 dic): solo dato, nunca gancho.** Se anunció el 1-2-dic (7 días hoy; 16-17 el 18-dic) → por §R49 ya
  no es noticia. Fechas solo de fuentes de terceros (timesaver.gg, hotukdeals; sin anuncio de Activision encontrado), y según
  ellas la prueba solo abre las 2 primeras misiones de la campaña: quien la juegue no llega al final.

### 5. Fórmula del cruce (9-dic)
- **Se queda:** cuenta regresiva de 20 · 14:30-15:30 · SECUENCIA YT + `mg_cod` + clips reales + OST oficial · voz Damián plana ·
  título «Los/Las 20 + MAYÚSCULA del tema + de/en UN juego o modo» de 44-55 c., **con el juego dentro de los primeros ~40** ·
  2-3 críticas con contraburla (menos si no hay reales: hoy hay 1) + ≥ 4 agradecimientos con remate como tarjetas (§R50) ·
  Atlas ≤ 10 % y solo al inicio.
- **Gana el cruce:** **saber oculto de UN solo juego dentro de Zombies** (lo nuestro: ELIMINADAS ×1,32, la mejor retención a la mitad
  de los de 14-16,5 min, y Mandela Zombies ×3,25; fuera: The Ozzy Lobby 3 de 3 en la ventana con lo cortado de mapas de BO3 y
  ×23,4/×4,9 antes; en español no hay un largo de lo cortado de BO3). Es la regla que la H-3dic dejó escrita para el caso ✗:
  personajes fuera, de vuelta al saber oculto por juego.
- **UNA variable:** el alcance (toda la saga → un juego). El ángulo («lo que nunca viste») y el eje (Zombies) quedan igual que en
  ELIMINADAS, para leerlo contra ELIMINADAS con el canal frío descontado (§ 8). Para separar el cansancio de Zombies: mismo ángulo,
  otro universo (tema 2 de § 9).
- **Gancho = palanca n.º 1** (el 36 % se va en el primer minuto; meta ≥ 0,64 al 10 %): el dato más fuerte con su imagen en ≤ 10 s,
  elemento nuevo cada 2-3 s, sin presentación. **Cierre corto** (el último 10 % pierde el 42 %): sin despedida larga; la promo y la
  pantalla final dentro de los últimos ~20 s.
- **Miniatura:** concepto con sello + objeto icónico del juego (no un personaje oscuro centrado).
- **Urgencia:** el canal cayó de ≈3 900 a ≈650 vistas/día (suma por video); sacar el siguiente cuanto antes (hueco libre desde el
  7-dic). **Overgear:** nunca «CoD/Zombies está muerto» ni «no lo compres».

### 6. Evitar (9-dic; suma a lo del 3-dic)
- **Personajes de Zombies y listas de personajes en general** (Protagonistas ×0,31, VILLANOS Zombies ≈×0,56 y el peor gancho)
  — firme si la lectura formal de H-3dic del 11-dic confirma < 0,6×. Incluye el ranking de villanos (J. NARANJITO ya lo hizo el 4-dic)
  y títulos o miniaturas centrados en un personaje (Price).
- **Secretos/easter eggs de la campaña de MW4 y las «pistas del final de MW4»:** ya hechos en `cod_mw4_secretos` (3-nov) y
  `cod_protagonistas`, y en español por J. NARANJITO; falso hueco. Lo mismo el formato «muertes de cada miembro» (BEQA).
- **Los Zombies cancelados de MW2019 como tema propio** (Lalogri, 2020, 104 k) y lo eliminado de MW2019 (J. NARANJITO, 2025).
- Ranking de mapas de Zombies calcado de zKarma (×2,04, hecho en español en los últimos 60 días).
- «parte 2/3», la misma plantilla de miniatura con número, SECRETOS/MISTERIOS genéricos de todo CoD, «Cómo acabó/murió REALMENTE…».
- Títulos que den el modo por muerto («MATARON», «casi MATAN»): Overgear y los hechos.
- **Repetir lo ya dicho de BO3:** de ELIMINADAS, el n.º 15 (cohete de Revelations), el n.º 13 (voces de potenciadores de Monty y el
  Hombre Sombra) y el n.º 1/1b (remata con Zombies Chronicles de BO3); de VILLANOS Zombies, el n.º 6 (el Hombre Sombra, villano de
  Shadows of Evil y Revelations; abrir con Shadows of Evil sin contarlo como villano otra vez) y los cohetes de Der Eisendrache contra
  la Luna; de Mandela Zombies, el final de Gorod Krovi con los dos Nikolai y los puntos por tirarse frente a las perks en BO3. Tampoco
  puestos de Mandela Zombies ni el n.º 11 de Villanos.
- La burla a «voz IA» (ya en 3 videos) y la corrección de la Thundergun a medio cargador (ya dicha en VILLANOS Zombies).
- Noticias de temporada, esports o móvil como tema; el «−32 % en Xbox» sin fuente completa; la prueba gratis de MW4 como gancho.
- Mezclar variables: nada de Atlas por encima del 10 % ni cambio de voz en el mismo video que cambia el tema.

### 7. Comentarios (§R18/§R50; ventana de 10 días; fecha = caducidad en pantalla, UTC)
**Corregir (comprobar con fuente ANTES de la voz; si tienen razón: corrección aceptada, con su captura, sin burla):**
- @flexedplace2087 · ♥6 (`Ugy1rnl5bDfQ1hIUzvd4AaABAg`, caduca 11-dic): el 4.º mapa previsto de WaW era Kino der Toten y Moon iba a
  ser en París (cúpula donde la Torre Eiffel). Contradice lo de París en `cod_zombies_eliminado`. Si sale después del 11-dic, la
  corrección va solo en la voz.
- @operacionandroid5345 (`UgzTUOU5PMPQSMeVlod4AaABAg`, 12-dic): la Fire Sale con voz de Samantha sí sale en el Kino de Wii (choca
  con el p17 de ELIMINADAS).
- @LuisArturoAngulo (`UgwJs61roMlNI8RWcxF4AaABAg` y `Ugzmad2kSfVvPXVtJPB4AaABAg`, 11-dic): «me repites la misma frase de los años 40»
  y «me engañaste… con esta imagen». Mirar el MASTER y la miniatura de ELIMINADAS: si se repite de verdad, queja justa y se corrige;
  si no, burla suave con UNO solo.
- «Lo que cualquier fan ya sabe» (@D3LTA_PRx): ya contestado a @nyzva en VILLANOS Zombies (p14b); no se repite: se aplica con §R46.
- Voz IA (@abrahamcuadras789, @zilocom, @christianbarrios2276 en parte; a favor @ivanr4778 y @danielzunigazaragoza2382): **al
  usuario**, la voz no se cambia sola y la burla a la voz IA está en «Evitar».
**Crítica real para contraburla: 1 (no se fabrican más; si no llega otra, va una sola):**
- @christianbarrios2276 · ♥1 (`UgxXVp5xBvfeFKEgQZd4AaABAg`, comentario del 10-dic UTC → **caduca 20-dic**): «Estos vídeos de "efecto
  Manuela" fueron echos por gente que nunca jugo CoD». «Manuela» y «echos» son su propia prueba; el remate «nunca jugó» ya salió con
  @eltiorandomml8930 → ángulo NUEVO (la ortografía, no la experiencia).
- Reserva solo con su OK: @zilocom («prefiero mil veces loquendo»), que es voz IA.
**Broma amable (no es crítica al canal):** @darkscavenger313 (`Ugz-1tZmU2C_qrhpqpZ4AaABAg`, 15-dic): «BO Cold War, BO6 y BO7 jamás
debieron existir» = opinión de purista sobre los juegos; guiño ligero («el purista que pide 2015»), compatible con Overgear.
**Agradecimientos con remate (≥ 4; ninguno usado antes):**
- @danielzunigazaragoza2382 (`Ugy-VJlGEFZqyqu9Mdp4AaABAg`, 15-dic): «nuevo suscriptor y ya me vi todos los videos del canal… desde
  Matamoros» (solo esa parte, sin la defensa de la IA).
- @rhp664 (`Ugw_DV8VlqUJrG3wSTx4AaABAg`, 14-dic): «subido hace 15 minutos, espero que no piense que soy un acosador. soy el SUB 336».
- @JohnOropeza-ky4ow · ♥1 (`UgycsqNxgYEsrVi9N2F4AaABAg`, 14-dic): su infancia con CoD Zombies + «tremendas ediciones… para ser una
  cuenta en desarrollo» (solo este de sus dos).
- @cris34012 (`Ugwy4Dj-UA8Kmu4T04d4AaABAg`, 12-dic): «va a parecer que me fume algo…» (zombis en una campaña a los 3-4 años).
- @aronchavi9004 (`Ugx-nRajzhkGvb_QIfN4AaABAg`, 16-dic): «seguro se harán populares tarde o temprano» → remate de profecía.
- @emiliosieck6429 (`UgxY-hPxqeShRRJ-q854AaABAg`, 16-dic): discrepa (Richtofen también tiene culpa en BO2) → respuesta cariñosa, sin burla.
- @ivanr4778 · ♥1 (`Ugyqn4mDYWC0tkdAr6l4AaABAg`, 13-dic): solo lo de los comentarios como «alivio cómico».
- @alexmaker261 · ♥1 (`UgyS-_TW8xm49aklgpJ4AaABAg`, 15-dic): **no es corrección.** Dice que la Thundergun mata siempre con impacto
  directo y que a los de atrás no les llega; el p12 de `cod_mandela_zombies` ya decía eso («de cerca, el impacto directo mata siempre;
  de media y larga distancia solo hace quince de daño»). Como mucho, agradecimiento («tienes razón, es lo que dijimos en el 12»),
  sin verificación extra y mejor no en el mismo video que otra Thundergun. (La nota del 8-dic lo daba por la corrección del medio
  cargador, que tampoco era.)
- Opcional, solo en la voz: @joseabrahamrodriguez5198 (11-dic; el texto trae grosería, no va en pantalla).
**Para el tema BO3:** @titeritorealg8554 (`UgwVnRxW3puo-E-nr0Z4AaABAg`, 15-dic): «una campaña en modo zombie que empieza con un
helicóptero» = casi seguro **Nightmares**, que salió en el juego: comprobar; si lo es, solo agradecimiento o pregunta, **nunca puesto
de la lista** (§R46) · @tostaitasconajo6439 (Kino de BO3 sin armas: comprobar). **Ideas:** @manuelcamara4400 («¿y Ascension? fue
recortado como Mob»; comprobar) · @Bypaseado (`Ugy-xkF9p7jpz2LN8CZ4AaABAg`, 13-dic; Zombies cancelados de MW2019 y el cargador de 60
de la RAM-7): agradecimiento o dato suelto, no tema propio (Lalogri ya lo hizo) · recuerdos para la reserva Mandela Zombies: @matg3i2e
♥4, @javiermontana2205, @LCMendez-n1v, @darwinprimi3616, @TheARChrome97, @Chiquitico_23, @SnAYMenso (@mauriciop.a4706 y
@spartangames1927 caducan hoy).
**Ojo con las fechas:** todo lo de esta lista caduca entre el 11 y el 20-dic. El video que salga después de ~13-dic (tema 2 o 3)
necesita otra ronda de `yt comentarios` antes de la voz.
**Fuera (ya usados):** @elcatpan7221, @eltiorandomml8930, @nyzva, @PedrodavidPerezdiaz, @rambostallone668, @mcfoxy8886,
@AlexSaidd-f7b, @MalPortao, @bapprime_, @DEPREDADOR.X, @JuanPablo935-u1u (medio cargador) y los autores ya citados (@SargentoCaboose,
@blacknoirmitico, @user-Geo_INFNT, @syphonfilterseductiongamep9304, @v5x777cod_rdr_fan0).

### 8. Hipótesis siguiente (registrar a los 7 días; misma edad, base nombrada, canal frío descontado)
- **H-3dic, lectura formal el 11-dic** (VILLANOS Zombies a 7 d contra ELIMINADAS 5 399): se proyecta ≈0,43× en bruto → ✗ →
  personajes de Zombies a «Evitar» (ya aplicado de forma provisional en § 6). Anotar también el valor con el canal frío descontado
  (a 5,25 d da ≈0,88×): si a 7 d sigue ≥ 0,8× descontado, el ✗ en bruto es sobre todo canal frío y el veto a personajes se apoya en
  el gancho (0,543 al 10 %), no en las vistas.
- **Índice de la casa (desde el 9-dic):** vistas del video a 7 d ÷ vistas/día del **resto del canal** en esa misma semana (suma de lo
  que sube cada video entre fotos, sin el nuevo). Necesita una foto de `yt metricas` el día de salida y otra a los 7 d (± 1 d).
  ELIMINADAS = 5 399 / 3 049 = **1,77**.
- **H-9dic (tema 1, BO3 cortado):** «el saber oculto de UN juego de Zombies rinde como ELIMINADAS».
  ✓ si índice ≥ 0,8 × 1,77 (≥ 1,42) **y** ret. 10 % ≥ 0,62 → el formato «un juego» entra en la fórmula. Sin decidir entre 0,5× y 0,8×.
  ✗ si índice < 0,89: **no separa** cansancio de Zombies, alcance de un solo juego ni canal frío → el siguiente cambia de universo
  con el mismo ángulo (tema 2, MW2 cortado), que es el que sí separa el cansancio. Se anota también el bruto contra 5 399.
- **H-MW2 (si sale el tema 2):** mismo ángulo que ELIMINADAS, otro universo. Índice ≥ 1,42 → el ángulo «cortado» vale fuera de
  Zombies y la caída era cansancio del eje; índice < 0,89 con BO3 ✓ → el eje Zombies manda y lo de campaña queda de relleno.
- **H-gancho (todos):** con el dato más fuerte en ≤ 10 s y cierre corto, ret. 10 % ≥ 0,64 y ret. al final ≥ 0,25 (mediana 0,20).
- Sin decidir: el intruso Turbo. Mejora (R05): que `nucleo/ideas.py` cruce los temas de fuera con las `fuentes`/`investigacion.md`
  y los guiones de nuestros `publicados` para no marcar como hueco lo que ya hicimos (marcó «secretos de MW4» y no vio que las
  «pistas del final» ya estaban en `cod_mw4_secretos`), y que guarde la suma por video además del contador del canal.

### 9. Los 3 temas (orden recomendado; el hueco está libre desde el 7-dic 19:05Z: publicar cuanto antes a las 19:00Z)
**1. RECOMENDADO — Lo cortado de Black Ops 3 Zombies.** No es noticia.
- Nuestra: 20 cosas ELIMINADAS de los Zombies ×1,32 a 7 d (5 399), 47,0 % visto, la mejor retención a la mitad de los de
  14-16,5 min (0,466; al 10 %, en la media) · eje: Mandela Zombies ×3,25.
- Fuera: The Ozzy Lobby, lo cortado de mapas de BO3 en la ventana: Der Eisendrache ×6,2, Zetsubo ×4,7, Gorod Krovi ×3,8 (EN); antes
  de la ventana, Shadows of Evil ×23,4 (https://youtu.be/LEhXKgjxxHo, 27-sep) y BO3 ×4,9 (https://youtu.be/75VMJ0nU5yU, 5-oct).
  En español no hay un largo: solo un corto de Reish (2016, 3:07) y uno de Zombie Zero (2023, 377 vistas). «Un juego» de Zombies
  rinde fuera: zKarma, Infinite Warfare ×4,05 (https://youtu.be/B_Po4prLvKU).
- Variable: el alcance (toda la saga → un juego). Ángulo y eje iguales a ELIMINADAS.
- Duración: 14:30-15:00. Abrir con Shadows of Evil (el dato más fuerte en ≤ 10 s), sin repetir lo ya dicho de BO3 (§ 6: ELIMINADAS
  n.º 15, 13 y 1, VILLANOS Zombies n.º 6, Gorod Krovi y perks de Mandela Zombies).
- §R46 «¿lo sabía el jugador normal?»: solo lo cortado con prueba (archivos del juego, beta, artbook, entrevista de Treyarch); fuera
  los easter eggs que se ven jugando, lo que ya circula en cualquier wiki como curiosidad y los modos que salieron (Nightmares).
- Títulos (la clave en los primeros ~40): **«Los 20 secretos CORTADOS de Black Ops 3 Zombies» (47; Black Ops 3 en 28-38)** ·
  «Black Ops 3 Zombies: las 20 cosas CORTADAS» (42). Los dos pasan `revisar_titulo`. (Descartados: los de 51 c. que dejaban
  «Black Ops 3» en 41-51.)
- Miniatura: sello CORTADO sobre un objeto icónico de BO3 (la Apothicon Servant o el Gobblegum), no un personaje.
- Comentarios del tema: @titeritorealg8554 (solo agradecimiento/pregunta si es Nightmares) y @tostaitasconajo6439 (comprobar).
**2. Lo cortado de Modern Warfare 2 (2009): mismo ángulo, otro universo.** No es noticia; sin fecha.
- Nuestra: ELIMINADAS ×1,32 (el ángulo «cortado») · campaña: Cómo murió cada villano ×1,30 a 7 d · en contra, lo genérico de todo
  CoD (MISTERIOS ×0,19); por eso UN juego, no toda la saga.
- Fuera: SleeperAgent + Fellow, «What Was Removed From Modern Warfare 2?» 106 262 (EN, 12-jun-2026, https://youtu.be/KdznN-Wa40g)
  · Fellow, lo perdido de BO2, 175 564 con 7,65 k subs (EN, 17-may-2026, https://youtu.be/TOV_dMhs9Rw) · en español, CoD 4 descartado
  de Zephyr, 9 046 vistas con 328 subs (dic-2025, https://youtu.be/zSyz2Sksg-8). Sin × (no hay mediana de esos canales) y los tres
  fuera de los 60 días: respaldo **medio**. Hueco: ningún largo nativo en español de MW2 2009 en las búsquedas del 9-dic.
- Variable: el universo (Zombies → campaña y multijugador de un clásico) con el mismo ángulo que ELIMINADAS → **es el que separa
  el cansancio de Zombies** (§ 8, H-MW2). Va segundo; primero si el usuario prefiere no hacer un 4.º Zombies de 5.
- Antes del guion: cruzar con `cod_mandela`, `cod_mandela3`, `cod_villanos` y `cod_protagonistas` (ya tocan MW2: Shepherd, Makarov,
  Soap, Ghost); §R46: solo lo cortado con prueba (archivos, beta, artbook, entrevistas de Infinity Ward), nada de la polémica de
  «No Russian» que todos conocen. Los Zombies de MW2019, fuera (falso hueco).
- Duración: 14:30-15:00. Títulos: «Las 20 cosas CORTADAS de Modern Warfare 2» (41; la miniatura y la descripción aclaran 2009) ·
  «Modern Warfare 2 de 2009: las 20 cosas CORTADAS» (47). Comprobar con `revisar_titulo` el elegido.
- Miniatura: sello CORTADO sobre un objeto icónico de MW2 (la ACR, el portátil del ataque nuclear), no un personaje.
- Comentarios: los de § 7 caducan antes; si sale después de ~13-dic, otra ronda de `yt comentarios`.
**3. Ranking «del PEOR al MEJOR» de las armas maravilla de Zombies — apuesta de formato de BAJO respaldo.** No es noticia.
- Nuestra: ninguna del formato (Mandela Zombies ×3,25 solo prueba el universo).
- Fuera: zKarma, todos los Zombies del peor al mejor ×2,68 (https://youtu.be/g7NWyprNIfA) y mapas ×2,04 (https://youtu.be/OWRg7XSQCIw)
  en español; **zKarma publicó hoy, 9-dic, «Todas las RAY GUN… de PEOR a MEJOR»** (24 211 en el informe): el arma maravilla más
  famosa ya está rankeada en español. En inglés, «wonder weapons ranked worst to best» está muy hecho (según la revisión del 9-dic: Tim Hansen 6,07 M, StaminAbs
  3,04 M, Chrrism 864 k). (El ×4,51 de J. NARANJITO es un ranking de villanos = personajes: no prueba el formato.)
- Variable: el formato (cuenta regresiva de saber oculto → ranking con veredicto). El orden es opinión, no saber oculto: §R46 se
  aplica al dato de bastidores de cada puesto, no al puesto.
- Antes del guion: búsqueda guardada que pruebe que no hay un largo en español de armas maravilla de peor a mejor en 60 días.
- Duración: 15:00-15:30. Títulos: «Las 20 armas maravilla de Zombies del PEOR al MEJOR» (51) · «Los 20 easter eggs de Zombies del
  PEOR al MEJOR» (47).
- Riesgo: otro Zombies; solo si H-9dic no da ✗.
**Reserva:** Mandela Zombies con los recuerdos de los espectadores de § 7 — «Los 20 recuerdos de Zombies que nos MANDASTE» (45; una
sola mayúscula y otra estructura que Mandela 2, que rindió 0,59×). Repite concepto: solo si H-9dic da ✓ y el eje sigue vivo.

---
## — Historial más viejo (3-dic y antes) —

## Fórmula del 3-dic-2026, con nota del 8-dic (historial; la sustituye la del 9-dic) — investigación del 2026-12-03, corregida el mismo día
> **ATLAS CASI FUERA (el usuario, 9-dic-2026; RGC §R64):** el Kit Atlas no encaja con Expediente 141: como máximo el 10 % del video y SOLO al inicio (todo dentro del primer 30 %); el resto, clips reales + MG del canal. Lo revisan solos `fab.py <v> chequeo`, `fab.py <v> mapa` y `nucleo/atlas3d/chequeo.py`.
Fuentes: `yt metricas cronicas_cod 90` (`canales/metricas/cronicas_cod_2026-12-03.json`, 08:23) + sección 1 de `ideas` (sin
`--actualizar`: el informe es del 29-nov, 4 días) + las 6 fotos de métricas (9-nov → 3-dic) **interpoladas a la misma edad**.
Fuera: yt-dlp (× = vistas ÷ mediana de las ~30 últimas subidas largas, aproximado; **no sale del informe**) → datos en
`canales/metricas/ideas/cronicas_cod_fuera_2026-12-03.json`; tablas con enlace y comentarios con id en
`canales/formula/cronicas_cod_anexo.md` § 3-dic. vidIQ: 15 créditos (quedan 135/150). **Nexlev sin cuota hasta el 7-dic: no
se usó.** El blog oficial de CoD no cargó (ECONNRESET): las noticias vienen de prensa y de LFCarry.

### 1. Lo nuestro (321 subs, +93 desde el 29-nov; 90 d: 45 443 vistas, 43,2 % visto)
- Público: ≈98 % hombres (25-34 53,5 %, 18-24 28,9 %); MX 41,5 %, AR 11,4, CO 7,8, CL 6,8, ES 6,7. Móvil 42 %, tele 32 %.
  Tráfico: **exploración 84 %**, sugeridos 11,2 %, **búsqueda 0,5 %**.
- Retención (mediana de las curvas del 30-nov, `ret_comentarios_cronicas_cod.json`, 8 videos sin ELIMINADAS, interpolada):
  0,76 a 30 s, **0,64 a 1 min (se va el 36 %)**, 0,46 a 5 min; acantilado en el último 10 %.
- **Gana el eje Zombies:** Mandela Zombies sigue acelerando (≈2 560 vistas/día del 29-nov al 3-dic; ≈2/3 del crecimiento).
  ELIMINADAS: 3 352 a 2,8 d = ≈×1,7 de Mandela 1-3 a esa edad (1 992 / 2 705 / 1 849; salieron con 8-167 subs). **Sin foto
  de Mandela Zombies a 2,8 d:** a 4,85 d llevaba 7 773 (1 603/día contra 1 197/día de ELIMINADAS; ≈4 500 a 2,8 d en línea
  recta) → ELIMINADAS va mejor que Mandela 1-3 y probablemente por debajo de Mandela Zombies; el ×1,7 no prueba solo que el
  ángulo gane.
- **Se cansa lo repetido:** Mandela 2 ≈0,59× la parte 1 a la misma edad (9,85 d); la parte 3 ≈0,28× (7,9 d). Personajes,
  partido: Villanos la mejor conversión (10,1 subs/1000); Protagonistas ≈×0,28 a 5,8 d¹ y el peor gancho (0,58 a 1 min).
- **Duración = pista, no regla:** los que van ≥ ×1,0 duran 14:21-15:30, pero son todos Mandela + ELIMINADAS; de 16:28 en
  adelante son otros temas o Mandela 3 (cansancio), y el % visto no baja con la duración. Se mantiene 14:30-15:30 porque
  coincide con lo que gana, sin poder separarlo del tema (hasta un video del eje ganador > 16 min o uno de otro tema < 15,5).
- **Títulos que ganan:** «Los/Las 20 + MAYÚSCULA + de los Zombies de Call of Duty». Flojos: «parte 2/3», SECRETOS/MISTERIOS
  de todo CoD, «Cómo acabó REALMENTE cada…». Búsquedas sin video nuestro (1-4 vistas, solo desempate): Die Maschine, BO7
  Zombies, Extinction.

¹ Contra la mediana de Mandela 1-3 + Villanos a 5,8 d (≈4 440, interpolada); con los 7 maduros sería ≈×0,34.

### 2. Registro (una fila por video; R11 y `docs/que_funciona.md`)
Vistas a 7 d interpoladas entre fotos; «× a 7 d» contra la mediana a 7 d de los 7 maduros (≈4 090). «Total» = vistas del
3-dic y × sobre 5 482 (mediana de los totales de los 7 maduros, con 9-30 días: NO es misma edad). % visto y subs/1000 de
Analytics al 3-dic. Fuente principal: 84 % exploración en el canal; la foto no trae fuentes por video.
| Publicado | Video (dur.) | Variable probada | A 7 d | × a 7 d | Total (×) | % visto | Subs/1000 | Lectura |
|---|---|---|---:|---:|---:|---:|---:|---|
| 3-nov | 25 SECRETOS de MW4 (17:00) | arranque, canal en 0 | ≈100 | ≈×0,02 | 3 858 (×0,70) | 49,7 | 4,2 | sin público aún |
| 6-nov | 20 EFECTOS MANDELA (14:21) | tema Mandela | ≈6 880 | ×1,68 | 12 533 (×2,29) | 38,7 | 2,3 | el tema despega |
| 11-nov | 30 MISTERIOS (24:11) | largo y genérico | ≈760 | ×0,19 | 2 036 (×0,37) | 57,7 | 3,8 | retiene, no empuja |
| 14-nov | Mandela 2 (15:27) | «parte 2» con comentarios | ≈4 090 | ×1,00 | 5 482 (×1,00) | 41,2 | 6,9 | 0,59× la parte 1 |
| 18-nov | Cómo murió cada villano (17:32) | eje personajes | ≈5 300 | ×1,30 | 5 804 (×1,06) | 39,6 | **10,1** | aguanta y convierte |
| 21-nov | Mandela 3 + Turbo (16:36) | parte 3 + intruso | ≈2 020 | ×0,49 | 2 218 (×0,40) | 42,6 | 2,4 | cansancio |
| 24-nov | MANDELA de los Zombies (15:30) | universo Zombies | ≈13 300 | ×3,25 | 17 913 (**×3,27**) | 42,2 | 5,5 | **el eje gana** |
| 27-nov | Cómo acabó cada protagonista (16:28) | personajes, 2.ª vez | 4-dic | ≈×0,28 a 5,8 d | 1 252 a 5,8 d | 36,8 | 0,8 | pendiente |
| 30-nov | 20 cosas ELIMINADAS de los Zombies (14:44) | «lo que nunca viste» | 7-dic | ≈×1,7 a 2,8 d² | 3 352 a 2,8 d | 50,6³ | 7,1³ | pendiente; 7,2 com./1000 (récord) |

² Contra Mandela 1-3 a la misma edad, no contra Mandela Zombies. ³ Sobre las primeras 705 vistas que ve Analytics.

### 3. Lo de fuera (detalle en el anexo)
- **Caída de Zombies en español: demanda alta, pero exprimida.** 7 videos en 2026, de 5 canales: zKarma ×17 (17-oct; juega
  todos, no es nuestro formato), Nith ×10,7 (23-jun), MikelRid ×2,6 (20-jun), JuggerWicho ×1,6 (22-jun) y El Gallagher ×2,2
  (25-abr), ×1,3 (22-abr) y **×0,87** («Cómo BLACK OPS 4 MATÓ a COD ZOMBIES», 18-mar: el ángulo «lo mataron» quedó bajo su
  media). Ninguno en las últimas 4 semanas.
- **Crisis general de CoD (no de Zombies):** en las últimas 4 semanas, en inglés (Tdawgsmitty ×3,86 y M3RKMUS1C ×1,74, 28-nov)
  y Naranjito «Verdades incómodas» ×3,3 (16-nov); en español, ago-sep (La Bestia ×33, Sargento 343 ×3,1, Nith ×2,9).
- **Formato cortado de UN juego (BO3):** The Ozzy Lobby (1 020 subs, mediana ≈2 900) **5 de 5**: Shadows of Evil **≈×23**
  (67 921, 27-sep), Der Eisendrache ×6,0, BO3 ×4,74, Zetsubo ×4,56, Gorod Krovi ×3,68; en su canal la polémica («How Risk
  Destroyed Cod Zombies» ≈×1,9) rinde menos que lo cortado. **Solo existe con doblaje automático es-US; no hay versión nativa
  en español.** Historial en español mixto: El Gallagher Buried ≈×2,0, TranZit ≈×0,47 (2023); Zombie Zero BO1/BO2 ≈×2,5.
- **Villanos/personajes:** OVERKILL «How Every GTA Villain REALLY Died» ×9,23 (EN, nuestro formato); en español Lalogri «Los
  10 JEFES finales más fuertes de CoD Zombies» ×2,4 (sep-2025) y El Gallagher «todos los personajes de CoD Zombies» ≈×13
  (2023, orientativo). «Cómo murió cada villano de los Zombies» no está hecho en español.

### 4. Noticias ≤ 3 días (§R49): ninguna buena para el formato
- T1 Recargada de MW4 (2-dic, 1 d): parche, saturado. Prueba gratis de MW4 del 18 al 21-dic (anunciada el 1-2-dic, 1-2 d; sin
  Zombies): solo gancho de un tema de polémica **y solo si sale el 4-dic**; desde el 5-dic tiene ≥ 4 días → dato dentro.
- De 4+ días, solo como dato: MW4 sin Zombies · Zombies de BO7: **la T6 (17-sep) fue la última temporada; el último parche de
  Zombies salió el 5-nov y no hay más contenido previsto** (LFCarry; confirmar en las notas oficiales antes del guion) ·
  «CoD 2027 sin Zombies» = **RUMOR**. → Tema de polémica o personaje atemporal.

### 5. Fórmula del cruce (3-dic)
- **Se queda:** cuenta regresiva de 20 · 14:30-15:30 (pista) · SECUENCIA YT + `mg_cod` + clips reales + OST oficial · voz
  Damián plana · eje Zombies · título «Los/Las 20 + MAYÚSCULA + de los Zombies…» de 45-55 c. · 2-3 críticas con contraburla +
  ≥ 4 agradecimientos con remate como tarjetas (§R50).
- **UNA variable por video.** Ahora: el formato villanos (la mejor conversión) dentro del eje Zombies (tema 1). Lo cortado de
  BO3 (la señal de fuera más fuerte) espera a medir ELIMINADAS el 7-dic y a no salir pegado (tema 2). La polémica de Zombies
  baja al 3.º: exprimida en español, y sus puestos obvios los sabe cualquier fan o ya salieron en ELIMINADAS.
- **Gancho = palanca n.º 1** (se va el 36 % en el primer minuto): el dato más fuerte con su imagen en ≤ 10 s, elemento nuevo
  cada 2-3 s, sin presentación; cierre corto. **Overgear:** nunca «CoD/Zombies está muerto» ni «no lo compres».

### 6. Evitar (3-dic)
- «parte 2/3» y la misma plantilla de miniatura con número; el mismo concepto a la semana siguiente (Mandela 2: 0,59×).
- «Cómo acabó REALMENTE cada…» (≈×0,28), ganchos lentos y SECRETOS/MISTERIOS genéricos de todo CoD.
- Títulos que den el modo por muerto («MATARON», «los MATÓ»): chocan con Overgear y con los hechos (BO7 tiene Zombies).
- Noticias de jugabilidad (temporadas, parches, DMZ) y No Russian como tema.
- Repetir puestos de ELIMINADAS (los 20) o de Mandela Zombies, y el n.º 11 de Villanos (muerte de Richtofen); como mucho,
  una línea de contexto. Datos sin fuente (muerte de Price en MW4, Rex en la T2, 2027 sin Zombies sin la marca RUMOR).
- La burla a «voz IA» (ya en 3 videos) y la corrección del desangrado (ya dicha 2 veces).

### 7. Comentarios (ids y textos: anexo § 3-dic)
- **Comprobar antes de la voz:** Thundergun = **3 personas** sobre la versión sin parche (@ericlh2756, @wiztayloryt3148,
  @luisvilchez8248) **+ 1 que lo atribuye a su 360 chipeada** (@manuelalejandrohuertanorie9513); dijimos «nunca se pudo»
  (`cod_mandela_zombies` l. 181) · @flexedplace2087 (Kino y Moon/París) · @operacionandroid5345 (Fire Sale en Wii) ·
  @rambostallone668 (runners de Verrückt: si tiene razón, corrección; si no, burla) · MASTER de ELIMINADAS por
  @LuisArturoAngulo. Voz IA (@zilocom): al usuario, sin contestar.
- **Contraburla:** @PedrodavidPerezdiaz («¿Ferruck?») + @VinicioMS14 («memoria toda revuelta», sin la grosería) + @rambostallone668
  solo si se equivoca. **@nyzva es queja justa:** se corrige con §R46 y remate amable, sin burla y sin @zeroxer11.
- **Agradecimientos (6):** @joseabrahamrodriguez5198, @mcfoxy8886, @AlexSaidd-f7b + @MalPortao («¿y el 279?»), @cris34012,
  @DEPREDADOR.X, @m300l4d.
- **Caducan:** @VinicioMS14 y @manuelalejandrohuertanorie9513 el 5-dic, @kadrel_AR el 7-dic, @PedrodavidPerezdiaz el 10-dic.

### 8. Hipótesis siguiente (registrar a los 7 días; misma edad y base nombrada)
- **H-3dic (tema 1):** «el formato villanos dentro del eje Zombies rinde como el eje Zombies». Base: ELIMINADAS a la misma
  edad (3 352 a 2,8 d; su cifra a 7 d se anota el 7-dic). Lectura temprana a 2,8 d contra 3 352, no contra Mandela 1-3.
  ✓ si a 7 d ≥ 0,8× ELIMINADAS a 7 d, con ≥ 5,5 subs/1000 y retención a 1 min ≥ 0,64. **Sin decidir** entre 0,6× y 0,8×:
  se repite la variable una vez (otro tema de personajes de Zombies) antes de tocar «Evitar». ✗ si < 0,6× → personajes de
  Zombies a «Evitar» y se vuelve al saber oculto por juego (tema 2). Si el usuario elige el tema 2 o 3, la misma vara.
- **Plan del 29-nov, se mantiene:** el 7-dic, ELIMINADAS a 7 d contra Mandela Zombies a 7 d (≈13 300). ≥ 0,5× (≈6 650, al
  nivel de Mandela 1, el 2.º mejor) → el tema 2 pasa a principal; 0,3-0,5× (≈4 000-6 650; la mediana a 7 d es ≈4 090) → sigue
  en cola, no principal; < 0,3× → lo cortado no repite por ahora. No se pide ×1,0 de Mandela Zombies porque es el atípico
  del canal (≈×3,2 de la mediana a 7 d).
- **Sin decidir:** el intruso Turbo (no se separa del cansancio de Mandela 3).
- **§R45 (✔ aplicado 3-dic-2026 con su OK):** `canales/cronicas_cod.json` → `ideas.competidores` tiene 4
  canales, todos en inglés, y §R45 pide ≥ 5 en español. Sumar J. NARANJITO `UCffsCsXLSYObWFM8wf6vYSw`, Nith
  `UCu5gJnomK940WaZw6eGsYhQ`, Sancruje `UCXcqsCSJzyC4JSb-5ORzuOQ`, FrontClover `UCl-7he6koqg0QaVtnVgtpxA`, jarskate
  `UCKZnBXFvfIArHTAgalmP7zg` y El Gallagher `UCqCGmUbohDzDWmGQ-u3IssQ` (más, si quiere, zKarma `UCCuKxuH8z79Fdxso0EshInw` y
  MikelRid `UC94Y9rSXP6XHUwCQvOmn47g`) y la búsqueda «caida de cod zombies»; luego `ideas --actualizar` antes de la siguiente
  investigación. Mejora aparte (R05): `nucleo/ideas.py` solo pasa `relevanceLanguage`; con `"idioma": "es"` debería quedarse
  con videos cuyo `defaultAudioLanguage`/`defaultLanguage` empiece por «es».
- `prueba` rellenado el 3-dic en los 9 `publicados` (§R45 paso 5).

### 9. Los 3 temas (orden recomendado; el canal está libre desde hoy 3-dic 13:04 CDMX, 72 h tras ELIMINADAS)
**1. RECOMENDADO — Los villanos de los Zombies y cómo murieron.**
- Nuestra: Villanos ×1,06 total, ≈5 300 a 7 d (×1,30) y 10,1 subs/1000 (la mejor) · Mandela Zombies ×3,27 (eje).
- Fuera: OVERKILL ×9,23 (EN, mismo formato, https://youtu.be/CxuNUJ4hrSU) · Lalogri «10 JEFES finales de CoD Zombies» ×2,4
  (ES, https://youtu.be/cQ7AGXTh9bo) · El Gallagher, personajes de Zombies ≈×13 (ES, 2023, https://youtu.be/InX-Y6DRaVE).
- Variable: el universo del formato villanos (campañas → Zombies). Duración 14:30-15:30 (Villanos duró 17:32: recortar).
- Títulos: «Los 20 VILLANOS de los Zombies y cómo MURIERON» (46) · «Los 20 villanos de los Zombies de CoD y su FINAL real» (53).
  El número se ajusta a lo que se confirme con fuente.
- Filtro: el final de cada uno sale de intel, textos del juego o entrevistas; lo de la cinemática va como contexto. Richtofen
  ya fue el n.º 11 de Villanos (The Giant, Tag der Toten) y Monty y el Hombre Sombra el n.º 13 de ELIMINADAS: solo con dato
  nuevo o como contexto.
- Riesgo: Protagonistas ≈×0,28 → gancho con el villano más odiado en ≤ 10 s, nunca «Cómo acabó REALMENTE cada…». No es noticia.
**2. Lo cortado de UN juego: Black Ops 3 Zombies (tras medir ELIMINADAS el 7-dic; con el tema 1 en medio).**
- Nuestra: ELIMINADAS ≈×1,7 de Mandela 1-3 a 2,8 d (probablemente bajo Mandela Zombies), 50,6 % visto, 7,2 com./1000 (récord).
- Fuera: The Ozzy Lobby 5 de 5 en BO3: Shadows of Evil ≈×23 (https://youtu.be/LEhXKgjxxHo), Der Eisendrache ×6,0, BO3 ×4,74
  (https://youtu.be/75VMJ0nU5yU), Zetsubo ×4,56, Gorod Krovi ×3,68 (EN; en español solo con doblaje automático).
- Variable: el alcance (toda la saga → un juego). Abrir con Shadows of Evil. Sin repetir los n.º 15 y 13 de ELIMINADAS.
- §R46: contenido cortado (código, beta, entrevista, artbook); fuera los easter eggs que ya circulan. Duración 14-15 min.
- Títulos: «Las 20 ideas CORTADAS de los Zombies de Black Ops 3» (51) · «Las 20 cosas BORRADAS de los Zombies de Black Ops 3»
  (51) · «Las 20 cosas ELIMINADAS de Black Ops 3 Zombies» (46; repite la palabra del video anterior). No es noticia.
**3. Polémica en Zombies: las decisiones que casi matan el modo (solo con 20 puestos nuevos).**
- Nuestra: Mandela Zombies ×3,27 (eje). Fuera: Nith ×10,7 (https://youtu.be/cerMQC7Siek), zKarma ×17
  (https://youtu.be/6h_jejYgF7I), El Gallagher ×2,2 / ×1,3 / ×0,87 (https://youtu.be/fKQpVUnEKYo): 7 en español en 2026.
- Variable: el ángulo (saber oculto → polémica). Duración 14:30-15:30.
- Condición: lista de 20 decisiones con dato de bastidores y fuente que NO estén en ELIMINADAS (DLC 5 de BO2, Caos, salas de
  BO4, veto de MW2019, TranZit, Tessie, Blackout) ni en Mandela Zombies; si no salen 20, bajar el número o no hacerlo. Ángulo
  que nadie hizo: solo lo de 2026 (MW4 sin Zombies, último parche de BO7 Zombies el 5-nov, prueba gratis sin Zombies, el
  RUMOR de 2027), que hoy da ≈4 puestos, no 20.
- Títulos: «Los 20 ERRORES que casi MATAN a los Zombies de CoD» (50) · «Las 20 DECISIONES que casi MATAN a los Zombies de CoD» (53).
- Gancho: la prueba gratis de MW4 solo si sale el 4-dic; si no, dato dentro y gancho sin fecha. No es noticia.
- Reservas: Mandela Zombies «que TÚ recordaste» (sin «parte 2» en el título) · Short «qué pasó con Price» (antes, verificar la escena).

### Nota 8-dic (23:00 CDMX; la fórmula sigue vigente, sin `ideas --actualizar`; canal atrasado desde el 7-dic 19:05Z)
Fuentes: `yt metricas cronicas_cod 90` (`canales/metricas/cronicas_cod_2026-12-08.json`, 22:58) + `yt comentarios cronicas_cod`
(48 nuevos desde el 3-dic) + búsqueda web del 5 al 8-dic. 397 subs (+76 desde el 3-dic).
- **H-3dic, lectura temprana (formal el 11-dic, a 7 d):** VILLANOS de los Zombies (4-dic 19:05Z, 15:07) = 2 084 vistas a 4,4 d
  contra ELIMINADAS a la misma edad ≈4 100-4 500 (interpolada entre 3 352 a 2,8 d y 6 088 a 8,4 d; la recta da el piso)
  → **≈0,5× o menos: va hacia ✗ (< 0,6×)**. A su favor: 8,6 subs/1000 (17/1 976, ≥ 5,5 ✓). En contra: retención al 10 %
  (≈1:31) 0,54 contra 0,64 de ELIMINADAS; 42,2 % visto. Si el 11-dic se confirma < 0,6× → personajes de Zombies a «Evitar».
- **Plan del 29-nov:** ELIMINADAS a 7 d ≈5 400-6 000 (misma interpolación) = ≈0,41-0,45× de Mandela Zombies a 7 d (≈13 300)
  → banda 0,3-0,5× («en cola, no principal»). Pero con el tema 1 gastado y cayendo, la regla de H-3dic manda volver al saber
  oculto por juego → **el tema 2 (cortado de BO3) pasa a recomendado**; la banda solo baja la expectativa (≈×1,0-1,5 de la
  mediana, no ×3).
- **Señal nueva, sin separar:** el eje Zombies decae en serie como Mandela 1→2→3: Mandela Zombies → ELIMINADAS (≈0,43× a 7 d)
  → Villanos Zombies (≈0,5× de ELIMINADAS a la misma edad). ¿Cansancio de Zombies seguidos o tema más flojo? Mandela Zombies
  sigue vivo (17 913 el 3-dic → 22 932 el 8-dic, ≈1 000/día) y sigue trayendo recuerdos en comentarios. Si el cortado de BO3
  también queda < 0,5× de ELIMINADAS a la misma edad, el siguiente sale de Zombies (o va la reserva Mandela Zombies «que TÚ
  recordaste», que repite, no prueba variable).
- **Noticias 5-8 dic (§R49): ninguna de CoD con fecha en la ventana.** De 4+ días, solo dato: T1 Recargada de MW4 (2-dic: Ministry,
  Overflow, DMZ PvE, evento «War on Christmas»; https://www.callofduty.com/blog/2026/12/call-of-duty-modern-warfare-4-warzone-season-1-reloaded-announcement)
  · CoD Mobile T11 con Fallout (anunciada el 3-dic, sale el 9-dic; móvil, fuera del formato;
  https://www.callofduty.com/blog/2026/12/call-of-duty-mobile-season-11-winter-wasteland) · subasta Archives del 11-dic
  (anunciada en noviembre) · polémicas de MW4 (Itaewon, arte IA, SBMM: oct-nov) · «CoD 2027 sin Zombies» sigue siendo
  RUMOR. **Gancho futuro:** la prueba gratis de MW4 (18-21 dic) es noticia fresca solo para un video que salga del 18 al 21-dic.
- **Recomendado 8-dic = tema 2:** «Las 20 ideas CORTADAS de los Zombies de Black Ops 3» (51 c., pasa `revisar_titulo`) o
  «Las 20 cosas BORRADAS de Black Ops 3 Zombies» (44); 14:30-15:00; abre con Shadows of Evil; nada de los n.º 15 y 13 de
  ELIMINADAS; el gancho es la palanca (Villanos Zombies perdió 0,10 al 10 % contra ELIMINADAS). 2.º: reserva Mandela Zombies
  «que TÚ recordaste» (55 c.). 3.º: polémica (tema 3, solo con 20 puestos nuevos).
- **Comentarios (8-dic; ✗ = ya usados, fuera):** válidos si sale el 10-dic los del ≥ 30-nov (si sale el 11-dic, ≥ 1-dic).
  Críticas reales: **solo 1 para contraburla** (@darkscavenger313, 5-dic: «BO Cold War, BO6 y BO7 jamás debieron existir»;
  opinión segura de sí: ironía media que defiende los modernos, encaja con Overgear). Voz IA (@abrahamcuadras789 4-dic,
  @zilocom 2-dic) → al usuario, sin contestar (Evitar). @LuisArturoAngulo (1-dic, «me repites la misma frase… una y otra vez»)
  = posible queja justa: comprobar en el MASTER de ELIMINADAS, sin burla. → §R18 del 5-dic: **menos burlas, ninguna fabricada.**
  Agradecimientos: @danielzunigazaragoza2382 (5-dic, «ya me vi todos los videos del canal») · @aronchavi9004 (6-dic, «sub
  376… seguro se harán populares tarde o temprano») · @Viride13 (6-dic, «nuevo sub, número 373») · @JohnOropeza-ky4ow (4-dic,
  «tremendas ediciones… para ser una cuenta en desarrollo»; 5-dic, dato de «Damned» en BO1: comprobar) ·
  @AlexE.ElliottCaldentey (4-dic, «sub 289, muy informativos») · @joseabrahamrodriguez5198 (1-dic, «papeando a quién deja
  comentarios», sin la grosería) · @ivanr4778 (3-dic, ♥1: los comentarios «para poner a la raza en su lugar»; toca la voz IA:
  solo la parte de los comentarios) · sueltos: @doggo7607, @alaya3400, @mrcliver0 (= @ZombieConPerro), @ddguty7583. El remate
  de «¿y el 279?» ya salió: otro remate para los números de sub. Opinión amable (sin burla): @emiliosieck6429 (6-dic, Maxis
  y Richtofen comparten el puesto de BO2). Para el tema BO3: @titeritorealg8554 (5-dic, «campaña en modo zombie que empieza con
  un helicóptero» en BO3: comprobar qué modo es) · @tostaitasconajo6439 (5-dic, Kino en BO3 sin armas). Correcciones aún por
  comprobar: @flexedplace2087 (1-dic, ♥6, Kino/Five en WaW) · @operacionandroid5345 (2-dic, Fire Sale en Wii). **No usar:**
  @alexmaker261 (Thundergun: esa corrección ya salió en Villanos Zombies, §R46). Ideas: tier list de mapas (@v5x777, ya
  citado) · curiosidades de CoD 1 (@SargentoCaboose, ya citado) · cronología de los clásicos (@m300l4d).


## Alta del 2-nov-2026 (canal nuevo, 0 subs; informe `canales/metricas/ideas/cronicas_cod.md`)
- **Objetivo del usuario:** llegar al patrocinio de **Overgear**. Overgear vende *coaching*/boosting de CoD (página de Black Ops 7)
  y ya patrocina a Blame Truth «The CODfather» (539 mil subs). Pago estimado por video patrocinado: 217-543 US$ (SponsorRadar).
  Ya tenemos su contacto por Warcraft (Arseny Blokhin / Alice): ofrecer el canal como ampliación de la campaña cuando los
  largos rondan **5-10 mil vistas constantes** (umbral estimado, no publicado).
- **Por qué CoD en español:** los canales sin cara que crecen en CoD están en INGLÉS; en español casi no hay quien haga lore/curiosidades.
  - The Rabbit Hole (8 mil subs, mediana 38 mil, outlier 11,8): «115 datos de CoD Zombies para dormir» 542 mil, «50 cosas ELIMINADAS de Zombies».
  - OVERKILL no scope (3,5 mil subs): «Qué pasó con cada protagonista» 301 mil, «Cada villano explicado» 284 mil, «Ranking de protagonistas» ×3,2.
  - Fellow (7,5 mil subs): «Los efectos Mandela más raros de CoD» 328 mil (**×41,6**).
  - ThatWasAwesome (76 mil): «14-15 trucos y secretos de los desarrolladores» de Zombies ×1,5-×2,3.
  - Dee (2,3 mil): Zombies vividos en primera persona ×53 (necesita jugar; no es nuestro formato).
  - **Shorts:** MW4 es lo caliente: detalles de los desarrolladores (TiHOME ×63, 2,5 M; Vandal ×19,6 en español) y la historia de Price (Vyre 1-2 M cada uno).
- **Lo que NO:** guías de *Super Easter Egg* y *loadouts* (piden jugar a nivel experto y caducan); gameplay comentado.
- **Fórmula de arranque:** la de Warcraft/Tamriel (motor SECUENCIA YT, lista con cuenta regresiva, 12-16 min, pegatinas, MG nuevos,
  mapas con ruta, sonido original del juego, OST oficial) en tres ejes: (1) secretos/detalles/lo eliminado, (2) personajes y villanos
  explicados, (3) recopilaciones largas «para dormir» armadas con lo ya hecho. Cada largo da 2-3 Shorts.
- **Frecuencia y hora (provisional):** ciclo 3 días, 18:00 CDMX; se ajusta con datos tras los primeros 3 videos.
- **Nombre y voz (2-nov):** «Expediente 141» (@Expediente141); voz Damián de ElevenLabs (`BPwS5yO6aXvwg8auqNwS`), tono de sargento. **Pendiente:** kit de interfaz de CoD (`nucleo/mg_cod.py`).
- **A vigilar:** % visto ≥ 35 y vistas/día de los primeros 3 largos; qué eje gana (secretos vs personajes).
- **2.º video (3-nov, `ideas` de 60 d; 0 comentarios aún en el 1.º):** misma fórmula (lista con cuenta regresiva, 15-17 min) cambiando UNA variable, el tema.
  Candidatos: (A) **efectos Mandela de CoD** (Fellow ×41,6, 328 mil; canal chico = replicable; la prueba visual es el clip real contra «lo que recuerdas»);
  (B) **cómo murió REALMENTE cada villano de CoD** (OVERKILL: villanos ×2,8 y la misma fórmula en GTA ×6,0); (C) **secretos de los desarrolladores de Zombies**
  de un solo juego (ThatWasAwesome ×1,5-×2,3 en 3 videos seguidos = no fue suerte). Shorts: detalles de MW4 y la historia de Price (Vyre 1-2 M cada uno).
- **Lección del 1.er video (3-nov, corrección del usuario):** el guion se escribe para INVOCAR IMAGEN (cada frase nombra algo visible) y el gancho del primer minuto va saturado de MG y pegatinas (elemento nuevo cada 2-3 s, cortes rápidos con otros clips). Ningún tramo > 4 s con el clip solo; meta ≥ 5 MG y ≥ 5 pegatinas/min. Detalle: `docs/estilo_secuencia_yt.md` § REGLA DE ORO «SIN TRAMOS VACÍOS».
- **Parte 2 de Mandela (`cod_mandela2`, 14-nov-2026):** la parte 1 (6 780 vistas, 35 % visto) se repitió cambiando UNA variable: «que TÚ recordaste» = 4 de los 20 efectos los mandó la gente y se enseña su comentario (7 comentarios en pantalla, 2-3 críticas con contraburla). 15:27, 108 clips, 232 efectos (≈5,5 pegatinas/min, MG 7,3/min), 4 fusiones «así se fabrica un efecto Mandela», 7 sonidos nombrados audibles (Gaz, Savages, Lullaby, 115…). Miniatura = la de la parte 1 (expediente + sello «NUNCA PASÓ») con Gaz in-game, la M1911 y un «2» amarillo enorme. **A medir a 7 días contra la parte 1:** si la serie aguanta, parte 3 con comentarios nuevos.
- **Lecciones de producción (`cod_mandela2`):** (1) el metraje < 720p entra como «ventana de archivo» (`videos/cod_mandela2/_archivo.py`, marco ámbar sobre el mismo clip desenfocado); (2) `bajar --q` no toca beats con id fijo ni `_archivo`: se edita `busquedas.json`; regenerar `busquedas.json` con el script borra las entradas `_archivo` (guardarlas antes); (3) violencia en el puesto 2 (Weaver/Pyle): clip cortado antes del impacto, comprobado en el MASTER; (4) si `verificar` cae por memoria/CUDA porque otra sesión usa la GPU, la parte de Whisper ya impresa vale y el desfase + hoja se rehacen en CPU leyendo solo un tramo del audio.
- **3.er eje probado: villanos (`cod_villanos`, 17-nov-2026):** «Cómo murió REALMENTE cada villano de Call of Duty», cuenta regresiva de 20 (de World at War a MW4), 17:31, 122 clips, 232 efectos. Cambia el EJE respecto a Mandela (de secretos a personajes). MG nuevos `C.acta` (acta de defunción con foto, causa y sello «confirmado / sobrevivió / depende / sin cuerpo») y `C.bajas` (tablero de bajas por saga que se va tachando), 3 mapas con ruta (Kravchenko, Zakhaev, Makarov), 7 citas audibles del juego con la voz callada («I gave you that arm», «We are invading», «Tried?», «Martyr me», «My name is Viktor Reznov», «Off the list», el teléfono de Al-Asad). Comentarios: 3 críticas con contraburla (voz IA ×2, «no me suena ninguno»), 3 agradecimientos y 1 queja justa (voz forzada → Damián más plano). **A medir a 7 días contra Mandela 2 (2 705 vistas, 51 % visto):** si el eje personajes gana, seguir con «qué pasó con cada protagonista» (OVERKILL ×3,2).
- **Lecciones de producción (`cod_villanos`):** (1) en SECUENCIA `video --rehacer` re-renderiza TODO (no hay segmentos): un arreglo = un render; (2) los bucles de etapas en segundo plano cortan al primer error, o `final` pisa el MASTER con un video a medias; (3) `ambiente_por` antes de `bajar`; (4) el `acta` calcula sus marcas solo (fila por fila desde su ancla), así el sello no se sale del tramo.

## Fórmula del 29-nov-2026 (historial; la sustituye la del 3-dic) — `yt metricas cronicas_cod 90` + `ideas cronicas_cod --actualizar` del mismo día
- **Lo nuestro:** 228 subs, 35 mil vistas en 90 d, 42,8 % visto medio; 53 % hombres 25-34, MX/AR/CL/CO/ES. Lo que más rápido sube es **Zombies**: «20 EFECTOS MANDELA de los Zombies» 7 773 vistas en ~5 d (el mejor arranque del canal). Mandela genérico se cansó (parte 3 = ×0,46). Personajes: villanos ×1,28 (5,7 mil), protagonistas lento (799 en 2 d).
- **Fuera:** MZC «OBSCURE Zombies Trivia you don't know» ×4,55 / ×2,2 / ×1,6 en varias partes (formato que repite = no fue suerte); The Rabbit Hole «50 cosas ELIMINADAS de Zombies»; BEQA «nombres reales de las armas de MW4» ×4,5 (1 M); Shorts de Price (Vyre) millones.
- **Fórmula:** lista con cuenta regresiva de 20, 15-16 min, SECUENCIA YT + `mg_cod`, voz Damián plana; **eje Zombies × secretos DE VERDAD** (R46: lo que el jugador normal no vio: contenido eliminado, código, betas, entrevistas). Siguiente apuesta = **«Las 20 cosas ELIMINADAS de los Zombies de Call of Duty»** (cambia UNA variable respecto a Mandela Zombies: de «lo que recuerdas mal» a «lo que nunca llegaste a ver»). Reservas: nombres reales de las armas de MW4/BO7; «qué pasó con Price» como Short.

## FÓRMULA VIGENTE (31-dic-2026) — hueco lun 4-ene-2027 13:00 CDMX (§R45; `ideas` del 25-dic, 6 días: sin `--actualizar`)
**Lo nuestro** (`canales/metricas/cronicas_cod_2026-12-31.json`): 1 390 subs · 141 814 vistas en 90 d · 46,8 % visto · 567 MXN en 90 d · TV 33 %.

| Video (Zombies, en orden de salida) | vistas a edad parecida | hoy | ret. 10 % | ret. final |
|---|---:|---:|---:|---:|
| MITOS | 4 194 a 4,0 d | 8 822 | 0,668 | 0,250 |
| SIN RESOLVER | 12 091 a 4,0 d · 23 466 a 7,3 d | 35 481 | 0,661 | 0,231 |
| CAMBIOS | 4 982 a 4,3 d · 5 696 a 7,8 d | 6 015 | 0,647 | 0,300 |
| EASTER EGGS | 6 448 a 4,8 d · 7 877 a 7,1 d | 7 877 | 0,662 | 0,319 |
| PERTURBADORES | 6 297 a 4,1 d | 6 297 | 0,677 | **0,350** |

- **Qué funciona:** Zombies de toda la saga, 20 puestos, 15-16 min, cierre corto (el final sube video a video) y una emoción u objeto claro en el título.
- **¿Cansancio de Zombies? Los datos no lo apoyan.** Los dos últimos largos con curva van por encima de MITOS y CAMBIOS a la misma edad, y retienen más. **Ojo:** el canal
  pasó de 577 a 1 390 subs desde el 18-dic, y eso empuja el arranque; con 10 Zombies seguidos la hipótesis sigue abierta. PROHIBIDOS salió hoy: sin lectura.
- Fuera de Zombies: PROTAGONISTAS 1 622 · Mandela 3 2 743 · 30 MISTERIOS 4 139 (pero 57,6 % visto, el mejor del canal) · VILLANOS 6 467.
- **H-29dic (PROHIBIDOS)** se lee el 7-ene y **H-25dic (PERTURBADORES)** el 3-ene: si PERTURBADORES cierra < 7 mil a 7 d, revisar esta elección antes de grabar.
- **Noticias ≤ 3 días (§R49):** busqué y no encontré ninguna con fecha comprobable. Los tres temas son atemporales.

**Los 3 temas**
1. **«Los 20 secretos de las ARMAS de los Zombies de CoD» (50) ← ELEGIDO.** Ángulo: lo que el arma lleva escrito, lo que esconde su nombre y lo que se quedó en el código.
   - Nuestra: misma plantilla que PERTURBADORES y EASTER EGGS; una variable, el objeto (lugar → arma).
   - Fuera, reciente: zKarma (ES) «TODAS LAS ARMAS ESPECIALES… de PEOR a MEJOR», 14-dic, 65 834, ×1,13 (https://youtu.be/qbWhHpeZvcw) · corto «Todas las RAY GUN», 9-dic, 121 315, ×2,67 (https://youtu.be/gKzAVEg8d-Q).
   - Fuera, de siempre (vistas totales): StaminAbs «An interesting fact about every wonder weapon» 1,41 M en 16:08 (https://youtu.be/AHR_FWVrrR8) · Tim Hansen «History of Wonder Weapons» 1,09 M (https://youtu.be/fu1yG_DAKJ0) ·
     Lalogri (ES) «Las 10 Armas Especiales más Poderosas» 1,56 M (https://youtu.be/jB14NsSrE0w). En contra: «The Missing Weapons of Black Ops Zombies» ×0,38 (https://youtu.be/3ICGuB_IysA): lo CORTADO no jala, el secreto sí puede.
   - En español vi rankings, historia y poder; no vi una lista de secretos escondidos en las armas (búsqueda corta, no exhaustiva).
   - Duración 15:00-15:45. Riesgo: que suene a clase de nombres; por eso el n.º 1 es la madre en el Pack-a-Punch y hay 4 sonidos originales.
2. **«Los 20 detalles de los Zombies que NUNCA notaste» (48).** Ángulo: cosas a la vista en los mapas. Nuestra: CAMBIOS (6 015) y Mandela Zombies (25 113).
   - Fuera: KrazyRabb1t «Details You May Have Missed» 905 mil / 855 mil / 775 mil (https://youtu.be/RGGeXqj0Ep0) · MrDalekJD «15 Things You NEVER NOTICED» 567 mil (https://youtu.be/7fbXZVQFFQM) · JuggerWicho (ES) «50 Cosas que no sabías» 1,98 M (https://youtu.be/i3yO5mmTGiQ).
   - 15 min. Riesgo: se parece a CAMBIOS y PROHIBIDOS, y ya gastamos unos 200 puestos de Zombies: mucho cruce que revisar.
3. **«Los 20 secretos OCULTOS del primer Black Ops» (44).** Ángulo: campaña y multijugador, sin Zombies; es la prueba limpia del cansancio.
   - Nuestra: 30 MISTERIOS (4 139; 57,6 % visto) y VILLANOS (6 467). Fuera: Captain Eggcellent «20 INSANE Hidden Details In Black Ops» 1,38 M (https://youtu.be/CJtOVVcdipU) y Cold War 1,38 M (https://youtu.be/ikQ_dWOqwU8).
   - 15 min. Riesgo alto: un solo juego (BO3 cortado, 4 940) y fuera de Zombies. Toca si PROHIBIDOS cierra < 5 mil el 7-ene.

**Por qué el 1:** tiene señal en español de este mes, referencia larga del mismo formato y duración, y 20 puestos ya armados con fuente (`canales/formula/_expedientes/cod_4ene.md`). El 2 repite
demasiado lo nuestro y el 3 es una apuesta que conviene hacer con la lectura del 7-ene en la mano.
- **Evitar en el 1:** contarlo como «armas eliminadas», repetir lo de la Wunderwaffe, la Ray Gun de campaña o la Thundergun recargada, y más de 6 puestos seguidos de nombres.
- **Atlas:** ≤ 10 % y solo al inicio (§R64); candidata: el Himalaya de la Baby Gun. También puede ir sin Atlas, como PROHIBIDOS.
- **H-31dic (lectura 11-ene, 7 d):** ✓ si ≥ 8 mil y ret. 10 % ≥ 0,64 → «armas» rota con «sin resolver» y «perturbadores»; ✗ si < 5 mil → el siguiente sale de Zombies (tema 3).
