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
