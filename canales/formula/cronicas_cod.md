# Fórmula — Crónicas de Call of Duty (`cronicas_cod`)

> **CAMBIOS 12-dic-2026 (análisis en Studio del 11-dic, aprobado por el usuario: «sí a todo»):** META = SUSCRIPTORES: 420 de 1 000 con 3 040 de 4 000 h (las horas salen solas, +3,5 mil/28 d). Gana ~6 subs por mil vistas (Radio Yermo ~10). → Zombies con la fórmula que pegó (Mandela Zombies 23,5 mil/108 mil impresiones; ELIMINADAS 6,3 mil); pedir suscripción con la META («faltan N para los 1 000») a la mitad y al cierre + comentario fijado; pantalla final al Mandela Zombies (2IMKj6fClXM). La alarma `nucleo/alarma_arranque.py` (tarea de Windows cada hora 9-23 h) avisa si un largo va < 35 % de su primer día normal.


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

## FÓRMULA VIGENTE — investigación del 2026-12-09 (RGC §R45: lo nuestro × el mundo abierto; corregida el mismo día)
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
# Historial (fórmulas anteriores; no se borran)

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
