# Fórmula — Radio Yermo (`radio_yermo`, Fallout)

## FÓRMULA VIGENTE — investigación del 2026-12-15, corregida tras revisión (RGC §R45; manda sobre las de abajo, que quedan como historial)
> **Prioridad de canales (el usuario, 15-dic-2026):** Warcraft → **Radio Yermo** («demostró ser canal muy bueno») → Tamriel → Runa. El ciclo de 3 días a las 12:00 CDMX sigue, pero **el hueco del mié 16-dic se pierde**: no hay ningún `fo_*` en obra, la GPU de hoy es de `wow_16dic` (MASTER esta noche, sale el 16 a las 09:00) y además las 12:00 CDMX del 16 (18:00Z) quedan a 71 h 58 min de ENEMIGOS de NV (13-dic 18:02:05Z; `separacion_min_horas` = 72). **Siguiente hueco realista: sáb 19-dic 12:00 CDMX (18:00Z)**, arrancando el guion el 16-dic en cuanto salga Warcraft. Ese día también le toca a Warcraft por su ciclo (09:00): GPU compartida, Warcraft primero.
> **Atlas (§R64, piso del 13-dic):** 20-30 % del video, cargado al inicio, nada en el último 30 %. La Commonwealth y ENEMIGOS de NV quedaron en **13 % = ERROR**. Ritmo para planear: ≈ 65 s de Atlas por hora en la Commonwealth (162 s entre las 14:20 y las 16:45 del 9-dic, según su ESTADO) y 35-40 s/h en Warcraft (§R64). El 20 % de 20 min (240 s) ≈ 4-7 h; el de 35 min (420 s) ≈ 6,5-12 h.

Fuentes: `yt metricas radio_yermo 90` del 15-dic (`canales/metricas/radio_yermo_2026-12-15.json`, comparado con los cortes del 26-nov, 30-nov, 2, 8 y 10-dic) + `ideas radio_yermo` del 9-dic 04:58 UTC (6,4 días: sin `--actualizar`) + lectura dirigida de solo lectura a la API (~475 de cuota: 7 competidores, 3 búsquedas en español de 60 días, «fallout» 14 días) + 2 búsquedas con yt-dlp SIN límite de fecha («fallout canadá», «fallout qué pasó con canadá») + `nucleo/ret_comentarios.py radio_yermo` + `yt comentarios radio_yermo` (216 en 21 días, 60 nuevos desde el 10-dic; `comentarios.usos()` = 46 comentarios de 31 autores ya usados ✗) + búsqueda web de noticias (15-dic). vidIQ y Nexlev apagados. La API no da impresiones ni CTR: las miniaturas no se comparan con números. La Fallout Wiki no abrió (402/403): lo que dependa de ella queda «por verificar».

**Lo nuestro (15-dic): 2 170 subs, 223 010 vistas, 9 públicos (7 largos + 2 Shorts). 90 días: 195 543 vistas, 834 531 min vistos, 612 s y 47,1 % de media, +2 048/−106 subs, 764,76 MXN (3,91 MXN por mil vistas; monetización pedida el 11-dic).** Mediana de los largos con > 7 días = 41 139.
| video | dur | edad nominal | vistas | × med | vistas/día 10→15-dic | % visto | s por vista | subs (por mil) | min vistos (% canal) | comentarios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Los 25 refugios más MALVADOS | 39:29 | 23 d | **57 903** | **×1,41** | 4 495 | 44,0 | **1 043** | 248 (4,9) | **320 542 (38 %)** | 14 |
| Las 15 cosas que NUNCA… FO4 | 14:03 | 27 d | 47 607 | ×1,16 | 1 303 | **52,7** | 444 | **446** (9,9) | 146 922 (18 %) | **101** |
| 15 ENEMIGOS ocultos de Fallout | 15:24 | 20 d | 41 139 | ×1,00 | 1 024 | 48,9 | 451 | 310 (7,9) | 124 066 (15 %) | 26 |
| FO3: Yermo Capital DESPUÉS | 17:08 | 13 d | 30 694 | ×0,75 | 870 | 47,2 | 485 | 335 (11,7) | 99 343 (12 %) | 32 |
| FNV: Mojave DESPUÉS | 20:13 | 10 d | 12 008 | **×0,29** | **260** | 51,4 | 623 | 152 (**13,2**) | 60 976 (7 %) | 46 |
| FO4: Commonwealth DESPUÉS | 21:05 | 5 d | 27 585 | inmaduro | **~5 400** (568 → 27 585) | 45,6 | 576 | 205 (10,6) | 82 371 (10 %) | 48 |
| 15 ENEMIGOS ocultos de New Vegas | 16:39 | 2 d | 5 842 | inmaduro | ~2 900 de media | sin datos | — | — | — | 21 |
| Shorts (osa de circo / refugio GARY) | <1:15 | 15 / 18 d | 965 / 142 | — | — | 54,9 / 41,5 | 29 | 2 / 0 | — | — |
- **Ojo con la «edad»:** los 3 primeros largos estuvieron dormidos hasta ~1-dic (corte del 30-nov: NUNCA 20 vistas, ENEMIGOS 19, refugios 15). Su edad real de empuje es la misma; se comparan por FECHA de calendario, no por `publishedAt`.
- **El lore largo repuntó:** refugios iba ×0,76 el 8-dic y hoy es el n.º 1 en vistas y en minutos (38 % del canal): de 24 950 a 57 903 en 7 días. Su ritmo (4 495/día) es el **2.º del catálogo y el más alto de un video con > 7 días** (el 1.º es la Commonwealth, ~5 400/día en la misma ventana). Es n = 1 y el repunte coincide con la serie DESPUÉS (sugeridos = 26 % de los minutos): la regla «evitar 30-40 min» del 8-dic queda **en duda y se re-prueba**, no refutada.
- **Serie DESPUÉS con FO4 = el arranque más rápido del canal:** Commonwealth 27 585 a los 5 días (Mojave 10 706 a la misma edad: ×2,6; Yermo Capital 23 883 a los ~6,5 días), con la miniatura puesta tarde (10-dic, la hizo el usuario).
- **New Vegas se reparte peor:** el Mojave tiene la mejor curva de la serie (53 % a la mitad) y la mejor conversión (13,2 subs por mil), pero YouTube lo dejó de empujar (10 006 a los ~3,5 días y luego solo 2 002 en los ~6,6 días siguientes); ENEMIGOS de NV va a ~2,9 mil/día contra ~5,4 mil de la Commonwealth. **Pista, no conclusión** (NV tiene 2 días; sin CTR no se sabe si es la miniatura). Encaja con las búsquedas: «fallout 4» 148 contra «fallout new vegas» 6.
- **Listas «NUNCA» y «ocultos» por fecha de calendario: NUNCA va arriba en cada corte** (8-dic 37 130 contra 32 973; 10-dic 41 092 contra 36 019; 15-dic 47 607 contra 41 139 = +16 % para NUNCA). NUNCA FO4 es además el que más suscriptores trae (446) y el que más se discute (101 comentarios): las listas provocan discusión; el más visto (refugios) es el que menos se comenta.
- **Duración:** 14-16 min = 444-451 s y 49-53 %; 17-21 min = 485-623 s y 45-51 %; 39 min = 1 043 s y 44 %. El punto dulce 18-22 min del 8-dic ya no se sostiene.
- **Retención típica (mediana de 6 largos):** 0,64 al 10 % (se va ~36 % al inicio), 0,48 a la mitad, 0,39 al 90 %, **0,24 al final: el último 10 % pierde ~15 puntos** (cierre, promo y pantalla final). NUNCA FO4 tiene la mejor meseta (0,475 al 90 %) y la peor caída final (0,186). Subs ven 51,7 %, no subs 46,8 %; el 96,5 % de las vistas es de no suscritos.
- **Tarjetas de comentarios (§R50, medidas hoy; muestra chica):** 19 tarjetas en los timelines, **12 medibles, todas de solo 2 videos** (Mojave y Commonwealth): ×0,69 de pérdida frente a los 90 s de alrededor, −1,2 % de audiencia neta (en conjunto ayudan). Por posición: ×0,89 antes del min 5; **min 5-12 con n = 3** (Mojave 5,3 min ×0,48 · Mojave 10,4 ×1,91 · Commonwealth 9,9 ×1,80: la «mediana ×1,80» la decide una tarjeta); ×0,63 después del min 12, pero ahí está la peor de todas (Mojave 17,2 min ×2,05). **Hipótesis, no regla.**
- **Tráfico 90 d:** exploración/inicio 169 920 (86,9 %; 3,3 min por vista), sugeridos 16 759 (8,6 %; **12,9 min por vista = 26 % de los minutos**), búsqueda 1 216 (0,6 %), Shorts 943 (0,5 %), enlaces externos 145; **la pantalla final trae 29 vistas** (la promo desde Tamriel no se puede medir). **Dispositivos:** móvil 47,7 %, PC 27,0 %, **TV 24,1 %**. **Países:** MX 66 813, ES 42 163, AR 24 034, CL 16 712, CO 10 585. **Público:** hombres 25-34 (51,6 %), 35-44 (22,3 %), 18-24 (13,7 %).
- **Búsquedas que nos encuentran:** «fallout» 155, «fallout 4» 148, «radio yermo» 42, «fallout 3» 13, «fallout temporada 3» 10 (sin video), «cronicas del yermo» 7 (buscan a Croni), «fallout new vegas» 6, «fallout lore» 5 (sin largo de lore general), «fallout 76» 4 (cero videos). Toda la búsqueda = 0,6 %: no da para un video de búsqueda.

**Fuera (× sobre la mediana de largos de cada canal; lectura del 15-dic, `yermo_fuera.json`):**
| canal (subs) | video | × | vistas | dur | enlace |
|---|---|---:|---:|---:|---|
| **AltFall (36 mil, EN; canal chico)** | Fallout's Canada Should Be a Nightmare, and Here's Why | **×56,7** | 323 100 en 12,8 d (25 202/día) | 47 min | https://youtu.be/r-7PJ81rPCY |
| Synonymous (342 mil, EN) | Canada Didn't Stand a Chance (13-feb-2026) | ×1,4 | 143 651 | 12 min | https://youtu.be/7yGP-UPxoN4 |
| Scoottwoo (2 490, EN) | Every Fallout Creature Explained | ×219 | 243 973 | 248 min | https://youtu.be/Gf2XAoNHL4M |
| Primeros (18 mil, **ES**; no es Fallout) | Apocalipsis Nuclear: 30 Días Sin Poder Salir | ×44,4 | 988 621 | 35 min | https://youtu.be/ZgE5SrItQFM |
| Thomas Xplores (163 mil, EN; **mediana de largos 1 399, hundida por su serie de Skyrim «100 %»**) | What You Missed In The Slog / Longfellow's Cabin / Beaver Creek Lanes / Waves Crest Orphanage / Acadia (FO4) | ×26,1 / ×10,8 / ×6,9 / ×4,6 / ×4,3 | 36 560 / 15 068 / 9 658 / 6 412 / 6 062 | 24-28 min | https://youtu.be/12miMxJwd5E · https://youtu.be/podezpFL1sU · https://youtu.be/jB7WwgrRe4o · https://youtu.be/YYkc0lk-XXI · https://youtu.be/MxuBI24i0jQ |
| ghoul explains (59,5 mil, EN) | What Happened To The Capital Wasteland After FO3? / …The Ocean / …Space / …The Commonwealth After FO4? | ×9,7 / ×9,2 / ×6,25 / ×4,04 | 288 808 / 272 550 / 185 680 / 120 064 | 39 / — / 120 / 93 | https://youtu.be/OPckNn1j2rE · https://youtu.be/CuUSBrQfMo4 · https://youtu.be/u4FAjSiixMU · https://youtu.be/_M8xGg4ongY |
| ghoul explains (lugares) | What's Really Inside The Glowing Sea? / The Cosmic Horror Fallout Never Explains / What Fallout's Seemingly Ordinary Places Are Hiding | ×5,96 / ×2,08 / ×1,8 | 177 132 / 61 772 / 53 435 | 44 / 146 / 116 | https://youtu.be/hzi6UmiAozo · https://youtu.be/w0qbZ9p8jCE · https://youtu.be/3NAkyX0ZbM4 |
| **Centhanos (5 270, ES; chico)** | ¿Qué pasó con ESPAÑA…? / ¿…MÉXICO…? / 23 de octubre de 2077 / El ENCLAVE nunca desapareció / Qué sabemos de CHINA | ×7,76 / ×4,12 / ×2,78 / ×1,64 / ×1,16 | 253 472 / 134 582 / 90 947 / 53 671 / — | 13 / — / 24 / 19 / — | https://youtu.be/jfNfQdGKnJg · https://youtu.be/k7M9D6n9GxY · https://youtu.be/9HIwcQP2Xgs · https://youtu.be/JGbCVwZEK3A · https://youtu.be/R25JIKWSHzI |
| Wastelander (14,2 mil, EN) | Hidden FNV Enemies / Hidden FO4 Enemies / FNV Things… P3 / FO4 Things… P3 | ×6,37 / ×3,02 / ×3,82 / ×2,47 | — | — | https://youtu.be/07T-yfvlRXg · https://youtu.be/ysCWqwml6pY · https://youtu.be/qramomN9gY4 · https://youtu.be/pR0XS7EK880 |
| Oxhorn (1,77 M, EN) | The Day the Bombs Fell / The Vehicles of Fallout | ×3,52 / ×1,21 | 655 250 / 226 294 en 7 d (31 532/día) | — / 46 min | https://youtu.be/fRqCBUVBae8 · https://youtu.be/po1ZG1ICXx4 |
| Constellations Gaming (91,3 mil, EN) | The Secrets in Fallout 4 Nobody Talks About | ×2,56 | 190 633 | 53 min | https://youtu.be/T4VDFnTH95E |
| Nukewar (166, ES) | El Enclave: la historia completa | ×2,1 | 9 357 | — | https://youtu.be/dOhqH2tirpo |
| crow IN chains (63,6 mil, MX) | El lore COMPLETO del mundo en FALLOUT: Continentes y Océanos | ×1,26 | 26 612 en 9 d | 44 min | https://youtu.be/sG4yVMGjWtg |
- **Cortos:** Horror Helix «FNV Creepypasta The Forgotten Deathclaw» ×19,7 (https://youtu.be/SQxh7Z2qY9E); Thomas Xplores «Lexington's Hidden Raider Penthouse» ×22,1 (https://youtu.be/SyuODWcDJPk); MyKidIsBroken ×15,1 (https://youtu.be/4N_7aw5zExw); SparkMark ×13,4/×9,1; Lychen ×3-×3,7; Croni (ES) «El INICIO PERFECTO de FO3» ×4,4 (https://youtu.be/MJ-Q_WU5Xw0). Todo en inglés salvo Croni.
- **ghoul explains tiene la misma serie «what happened to…» y salió ANTES que nosotros** (Yermo Capital 18-nov y Commonwealth 1-dic, contra nuestro 2-dic y 10-dic); su Mojave (13-dic, https://youtu.be/yR_xH-3H04A, ×0,7 a 2,2 d) es la siguiente entrega de su propia serie. Es señal de fuera, no copia. Lo de Centhanos con Megaton (1,9 d, ×0,23) tampoco es copia: no tenemos video de Megaton. Centhanos «Cómo SOBREVIVIERON los ANIMALES…» = ×0,28 a 8,9 d: **las criaturas no le funcionaron en español**.
- **Canadá en español (yt-dlp sin límite de fecha, 25 resultados):** ningún video dedicado; Canadá sale dentro de los de «todos los países» (el baúl de los conocimientos inútiles, «¿Qué pasó en OTROS PAÍSES en FALLOUT?», 1 037 302 vistas, abr-2024; Centhanos «El mundo de Fallout estaba condenado ANTES de las bombas», 147 596). En inglés hubo una ola con la T2 de la serie (ene-feb-2026: Honored Madman 30 214, Synonymous 143 651; Prime Video subió «Overseer Steph's Origin Story») y otra con AltFall (2-dic).
- **Noticias (§R49): NINGUNA ≤ 3 días sirve.** 12-13 dic: solo notas de Screen Rant/GAMINGbible sin fuente oficial (un mod de FO4 con vehículos, juegos indie «tipo Fallout», «New Fallout 4 Expansion Officially Unveiled» = no aparece en ninguna fuente oficial, parece un mod); 14-15 dic: nada. Solo como dato: **tráiler de la T3 de la serie** (The Game Awards, 10-dic, 5 días: Liberty Prime, Aaron Paul y Manny Jacinto, verano de 2027 sin fecha; ningún video de reacción rompió su media en esos 5 días), reality «Fallout Shelter: The Experiment» (13-ene-2027, una sola fuente), Overwatch × Fallout (~8 d), FO76 «World Pets» (1-dic) y Raven Rock (Enclave, verano 2027), remasters FO3/NV sin fecha (17-jul).

**Cruce (§R45: señal de TEMA = el mismo tema despega en ≥ 2 canales de fuera; señal de FORMATO = la misma forma en ≥ 2):**
1. **Formato «¿Qué pasó con [lugar/región]?»: señal fuerte de FORMATO** (AltFall ×56,7 · ghoul explains ×4-×9,7 · Centhanos ES ×7,8/×4,1 · crow IN chains ×1,3) + nuestra serie DESPUÉS (Commonwealth = el arranque más rápido del canal). **Tema Canadá:** 2 canales fuera en inglés (AltFall ×56,7, Synonymous ×1,4) y ningún video dedicado en español en 25 resultados = **hueco probable en español, no confirmado** (Canadá ya se tocó dentro de «todos los países», con 1 M de vistas). España, México y China ya los hizo Centhanos; océanos y continentes, crow IN chains.
2. **Lore largo de lugares oscuros (35-47 min):** nuestro refugios ×1,41 (38 % de los minutos) + ghoul explains con lugares (Glowing Sea ×5,96, Cosmic Horror ×2,08, Ordinary Places ×1,8: **un solo canal** para el tema) + el formato largo que despega fuera (AltFall 47 min, Constellations 53 min, Oxhorn 46 min). El público ve en la tele (24 %) y los sugeridos dan 12,9 min por vista. La apuesta se sostiene sobre todo en lo nuestro.
3. **«Lo que te perdiste / ocultos» en FO4:** Thomas Xplores (5 de 5 videos FO4 sobre su mediana; 6 062-36 560 vistas) + Constellations ×2,56 + Wastelander FO4 ×2,47-×3,02 + nuestro NUNCA FO4 (446 subs, 101 comentarios). En español no lo hace nadie de los fijos.
4. **FO4 es el juego de nuestro público** (búsquedas, NUNCA, Commonwealth); New Vegas retiene y convierte pero se reparte peor: **pausar NV como protagonista hasta que ENEMIGOS de NV cumpla 7 días (20-dic)**.

**Fórmula (15-dic):**
1. **Dos formatos que se alternan, ambos sobre LUGARES:** (a) «qué pasó con [lugar/región]» de **20-25 min** por capítulos, y (b) un **largo de lore de lugares de 30-40 min** cada 3.er video (se re-prueba). Las listas de **14-16 min** quedan como tercer formato, solo de FO4 (es donde se hacen los suscriptores), **sin repetir la plantilla «15 … ocultos que casi nadie vio»** (ya van ENEMIGOS de Fallout y de NV): la próxima lista, al menos 2 videos de otro formato después de ENEMIGOS de NV.
2. **Orden de juegos:** FO4 > FO3 > NV mientras NV no demuestre reparto; FO76 sigue sin video (4 búsquedas y 2 pedidos con ♥: candidato cuando haya noticia ≤ 3 días o un lugar de FO76 con señal fuera).
3. **Títulos para el INICIO:** juego o número al principio, 1-2 palabras en MAYÚSCULAS, **40-55 caracteres** (refugios mide 39: no repetir), promesa de curiosidad, sin años discutibles; la búsqueda no trae nada (0,6 %).
4. **Kit Atlas Pip-Boy + clips reales**, **20-30 %** cargado al inicio (§R64), planeado con el ritmo medido tras la 1.ª toma (§R61 24) y con la fecha puesta por ese ritmo.
5. **Tarjetas de comentarios:** cada agradecimiento con anécdota y remate (§R50). Sobre la posición solo hay hipótesis (n = 3 en el min 5-12): medirla, no imponerla.
6. **Cierre corto:** el último 10 % pierde ~15 puntos → cierre, promo y pantalla final compactos (la pantalla final trae 29 vistas en 90 días: no vale alargarla).
7. Ciclo de 3 días a las 12:00 CDMX con ≥ 72 h de separación real (si el anterior salió a las 18:02Z, el siguiente no antes de las 18:03Z); Shorts sin prioridad (0,5 %).
8. Al subir: `formato` y `prueba` en `publicados` (hoy vacíos en todos) y registro a los 7 días (§R11).

**Evitar:** prometer el 16-dic; NV como protagonista antes del 20-dic; Shorts como motor; reaccionar al tráiler de la T3 (5 días, §R49) o afirmar algo de la T3 sin fuente; «New Fallout 4 Expansion» (13-dic, sin fuente oficial); México/España/China/Megaton (Centhanos) y océanos/continentes (crow IN chains): sería copia; **criaturas en español** (Centhanos ×0,28); «qué pasó con Liberty Prime/el Enclave DESPUÉS» como tema entero: sus destinos ya se contaron en Yermo Capital y Commonwealth (Liberty Prime 4 y 2 menciones en sus guiones; Enclave 12 en Yermo Capital) y en español ya lo hicieron Centhanos (×1,64) y Nukewar (×2,1); especular sin marcarlo; años en el título que las fuentes no cuadran (la anexión de Canadá: 2072-2077 según la wiki/Nerdist/Omelete; «2076» viene del Fallout Bible); repetir que el final de la Hermandad es canon por el Prydwen de la serie (ver comentarios); una 3.ª lista «15 … casi nadie vio» seguida; comentarios ✗ y otra contraburla sobre la IA (ya se respondió en la voz del Mojave y de ENEMIGOS de NV); Atlas < 20 %.

**Comentarios (15-dic; §R18 = solo ≤ 10 días al publicar: para el 19-dic valen los del 9-dic en adelante):**
- **Corregir sin burla, verificando antes en la Fallout Wiki:** el **Prydwen de la serie** (`Ugz5mRTdVEclLNNcoAp4AaABAg` @gatobosshunter382 ♥4 + `UgyuiA9aaD1kfcoFTzJ4AaABAg` ♥5, 10-dic: la nave de la serie ya existía en un flashback y el final de la Hermandad no está canonizado; eco en broma de @Flamethrowersone) → si tienen razón, se corrige lo dicho en la Commonwealth; **Preston** (@ZeonicFenrir 9-dic); **Refugio 81** (@Drackmack117 10-dic); **Refugios 68 y 69** (@Hyugadani ♥4, 10-dic). Caducan antes del 19-dic: Mamá Murphy (@RadiackDrone, 5-dic), puesto 11 (@enzoquiriconi8948, 5-dic), Nuka-World (@ceferinoceballos-p5o, 6-dic), Mojave 19:04 (@KarjalaKaunis, 6-dic), Refugio 76 (@manuelato100, 5-dic).
- **Agradecimientos con anécdota (≥ 4):** @Mike.Revan69 14-dic (en personaje, trae a Albóndiga), @emanuelmedina6927 ♥1 14-dic (sintoniza Radio Yermo en el trabajo), @marcokhan5587 ♥1 14-dic (nos ve a la 1 de la mañana y no se duerme hasta acabar; remate propio, NO cita suya: «la emisora no tiene toque de queda»), @federicocataldo1447 14-dic (nos confunde con el locutor de New Vegas), @odyntxo1759 11-dic (miles de horas y aún se sorprende: valida §R46), @ELYISUS259 11-dic (saludo desde Jacobstown), @jorgealvarez6724 14-dic (Quarry Junction en nivel 5-6 con rifle de caza), @Ranger_de_desierto_2076 14-dic (le costaron Royez y Gaius Magnus). Suplentes: @moncayoguerrero… 14-dic, @boschcervant9839 ♥2 11-dic, @The_RealNappa 10-dic, @BetterCall_NukaLurk ♥1 10-dic. @DonzenLeo (7-dic) elogia la voz, no critica, y caduca el 17-dic: fuera.
- **Críticas con burla (§R18: si faltan reales, se ponen menos):** solo **@Drackmack117** 10-dic, texto real «curiosamente no he cometido ninguno de los errores mencionados…» (presume más de lo que critica: el único morador perfecto del Yermo; su dato del Refugio 81 se corrige aparte). @enzoquiriconi8948 («Bethesda se cagó en el lore de FNV») caduca hoy: fuera. **@karimmedina1613 «guion hecho por ia» (15-dic) = crítica real, pero el tema IA ya se respondió en la voz del Mojave y de ENEMIGOS de NV y se reportó en la Commonwealth → se le reporta al usuario, no otra contraburla igual.** Antes del guion, `yt comentarios radio_yermo` otra vez: del 15 al 19-dic llegarán críticas nuevas.
- **Pedidos y teorías (broma amable a su favor, nunca crítica):** **4 teorías del Enclave en la Commonwealth** (@erikpalafox3419, @KarjalaKaunis, @Lykhantropo, @ramirogamer2.233, 11-dic; ninguna es un pedido explícito), FO76 (@ulisesdavid9782 ♥4, @MaxMadL3yends ♥1, 13-dic), armas únicas (@Cristian_Gerardo 15-dic, @jair12mex 13-dic), parte 2 de ENEMIGOS de NV (@Cristian_Gerardo 15-dic), teorías del final (@gatobosshunter382 ♥8, @carismaemil21amino42 ♥6, @lacachimbadecano777 ♥2). @victoriahuerta18 ♥4 (Carla, 8-dic) caduca el 18-dic.
- **No usar:** los ✗ (46 comentarios de 31 autores, entre ellos elmagodragon, soltecno1, gilgames9668, Adangiles-v8y, jorgeantoniolopez1654, Goenji_YT, jesusmloralopez1970, jorge-bxvnw, orionesquivel9334, mauritole, rrrlll4549, joeljosuelopezchanaga7047, DRIVERxPRx422) y @zarcarlos_pixot184 (compara la voz con un actor de doblaje real).

**3 temas (15-dic, en orden):**
1. **«Los 25 lugares más PERTURBADORES de Fallout»** — **sale el sáb 19-dic** — **nuestra:** Los 25 refugios más MALVADOS **×1,41**, 38 % de los minutos del canal y 4 495 vistas/día (el ritmo más alto de un video con > 7 días); **fuera:** ghoul explains con lugares (Glowing Sea ×5,96, 177 132, https://youtu.be/hzi6UmiAozo; Cosmic Horror ×2,08; Ordinary Places ×1,8) + el formato largo que despega (AltFall 47 min, Constellations 53, Oxhorn 46). Señal de tema de un solo canal fuera: se apoya sobre todo en lo nuestro. **Variable que cambia: el tema, de refugios a lugares de la superficie** (mismo formato «Los 25 … más X»). Sin refugios (ya contados) y repartido con FO4 al frente. **Duración: 30-35 min** (no 40: con el ritmo medido, el 20 % de Atlas de 35 min ya son 420 s ≈ 6,5-12 h, compartiendo GPU con Warcraft del 19; si tras la 1.ª toma el ritmo no da, se baja a 30 min, nunca el Atlas bajo 20 %). Si alguien quiere los 40 min, que salga en un hueco con ≥ 3 días de GPU libre. Cada lugar con su historia comprobada en la wiki y su clip real; el filtro §R46 solo para los puestos que se vendan como ocultos. Comentario útil: @Hyugadani ♥4 (68/69). No es noticia.
   - «Los 25 lugares más PERTURBADORES de Fallout» (43)
   - «Los 25 lugares más MALDITOS del Yermo de Fallout» (48)
   - «25 lugares de Fallout más PERTURBADORES que un refugio» (54)
2. **«Fallout: qué pasó con CANADÁ»** — **22-dic, solo si pasa la condición** — **nuestra:** serie DESPUÉS, Commonwealth 27 585 a los 5 días (el arranque más rápido del canal) y Yermo Capital 30 694 (×0,75); **fuera:** señal de FORMATO en 4 canales (AltFall ×56,7 · ghoul explains ×4-×9,7 · Centhanos ES ×7,8/×4,1 · crow IN chains ×1,3) y de TEMA en 2 canales en inglés (AltFall ×56,7 con 323 mil en 12,8 d; Synonymous ×1,4); en español, ningún video dedicado en 25 resultados sin límite de fecha (hueco probable). **Variable que cambia: el lugar pasa de un mapa jugable a una región SIN juego propio.** **Duración: 20-25 min.** Canon primero (la Fallout Wiki menciona la anexión en FO1, FO2, FO3, Honest Hearts, FO76 y la serie; **la T2 trae lo más nuevo: ep. 7, el campo de Uranium City y el pasado canadiense de Steph**; FO4 no aparece en esa lista; todo por verificar en la wiki antes del guion) y lo especulado marcado como teoría. **Condición antes de `nuevo` (lo más probable es que NO pase):** ningún juego tiene mapa de Canadá; el de la simulación de Anchorage (FO3) es de ALASKA y solo vale para el capítulo del oleoducto y el frente de Alaska (§R61: letrero, losa y fondo de la misma zona). Hay que demostrar ANTES que existen 20 % de Atlas con mapas originales que correspondan a cada capítulo y clips reales de juego para cada frase (§R34/§R69: intro de FO1 con la propaganda del canadiense, Anchorage en FO3, Honest Hearts, FO76; las tomas de la serie no son gameplay puro, §R71). Si no, se cae y el 22-dic va otro «DESPUÉS» de un lugar jugable o lo que diga la investigación del 20-dic. No es noticia.
   - «Fallout: qué pasó con CANADÁ después de las bombas» (50)
   - «Fallout: qué fue de CANADÁ tras la anexión» (42)
   - «Fallout: la guerra OLVIDADA contra CANADÁ» (41)
3. **«Fallout 4: 15 cosas OCULTAS que se te pasaron»** — **no antes del 25-dic** (2 videos de otro formato después de ENEMIGOS de NV) — **nuestra:** NUNCA FO4 (446 subs, 9,9 por mil, 101 comentarios; por fecha de calendario va +16 % sobre ENEMIGOS); **fuera:** Thomas Xplores «What You Missed In…» de FO4 (5 de 5 sobre su mediana: ×26,1 = 36 560 vistas, ×4,3 = 6 062; su mediana de 1 399 está hundida por la serie de Skyrim, así que el × exagera) + Constellations «The Secrets in Fallout 4 Nobody Talks About» ×2,56 (190 633) + Wastelander FO4 ×2,47-×3,02. **Variable que cambia: la lista pasa de «lo que no debes hacer» a lo que el jugador no vio en FO4** (misma lista de 15, mismo juego que NUNCA). **Duración: 14-16 min.** **Filtro §R46 en cada puesto: «¿lo sabía el jugador normal?»** → solo versión, texto escondido, código/beta, truco raro o entrevista; fuera lo que cualquiera ve jugando (nada de Albóndiga, la servoarmadura del inicio, Nick Valentine…). Comentarios que encajan (si siguen ≤ 10 días al publicar): las teorías del Enclave (la actualización next-gen de FO4 que cita @erikpalafox3419, por verificar) y la corrección del Prydwen. No es noticia.
   - «Fallout 4: 15 cosas OCULTAS que se te pasaron» (45)
   - «Fallout 4: 15 SECRETOS escondidos a plena vista» (47)
   - «Fallout 4: 15 SECRETOS que se te pasaron» (40)

**Hipótesis siguiente:** (1) Si **el largo de 30-35 min (tema 1) llega a ≥ ×1,0 a los 7 días**, el formato (b) entra fijo cada 3.er video y la regla del 8-dic se retira del todo. (2) Si **CANADÁ** (cuando pase la condición) **pasa de ~10 mil a los 3 días** (lo que hizo el Mojave a ~3,5 d), «qué pasó con [región sin juego]» se vuelve rama fija de la serie DESPUÉS; si queda por debajo de ~5 mil, sin mapa jugable no engancha → volver a lugares de FO4. (3) **ENEMIGOS de NV el 20-dic** frente a ENEMIGOS de Fallout **por fecha de empuje** (los cortes de `canales/metricas/` desde el 2-dic, cuando despertó): si va ≥ 80 %, NV vuelve a la rotación; si no, NV solo como puestos dentro de listas mixtas. (4) Tarjetas: medir otra vez con `nucleo/ret_comentarios.py radio_yermo` con más videos y anotar n por tramo; hasta tener n ≥ 8 en el min 5-12, sin regla de posición.

**✅ 15-dic: (a) y (b) APLICADOS con el OK del usuario.** (a) Competidores para `canales/radio_yermo.json` → `ideas.competidores` (sigue VACÍO; §R45 pide ≥ 5; el informe del 9-dic se pasa de 7 días mañana): ES = Centhanos `UCUEAEZIKr-891EFymM-BEdw`, Croni `UCNYnVQQazpRLGvL8tSfRwAw`, Nukewar `UC8MRYM72ZGSYJFldmbcqQGQ`, crow IN chains `UC4VhkdNZWJ6bPWJHIThtApg` (MX; sirve también para Tamriel), Primeros `UCxmcxBEr2QAIimkrwhMqcPg` (supervivencia nuclear), Artasgo `UC5sqDxNI8PfwtsBVoexLKew` (opcional, ya casi todo Warhammer); EN = ghoul explains `UCGGMidysJ_JazE-_61jFZQw`, Wastelander `UCOLl2AaV8yc9gxX_wUuA82Q`, Thomas Xplores `UCThZaECcLpzW8-MlC_LoA1g`, AltFall `UCufX72AjCRidmFnUI3rq-aw`, Oxhorn `UCsC--WvN66vZlDoYShzn4sA`. Búsquedas: cambiar «fallout serie temporada 2» por «fallout temporada 3» y añadir «que paso con fallout», «fallout historia completa» (el `filtro` debe seguir limpiando Fall Out Boy y otros ruidos). (b) El orden Warcraft → Yermo → Tamriel → Runa solo está escrito aquí: falta pasarlo a la memoria «Canales prioritarios» (dice la lista del 10-nov).

---
## Historial (secciones anteriores; no se borran)


## Alta del 17-nov-2026 (canal nuevo, 0 subs; creado por Claude bajo la cuenta de Google de Edsonxn)
- **Pedido del usuario:** «similar al de Crónicas de Tamriel, pero de Fallout. Misma receta, todo igual… ponle un nombre
  interesante, no hay que repetirlo de "Crónicas de"». Promoción desde los próximos videos de Tamriel (`docs/estilo_secuencia_yt.md`
  § «CANAL HERMANO»; la línea de la descripción la pone `yt subir` sola con `promo_canal`). **18-nov-2026: la mención va AL FINAL
  de los videos de Tamriel (cierre + pantalla final «Canal») y solo desde que aquí haya ≥ 2 videos públicos; nunca a la mitad.**
  Lo que se mide aquí: subs el día de cada video de Tamriel y fuentes «pantallas finales» / «canales de YouTube» / sugeridos.
- **Nombre:** «Radio Yermo» (@RadioYermo, UClZr07HzwBSQbMgOvdSej_w). «El Yermo» es como los Fallout en español llaman a *the
  Wasteland*, y el canal es una radio que transmite desde el fin del mundo, como las radios de los propios juegos. Sin «Crónicas».
- **Por qué Fallout en español (NexLev, 17-nov):** los 15 canales que más se parecen a lo que haremos (listas, secretos, lore de
  Fallout) están TODOS en inglés: Echo (28 mil subs, outlier ×7,4), Explainatron (×3,8), Prizmere (×2,4), yaboiii (83 mil, ×2,0),
  SequentialGamer_Fallout, Calm Loremaster y Wasteland Sleep Protocol (lore largo «para dormir»). En español el hueco está libre.
  Público compartido con Tamriel (Bethesda, mismo motor de juego, mismo tipo de jugador): la promo cruzada tiene sentido.
- **Fórmula de arranque = la de Tamriel que ya funciona allí:** listas «NUNCA debes hacer» (Tamriel ×10-×13, el filón), «lo más
  ROTO/PODEROSO», «lo más INÚTIL», «secretos que te perdiste» de 12-20 min; luego lore largo «para dormir» (Calm Loremaster /
  Wasteland Sleep Protocol). Cambiar UNA variable cada video.
- **Frecuencia y hora (provisional):** ciclo 4 días, 17:00 CDMX; se ajusta con datos tras los primeros 3 videos.
  **17-nov-2026 (el usuario): desde el 2.º video, los MISMOS tiempos que Crónicas de Tamriel = ciclo 3 días, 09:15 CDMX.** **25-nov-2026: Tamriel pasó a 12:00 CDMX (gráfica de horas de Studio) y Radio Yermo con él.**
- **Voz (elegida por el usuario el 17-nov-2026): el Profeta con el filtro de radio del Yermo en modo B** (`nucleo/fx_radio.py`): idea
  suya, «que se escuche como la radio del juego, con esos filtros». Probó 6 locutores (Jose, Zabra, Juan Pablo, Brian C, Bardo, Carlos
  Pro) y dudó con Brian C en modo B. A vigilar: si en Tamriel se reconoce la voz (comentarios «es el mismo de Tamriel») y si el
  filtro cansa (quejas de audio); el modo C queda de respaldo.
- **Conectado (17-nov-2026):** el usuario lo verificó y lo conectó a la API; idioma es-419 puesto por API. `yt subir` ya puede publicar.
- **Falta (1.er video):** `python fab.py ideas radio_yermo` → 3 temas con video de referencia y ×; kit `nucleo/mg_fo.py` con capturas
  reales del Pip-Boy; ajustar el tema `fo` de `mg_mapa`.
- **A vigilar:** % visto ≥ 35 y vistas/día de los 3 primeros largos; subs que llegan desde Tamriel (fuente de tráfico).

## Conclusión del 17-nov-2026 (1.er video `fo_nunca_f4`)
- **Fuera (ideas 60 d):** Wastelander «Hidden Fallout NV/3/4 Enemies» ×6,5-×7,3 (canal de 13,8 mil); Oxhorn lore largo ×9,9; en Shorts
  SparkMark ×11-×14 y «Crónicas del Yermo» (57 mil subs, SOLO Shorts en español, ×3,4-×3,7: «El lugar más RADIOACTIVO», «La MEJOR
  Servoarmadura»): en español sí hay Shorts de Fallout, pero no listas largas.
- **Referencias del tema:** IGN «9 cosas que NO debes hacer en Fallout 4» 796 mil (español, 2 años); SmackerUnknown «10 Mistakes ALL Fallout 4
  Players Make» 99 mil en 1 mes y «10 Things You Should Do EARLY» 212 mil; Big Dan «69 Secrets ONLY Veteran Players Know» 389 mil.
- **Decisión (el usuario eligió entre 3):** «Las 15 cosas que NUNCA debes hacer en Fallout 4» = la fórmula ganadora de Tamriel (×10,7) con el
  juego de más público. Reserva: «Los 30 SECRETOS de Fallout 4» y «Las 10 armas más ROTAS de New Vegas».
- **Comentarios:** canal sin videos → este video va sin agradecimientos ni críticas; se pide suscripción sin cifra (0 subs).

## 2.º video `fo_refugios_25` (17-nov-2026, pedido directo del usuario)
- «Top 25 de los refugios más raros/malvados/hardcore de Fallout», ≥ 30 min, el n.º 1 = el peor refugio. Cambia DOS variables respecto al 1.º (largo y lore en vez de «NUNCA»): pedido del usuario, no elección por datos. Lo que no tenga imagen/video se recrea en Flow con gráficos de FO3/FO4 (marcado RECREACIÓN).
- Comentarios: el 1.er video aún no sale (18-nov) → 0 comentarios; este va sin agradecimientos ni críticas.

## 3.er video `fo_enemigos_ocultos` (23-nov-2026, Claude con datos; OK del usuario en «buenos días»)
- «15 ENEMIGOS ocultos de Fallout que casi nadie vio» (15:23, f2zKynItV6U, mié 25-nov 09:16): referencia Wastelander «Hidden Fallout NV/3/4 Enemies» ×7,3/×6,5/×3,4; vuelve a ~15 min y cambia el tema a «ocultos/secretos» en tres juegos.
- MAPAS: las coords salen del mapa interactivo de la wiki (`Map:FO3 World Map`, `Map:FNV World Map`, `Map:Fo4 Commonwealth`, y de DLC `Map:FO3PL…`, `Map:FNVOWB…`, `Map:FNVLR…` con su imagen base): misma textura que `mapas/<juego>.png` → sin template matching. Script: `videos/fo_enemigos_ocultos/mapas/_wiki/busca.py`. Nuka-World y la Isla: la imagen base de la wiki no está como archivo → sin mapa.
- A vigilar: % visto y vistas/día frente a los dos primeros; si «ocultos» rinde más que «NUNCA», repetir con FO76 o con la serie.

## FÓRMULA VIGENTE — investigación del 8-dic-2026 (RGC §R45)
> **ATLAS = GANCHO, MÁX. 30 % (el usuario, 9-dic-2026; RGC §R64):** el Kit Atlas ocupa como máximo el 30 % del video y va cargado al INICIO: una toma en el primer minuto (gancho), ≥ 60 % de sus segundos en el primer 35 % del video y NADA de Atlas en el último 30 % (ahí ya queda poca gente: clips reales + MG). Manda sobre cualquier % de Atlas anterior de esta fórmula. Lo revisan solos `fab.py <v> chequeo`, `fab.py <v> mapa` y `nucleo/atlas3d/chequeo.py`.
Fuentes: `yt metricas radio_yermo 90` del 8-dic 22:55 (`canales/metricas/radio_yermo_2026-12-08.json`) + `ideas radio_yermo --actualizar`
del 8-dic (`canales/metricas/ideas/radio_yermo.md`; ~851 de cuota) + consulta extra de solo lectura a la API (~560 + ~200 de cuota: canales
fijos ghoul explains / Wastelander / Thomas Xplores / Croni / Nukewar / Artasgo y búsquedas largas «fallout historia completa», «fallout que
paso despues», «fallout what happened after»…) + `yt comentarios radio_yermo` (8-dic) + búsqueda web de noticias (8-dic). vidIQ y Nexlev apagados.
**Aviso:** `canales/radio_yermo.json` → `ideas.competidores` está VACÍO (R45 pide ≥ 5); propuesta al final de esta sección.

**Lo nuestro: 1 440 subs (276 el 2-dic: ×5,2 en 6 días), 126 159 vistas; ~23-24 mil vistas/día el 5 y el 6-dic; sin video desde el 5-dic (hueco del 8-dic perdido).**
| video | dur | vistas | edad | × mediana | % visto | seg. vistos | subs | lectura |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Las 15 cosas que NUNCA debes hacer en FO4 | 14:03 | **37 130** | 20 d | ×1,13 | **53,7** | 452 | **324** | el mejor; 86 comentarios (la gente discute cada puesto) |
| 15 ENEMIGOS ocultos de Fallout | 15:24 | 32 973 | 13 d | ×1,00 | 48,9 | 452 | 249 | «ocultos» × 3 juegos sigue fuerte |
| Los 25 refugios más MALVADOS | 39:29 | 24 950 | 17 d | ×0,76 | 45,9 | **1 086** | 110 | el que MÁS minutos suma (136 775), pero menos vistas y subs |
| FO3: qué pasó con el Yermo Capital DESPUÉS | 17:08 | 23 883 | 6,2 d | (inmaduro) | 45,9 | 471 | 248 | ~3,9 mil/día; 11,8 subs por mil vistas |
| FNV: qué pasó con el Mojave DESPUÉS | 20:13 | 10 006 | 3,2 d | (inmaduro) | 49,7 | **603** | 103* | ~3,1 mil/día; la MEJOR curva de la serie (51 % a la mitad vs 45,5 % del Yermo) |
| Shorts (osa de circo / refugio GARY) | <1:15 | 947 / 131 | — | — | — | — | 2 / 0 | ya no mueven nada |
\* Analytics va 2-3 días atrasado.
- **Tráfico 90 d:** funciones de exploración (inicio/suscripciones) **87 160 de 102 636 (85 %)**, sugeridos 10 478 (10 %), Shorts 944 (0,9 %), búsqueda 444 (0,4 %).
  → el canal vive del INICIO: manda el título/miniatura de curiosidad y los MINUTOS vistos, no el SEO. La fórmula del 30-nov («Shorts = el motor») queda superada por los datos.
- **Búsquedas que nos encuentran:** «fallout» 27, «fallout 4» 13, «cronicas del yermo» 7 (el nombre viejo de Croni: nos encuentran buscando a otro), «fallout new vegas» 5,
  «fallout new vegas ps vita» 3 (esa versión no existe), «fallout 4 enclave» 2. Nada con volumen para un video de búsqueda.
- **Público:** MX 37 mil, ES 19 mil, AR 13 mil, CL 8,9 mil, CO 5,4 mil; hombres 25-34 (52 %) y 35-44 (21 %); móvil 45 %, **TV 27 %**, PC 27 % (los largos se ven en la tele).
- **Duración:** a más largo, más segundos por vista (452 → 471 → 603 → 1 086), pero el de 39 min cae a ×0,76 en vistas. Punto dulce = **18-22 min** (el Mojave, 20 min, da 603 s con la mejor curva).
- El % visto bajó de 62-64 % (2-dic) a 46-54 %: normal al entrar público frío del inicio.

**Fuera (60 d, × sobre la mediana de cada canal):**
| canal (subs) | video | × | vistas | min | enlace |
|---|---|---:|---:|---:|---|
| ghoul explains (59 mil, EN) | What Happened To The Capital Wasteland After FO3? | ×9,14 | 270 640 | 38 | https://youtu.be/OPckNn1j2rE |
| ghoul explains | What Happened To The Ocean in Fallout? | ×8,73 | 258 584 | 86 | https://youtu.be/CuUSBrQfMo4 |
| ghoul explains | Why Fallout's World NEVER Returned To Normal | ×6,34 | 187 788 | 89 | https://youtu.be/5U6A2RfAKoc |
| ghoul explains | What's Really Inside The Glowing Sea? | ×5,81 | 172 142 | 44 | https://youtu.be/hzi6UmiAozo |
| ghoul explains | What's Beyond The Edge Of Every Fallout Map? | ×4,85 | 143 571 | 171 | https://youtu.be/VLKMRdKAfA4 |
| ghoul explains | What Happened To The Commonwealth After FO4? (1-dic) | ×3,41 | 101 026 | 93 | https://youtu.be/_M8xGg4ongY |
| **Centhanos (5,2 mil, ES)** | ¿Qué pasó con ESPAÑA en el universo Fallout? | **×7,48** | 251 413 | 13 | https://youtu.be/jfNfQdGKnJg |
| **Centhanos (ES)** | ¿Qué pasó con MÉXICO en el universo Fallout? | ×3,72 | 125 036 | 17 | https://youtu.be/k7M9D6n9GxY |
| Wastelander (14 mil, EN) | Hidden Fallout New Vegas Enemies | ×6,83 | 72 674 | 22 | https://youtu.be/07T-yfvlRXg |
| Wastelander | Hidden Fallout 3 Enemies / Hidden FO4 Enemies | ×6,01 / ×3,23 | 63 980 / 34 342 | 15 / 12 | https://youtu.be/OZtsyrW3xc4 · https://youtu.be/ysCWqwml6pY |
| Wastelander | FNV Things You Probably Haven't Done P3 (FO4 ×2,63, FO3 ×2,16) | ×4,08 | 43 377 | 28 | https://youtu.be/qramomN9gY4 |
| Thomas Xplores (163 mil, EN) | What You Missed In The Slog / Longfellow's Cabin / Beaver Creek Lanes (FO4) | ×23,5 / ×9,4 / ×6,3 | 32 201 / 12 824 / 8 667 | 24 / 23 / 25 | https://youtu.be/12miMxJwd5E · https://youtu.be/podezpFL1sU · https://youtu.be/jB7WwgrRe4o |
| Constellations Gaming (91 mil) | The Secrets in Fallout 4 Nobody Talks About | ×2,11 | 166 245 | 53 | https://youtu.be/T4VDFnTH95E |
| Nukewar (87, ES) | El Enclave: la historia completa (Legión de César ×1,97) | ×3,84 | 4 015 | 31 | https://youtu.be/dOhqH2tirpo |
- **Cortos:** MyKidIsBroken «Weapon NEVER Meant to Be Obtained in FO3» ×13,75 (2,56 M, https://youtu.be/4N_7aw5zExw); SparkMark y Lychen, secretos de New Vegas ×3-×8,5;
  Croni (58 mil, ES) solo Shorts ×4,4/×4,2 (https://youtu.be/MJ-Q_WU5Xw0); Artasgo «iceberg de los refugios» ×6,7.
- **Hueco en español comprobado (búsqueda API es/MX, 8-dic):** «qué pasó con la Commonwealth después de Fallout 4» → solo Shorts y videos de 2016-2024, ningún largo;
  «enemigos ocultos New Vegas» → DiegΩmega 2024 (13,5 mil) y nosotros. En español casi nadie hace LARGOS de Fallout (Nukewar 87 subs, Centhanos 2 videos).
- **Noticias ≤ 3 días (R49): NINGUNA con peso.** Solo datos: FO76 «World Pets» (1-dic, 7 días), cruce Fallout × CoD Mobile T11 (9-dic: servoarmadura de la Hermandad;
  le sirve más a Expediente 141), remasters FO3/NV anunciados el 17-jul sin fecha (Schreier: probablemente 2027), T3 de la serie con Aaron Paul (mayo-26; estreno
  estimado 2027). **A vigilar: The Game Awards, jue 10-dic 18:30 CDMX** (Fallout no está en lo confirmado): si sale tráiler/fecha del remaster → video rápido fuera de ciclo en ≤ 3 días.

**Cruce (señal de TEMA = ≥ 2 canales de fuera + encaja con lo nuestro):**
1. **«¿Qué pasó con X?» (destino de un lugar) = la señal más fuerte:** ghoul explains (7 videos ×2,2-×9,1) + Centhanos en ESPAÑOL (×7,5 y ×3,7 con 5 mil subs:
   replicable) + nuestra serie DESPUÉS (Yermo 23,9 mil en 6 d; Mojave 10 mil en 3 d con la mejor curva y 603 s por vista). Encaja con el Kit Atlas Pip-Boy.
2. **«Ocultos / lo que te perdiste»:** Wastelander (×3,2-×6,8, New Vegas siempre el más alto), Thomas Xplores (×6-×23, secretos de UN lugar de FO4), Constellations ×2,1
   + nuestros dos mejores (NUNCA FO4 ×1,13, ENEMIGOS ×1,0).
3. **FO4 es el juego de nuestro público** (el mejor video y la mayoría de los comentarios); New Vegas el que más rinde fuera en listas de ocultos.

**Fórmula (8-dic):**
1. Largos de **18-22 min**, alternando la serie «qué pasó con X DESPUÉS» (lugar/destino, por capítulos) con listas «ocultos / NUNCA» (un juego, cada puesto con su lugar en el mapa).
2. Títulos para el INICIO: el juego al principio, 1 palabra en MAYÚSCULAS, promesa de curiosidad; la búsqueda no trae nada (0,4 %).
3. Kit Atlas Pip-Boy + clips reales (fórmula del 2-dic) sin cambios; SFX debajo del Locutor.
4. Shorts: ya no son prioridad (0,9 % del tráfico): solo si sobra GPU.
5. Recuperar el ritmo de 3 días cuanto antes: el canal se sostiene con el catálogo (~23 mil/día), pero cada hueco desperdicia el empujón del inicio.

**3 temas:**
1. **«Fallout 4: qué pasó con la Commonwealth DESPUÉS»** (recomendado) — nuestra: Yermo Capital DESPUÉS 23 883 (6 d) y Mojave DESPUÉS 10 006 (3 d); fuera:
   ghoul explains Commonwealth ×3,41 (101 mil en 7 d) + la familia ×9,1/×8,7 + Centhanos ×7,5. **Variable: el juego (FO4).** Cierra la trilogía, hueco en español
   comprobado, el juego de nuestro público, y la producción reutiliza todo lo del Mojave (rápido para un canal atrasado). Riesgo: 3.ª entrega seguida (en ghoul
   explains la de la Commonwealth es la más baja de su serie).
2. **«Fallout New Vegas: 15 ENEMIGOS ocultos que nadie vio»** — nuestra: ENEMIGOS ocultos 32 973 (×1,0); fuera: Wastelander FNV ×6,83 (su mejor de la serie) + FNV
   Things P3 ×4,08; comentario @belmont4559 ♥15 (nido de mutascorpio gigante) y @mekatemeoperoteamo ♥2 (yao guai en llamas de Honest Hearts). **Variable: un solo juego
   (NV + DLC) en vez de tres.** Excluir los 6 de NV ya usados en `fo_enemigos_ocultos` (cazador legendario, Stripe, ciberperro de Borous, sanguinario legendario,
   Rawr, la tochomosca de Big MT) y filtro R46 en cada uno. Ojo: los comentarios del 1-dic caducan el 11-dic.
3. **«Fallout 4: qué hay DENTRO del Mar Resplandeciente»** — nuestra: la serie DESPUÉS (geografía) y FO4; fuera: ghoul explains Glowing Sea ×5,81 (172 mil) + Beyond the
   Edge ×4,85 + Thomas Xplores (secretos de un lugar de FO4 ×6-×23). **Variable: del «después» (tiempo) al «dentro» (un lugar).** Ideal para el kit (un solo mapa, cráteres,
   el laboratorio de Virgil, Atom); hueco en español.

**Evitar:** lore puro de 30-40 min (×0,76); Shorts como motor; repetir los destinos ya contados en Yermo/Mojave (Morador 101, Mensajero, House: por eso NO «qué pasó
con los protagonistas», que además se solapa); «¿qué pasó con México/España?» (ya lo hizo Centhanos: sería copia; Latinoamérica casi no tiene canon → especulación);
noticias de 4+ días como gancho; afirmar nada de la T3 de la serie sin fuente (solo lo confirmado: Aaron Paul, 2027); comentarios ✗ ya usados.

**Hipótesis siguiente:** si la Commonwealth DESPUÉS pasa de ~8 mil a los 3 días (≈ 80 % del ritmo del Mojave: 10 006 a 3,2 d), la serie DESPUÉS es formato fijo y
el siguiente lugar es el Mar Resplandeciente (o el Océano, ×8,7); si queda < 60 %, la serie se cansó → lista «15 ENEMIGOS ocultos de New Vegas». Al subir:
`formato` y `prueba` en `publicados`; a los 7 días, registro (R11). Medir las tarjetas de comentarios con `nucleo/ret_comentarios.py radio_yermo`.

**Comentarios (8-dic):** 132 en 21 d, 104 nuevos desde el 3-dic, 8 ya usados (✗: @guanaguaro-lo1xh, @Hertt, @jorge-bxvnw, @rrrlll4549, @orionesquivel9334,
@josephnina9786, @cristiannicolas5914, @mauritole). Utilizables (≤ 10 días, sin ✗):
- **Agradecimientos con anécdota:** @Goenji_YT 7-dic (nuevo sub desde Cuba: «si hubiera visto este video antes, Far Harbor existiría aún en mi partida»); @krisalonzo4643 6-dic
  («Gracias algoritmo por traerme a este grial de lores»; compró FO3 y NV tras ver la serie); @gilgames9668 6-dic («me ha enseñado más que la propia serie, un saludo desde
  Sanctuary Hills»); @stivenjaramillo4129 8-dic (prefiere esta radio a Radio New Vegas; terminó NV con la RNC); @a.bustos8479 6-dic (comentario en personaje sobre «sintonizar
  esta emisora»); @brunomarticorena8061 4-dic ♥4 («para ser nuevo… este video sí se escucha bien 😂»); @TITANEX-ju7wl 6-dic ♥2; @tiagho_1746 6-dic («¡necesito más videos!»);
  @kazumirios8921 6-dic («gracias por tanto y perdón por tan poco»); @Adangiles-v8y 8-dic (conoció Fallout por FO4, «apenas hice mi robot»); @FelixdeLouredo 7-dic.
- **Críticas reales:** @jesussoriano4812 8-dic («mejora el gion. los chistes o frases finales… son horribles»); @Techhudd 4-dic («son cosas muy básicas», en el NUNCA FO4,
  donde varios confiesan haber dejado la servoarmadura en el pozo); @jesusmloralopez1970 6-dic (tres comentarios: «deja de usar la IA y ponte tú a buscar y probar» + tres
  correcciones del NUNCA FO4 → VERIFICAR antes: si alguna tiene razón, se corrige sin burla; lo de la IA se le reporta al usuario); leves: @DonzenLeo 7-dic («el video está
  más o menos pero tu voz…»), @Clfontana 8-dic («el Red Death no es una misión oculta jajaja»; el video dice enemigo, no misión).
- **Correcciones por verificar (sin burla si tienen razón):** @KarjalaKaunis 6-dic (Mojave 19:04, el Necrófago y el Pip-Boy/House).
- **Pedidos (broma amable a su favor, nunca crítica):** @gatobosshunter382 ♥4 1-dic (todos los jefes de la saga), @gransatan8859 (Nuka-Cola), @ronaldoa5808 (los sintéticos),
  @ElYamchu117 (Creations), @Cristian_Gerardo (dónde quedó Three Dog).
- **Encajan con la Commonwealth:** @jorgeantoniolopez1654 6-dic (teoría: el capítulo de la Commonwealth de la Hermandad = el Instituto disfrazado), @californiabrotherhood8114
  4-dic (Sarah Lyons), @darkarbiter7787 3-dic («Preston es un pesado»), @RadiackDrone ♥4 (Mamá Murphy), @Lucfallon99 ♥8 (chapas de Nuka-World), @jasonmartinmuniente2230 ♥18 (Refugio 81).
- IA: @joeljosuelopezchanaga7047 y @DavSpectorM (a favor), @jesusmloralopez1970 (en contra) → se le reportan al usuario; la voz no cambia.

**Competidores propuestos para `canales/radio_yermo.json` → `ideas.competidores`** (hoy vacío): Centhanos `UCUEAEZIKr-891EFymM-BEdw` (ES), Croni `UCNYnVQQazpRLGvL8tSfRwAw` (ES),
Nukewar `UC8MRYM72ZGSYJFldmbcqQGQ` (ES), Artasgo `UC5sqDxNI8PfwtsBVoexLKew` (ES, mixto), ghoul explains `UCGGMidysJ_JazE-_61jFZQw`, Wastelander `UCOLl2AaV8yc9gxX_wUuA82Q`,
Thomas Xplores `UCThZaECcLpzW8-MlC_LoA1g`; y añadir búsquedas en español «que paso con fallout», «fallout 4 lore español», «fallout new vegas historia».

## FÓRMULA VIGENTE — investigación del 30-nov-2026 (RGC §R45: lo nuestro × el mundo abierto)
Fuentes: `yt metricas radio_yermo 90` (`canales/metricas/radio_yermo_2026-11-30.json`) + `ideas radio_yermo --actualizar` del mismo día
(`canales/metricas/ideas/radio_yermo.md`) + búsqueda de noticias de Fallout (30-nov).

**Lo nuestro (12 subs, 120 vistas en la ventana):** el problema es que NO nos descubren, no la retención.
| video | vistas | % visto | lectura |
|---|---:|---:|---|
| 15 cosas que NUNCA debes hacer en FO4 (14 min) | 20 | **54** | la mejor retención: el eje NUNCA también funciona aquí |
| 25 refugios más MALVADOS (39 min) | 15 | 38 | lore largo retiene menos (igual que en Tamriel: lore 37-42 %) |
| 15 ENEMIGOS ocultos (15 min) | 19 | 33 | < 7 días |
| Short «el refugio de puros GARY» | **107** | — | un Short supera a los tres largos juntos |
- **Tráfico:** Shorts 87 de 120 (73 %); búsqueda 13; enlaces externos 9; páginas de canal 4 → la promo desde Tamriel casi no trae gente. MX = 93 vistas.

**El mundo abierto (60 d, × sobre la mediana de cada canal):**
- **Largos «qué pasó DESPUÉS» (≥ 3 videos, un canal mediano):** ghoul explains (58,6 k) «What Happened To The Capital Wasteland After Fallout 3?»
  ×9,2 (240 k, 38 min, https://youtu.be/OPckNn1j2rE), «…the Ocean» ×9,0, «Why Fallout's World NEVER Returned To Normal» ×6,6. Wastelander «Hidden
  … Enemies» sigue ×3-×6,8.
- **Shorts emotivos de historias secundarias de FO4:** browlder (5,3 k) ×60 (1,9 M), ×24, ×12. **«Lo que NUNCA debiste tener»:** MyKidIsBroken ×10 (2,2 M).
  **Mecánicas curiosas:** SparkMark ×6-×14. **En español:** Artasgo (792 subs) «iceberg de los refugios» ×6,7; Croni (antes «Crónicas del Yermo», 58 k) solo Shorts ×3-×4.
- **Noticias ≤ 3 días (R49):** ninguna con peso (juego de gatos 19-20 nov, parche FO76 1-dic, temporada 3 de la serie sin fecha, remasters FO3/NV y FO5
  anunciados en julio = solo como dato/gancho).

**Fórmula (30-nov):**
1. **Shorts = el motor:** 3-4 por semana (historias tristes de terminales/holocintas, «iceberg» recortado de nuestros largos, mecánicas curiosas, objetos que no debías tener).
2. **Un largo cada 7 días a las 12:00**, 14-20 min, en capítulos tipo lista (el lore puro de 39 min retiene 38 %); temas del momento (remasters, serie) como GANCHO de algo que no caduca.
3. **Noticia real (tráiler T3, fecha de un remaster) → video rápido fuera de ciclo.**
4. Títulos buscables en español (el juego en el título).

**Próximo largo (elegido por el usuario, 30-nov):** `fo_yermo_capital` «Qué pasó con el Yermo Capital DESPUÉS de Fallout 3» (provisional), ~18 min en
capítulos (cada facción/lugar = un capítulo con su destino según FO3 + Broken Steel + FO4 + serie), gancho = el remaster de FO3. Referencia: ghoul explains ×9,2.
Hueco: mié 2-dic 12:00 CDMX (ciclo 7 d desde el 25-nov). Reservas: «15 cosas que NUNCA debes hacer en New Vegas» y «Las armas que NUNCA debiste tener en Fallout».

## FÓRMULA VIGENTE — 2-dic-2026 (noche): el canal EXPLOTÓ y el usuario aprobó el Kit Atlas 3D Pip-Boy

- **Comentarios leídos el 3-dic (fo_mojave_despues):** 28 nuevos en 10 días. Tres hablan de la IA (♥2, ♥2 y ♥0; uno a favor): se le reportan al usuario y no cambian la voz. Sugerencias: los otros Fallout (♥3), jefes de la saga (♥1), Nuka-Cola (♥0); ninguna con ♥ suficientes para `docs/ideas_guardadas.md`.
- **Primer video del canal con tarjetas de comentarios dentro del punto (§R50):** medir con `python nucleo/ret_comentarios.py radio_yermo` a los 7-10 días de publicado (sale el 5-dic).
Fuentes: `yt metricas radio_yermo 90` del 2-dic 23:50 (`canales/metricas/radio_yermo_2026-12-02.json`) + `ideas` del 30-nov (< 7 días) + la
demo `videos/_atlas_yermo/` («me encantó… todo lo demás está perfecto»; solo pidió bajar los SFX que tapaban al narrador en 1:14).

**Lo nuestro (276 subs, 10 490 vistas totales; antes del 30-nov eran 12 subs):**
| video | vistas | % visto | lectura |
|---|---:|---:|---|
| 15 ENEMIGOS ocultos de Fallout (15 min) | **6 419** | **62,8** | el mejor: «ocultos» × tres juegos, cada enemigo con su lugar |
| Fallout 3: qué pasó con el Yermo Capital DESPUÉS (~18 min) | 3 746 | — (salió hoy 12:00) | tema GEOGRÁFICO / del mapa: 3 746 en ~12 h, el más rápido del canal |
| Las 15 cosas que NUNCA debes hacer en FO4 (14 min) | 3 257 | 62,4 | el eje NUNCA sigue vivo |
| Los 25 refugios más MALVADOS (39 min) | 779 | 63,7 | el largo de 39 min crece poco aunque retiene |
| Short «la osa de circo OLVIDADA» | 866 | — | historia triste de FO3 |
- **Retención de los largos 62-64 %** (muy alta; en Tamriel el lore da 37-42 %). Público: MX 57 %, AR, CL, ES, PE; hombres 25-34 (54 %); 75 % móvil.
- Analytics va 2-3 días atrasado (la ventana aún dice Shorts 866 de 1 282): los largos los está empujando YouTube (inicio/sugeridos), no la búsqueda.

**Fuera (ideas 30-nov):** ghoul explains «What Happened To The Capital Wasteland After FO3?» ×9,2 (ya lo hicimos: 3 746 en ~12 h), «…the Ocean» ×9,0,
«Why Fallout's World NEVER Returned To Normal» ×6,6; Wastelander «Hidden Fallout NEW VEGAS Enemies» ×6,8 (su mejor de la serie), «…FO3» ×6,0, «…FO4» ×3,2.

**Fórmula (2-dic):**
1. **Largos de 14-20 min, cada 3 días a las 12:00** (ciclo del 2-dic): «DESPUÉS / qué pasó con» (geografía) y «ocultos / secretos» (lista con lugar en el mapa).
2. **Estilo nuevo aprobado: Kit Atlas 3D Pip-Boy + CLIPS REALES del juego (yt-dlp)** (pedido del usuario, 2-dic): el mapa original teñido
   de fósforo, losas con glow, papel → diorama → papel, interfaz del Pip-Boy anclada; y escenas reales del juego **intercaladas** (corte a
   pantalla completa cuando la voz cuenta un suceso) o **integradas sobre el mapa** (el clip pegado en perspectiva sobre la losa o en una
   pantalla del Pip-Boy anclada al lugar), según convenga a cada escena. Receta y trampas: `docs/estilo_atlas3d.md` §9.
3. **SFX SIEMPRE debajo del Locutor** (el usuario, 2-dic): se agachan ~9 dB mientras habla y sin graves; las explosiones van cortas y bajas.
4. Shorts siguen siendo el motor de descubrimiento (historias tristes, objetos que no debías tener); títulos buscables con el juego al inicio.

**Próximo largo — 3 temas (el usuario elige):**
1. **«Fallout New Vegas: qué pasó con el Mojave DESPUÉS»** — la secuela directa del más rápido del canal (Yermo Capital DESPUÉS) y del ×9,2 de
   ghoul explains; New Vegas es el más querido; el mapa del Mojave + la Presa Hoover = el kit en su terreno; gancho: el remaster anunciado (solo dato).
2. **«15 ENEMIGOS ocultos de New Vegas»** — nuestro mejor formato (6 419, 62,8 %) en el juego donde a Wastelander le rindió más (×6,8);
   cada enemigo con su lugar en el mapa del Mojave y su clip real.
3. **«Qué pasó con el OCÉANO en Fallout»** — ghoul explains ×9,0 (235 mil); geografía pura (costas, Point Lookout, Far Harbor, la serie):
   cambia más variables (todos los juegos) y es más arriesgado.
Hueco: sáb 5-dic 12:00 CDMX (3 días después del 2-dic).

**Próximo largo (ELEGIDO por el usuario, 2-dic noche; se produce el 3-dic):** el tema 1, **«Fallout New Vegas: qué pasó con el Mojave DESPUÉS»**
(alias propuesto `fo_mojave_despues`), ~18 min en capítulos (cada facción o lugar con su destino), con el estilo aprobado: Kit Atlas 3D Pip-Boy
sobre el mapa ORIGINAL del Mojave + clips reales de New Vegas con yt-dlp (intercalados o sobre el mapa, según la escena) + SFX debajo del Locutor.
Base de código: `videos/_atlas_yermo/` (`mapas/pipboy.py`, `atlas/tomas.py`, `montaje.py`). Hueco: sáb 5-dic 12:00 CDMX. Antes de producir:
`yt comentarios` del canal (agradecimientos y críticas, R18/R46) y repartir el montaje en partes paralelas (el de la demo tardó ~15 min por 2:15).
