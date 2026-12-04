# Fórmula — Radio Yermo (`radio_yermo`, Fallout)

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
