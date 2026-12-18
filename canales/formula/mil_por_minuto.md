# Fórmula — Mil por Minuto (`mil_por_minuto`, cómo se fabrican las cosas)

> **CAMBIOS 12-dic-2026 (análisis en Studio del 11-dic, aprobado por el usuario: «sí a todo»):** Ferrero (11-dic) se publicó bien (público 15:00, sin restricción, no «para niños», sin reclamos); 3 impresiones en 6 h porque el canal tiene 6 subs y 68 h: arranca por sugeridos en 1-3 días. → No juzgar un video antes de 48 h; seguir con marcas en POLÉMICA y logo de la marca en la miniatura. La alarma `nucleo/alarma_arranque.py` (tarea de Windows cada hora 9-23 h) avisa si un largo va < 35 % de su primer día normal.


## Alta del 19-nov-2026 (canal nuevo, 0 subs; creado por Claude bajo la cuenta de Google de Edsonxn)
- **Pedido del usuario:** «un canal tipo de cómo se fabrican las cosas… apuntar a un público más general, más grande, no limitarnos
  al público de un juego… las mismas fórmulas aplicadas a ese contenido… bien editado». Claude decide todo (nombre, logo, banner, estilo,
  voz); el usuario solo verifica el canal (SMS) y lo conecta a la API. Referencia que pasó: JPaniagua Docs «ASÍ se FABRICAN las SOPAS
  INSTANTÁNEAS | Dentro de la fábrica de MARUCHAN» (GOXp1qU_yik, 19:09, 2,3 M vistas, ×19,7).
- **Canal:** «Mil por Minuto», **@MilPorMinutoMX**, **UCszgmM9dLbLQBl0kfLIM-Ag**. @MilPorMinuto, @HechoEnSerie, @PlantaAdentro,
  @HechoAEscala y @DetrasDelAnaquel ya estaban ocupados. Nombre = la velocidad de una línea de producción («a mil por hora»).
- **Arte (por código):** `canales/arte/mil_por_minuto/arte.py` → `LOGO_800.jpg` (engrane naranja con «1000 POR MINUTO») y
  `BANNER_2560x1440.jpg` (plano de ingeniería, franjas de peligro, banda con productos idénticos en serie, contador «1 000 / MIN»).
  Logo SUBIDO en Studio el 19-nov (inyectado en el input de archivo; el navegador integrado no abre el selector de archivos ni llega a 127.0.0.1).
  **Banner PENDIENTE:** subirlo por la API (`banner` en el json + `yt` de branding de `nucleo/youtube.py`) cuando el usuario lo conecte.

## Por qué este nicho (NexLev, 19-nov-2026)
- **JPaniagua Docs** (60 mil subs, alta 20-jun-2026, México; canal secundario de un creador grande): outliers ROSS ×24,8 (2,9 M),
  Maruchan ×19,7 (2,3 M), Outlets ×7,5, TEMU ×7,1, Takis ×6,8, Monster ×5,5, Little Caesars ×4,7, Starlink ×4,6, Sabritas ×3,5,
  AutoZone ×2,6, MercadoLibre ×2,5, Costco ×1,8. Fórmula = **MARCA CONOCIDA + cómo se fabrica + el NEGOCIO (cifra en dólares)**, 15-19 min.
- En español hay ~25 canales «cómo se fabrica»: casi todos **metraje reciclado de fábricas + voz** (riesgo de «contenido reutilizado»),
  outlier < 1: Fábricas del Mundo (41 mil, $18 mil/mes), Fábrica Oculta (71 mil), Fábrica Secreta (15 mil, $6,2 mil/mes), Así se Fabrican (33 mil).
  RPM base 6-7 USD. En inglés igual (Beyond Global Factory ×10,9 con 22 videos). **Hueco:** nadie lo hace con animación propia
  (planos, cortes 3D, mapas, MG de cifras) + historia de la marca + negocio. Eso es lo nuestro.

## Lo que hace el video de referencia (transcripción completa leída + 32 cuadros)
1. Gancho 0:00-1:30: el producto en 3 frases («abres el vaso, agua, listo») → la cifra del negocio en pantalla gigante (USD 3.300.000.000)
   → «fabricarlo es lo contrario a instantáneo» → la lista de pasos que vienen → pregunta: «¿cómo se fabrican realmente?».
2. Origen de la empresa (fundador, año, giro raro: empezó con pescado congelado) y sus plantas en el mapa.
3. El PROCESO paso a paso (materia prima → control de calidad → mezcla → laminado → corte → ondas → vapor → fritura → enfriado →
   sazonado → empaque → lote/código → cajas), cada paso con su POR QUÉ («no se busca una masa bonita, se busca una masa predecible»).
4. Pedido de suscripción a ~4:40 («la mayoría no está suscrita»). Trivia a ~9:30 con 3 opciones, respuesta al final (comentarios).
5. Escala: cifras por día/año con la cuenta hecha en voz alta (3.600 millones/año ÷ 365). Personas vs máquinas.
6. Mitos y polémicas desmentidos con datos (¿es plástico?, nutrición) sin hacerla villana ni héroe.
7. Logística y distribución (mapa isométrico de almacenes y tiendas), mercado mundial y economía de escala.
8. Cierre circular: vuelve al vaso del inicio + respuesta de la trivia + suscripción.
- Imagen: video real de planta y anuncios de la marca + stock + imágenes IA (mapa isométrico de distribución) + cifras ENORMES en
  amarillo/verde con contorno, palabras clave en mayúsculas sobre el plano («REVISADAS»); cortes de 1-2 s; voz humana cálida, sin prisa.

## Nuestra receta (regla de oro de `videos/tes_secretos_40/` aplicada a fábricas)
- **MENOS TEXTO, MÁS VISUAL (el usuario, 25-nov-2026, tras ver `mpm_cocacola`; ese video se queda como está):** «hay mucho texto,
  muchos cuadros de texto… a veces el cuadro es tan grande que tapa lo visual que sí importa». Caso: estación 4, el cuadro
  «SOPLADO · calentar / estirar / inflar» tapaba casi toda la animación 3D. Desde el 3.er video:
  1. **Sobre una escena 3D no va nada** salvo el contador de esquina (y, si acaso, una etiqueta mínima en un borde): los pasos los
     cuentan la animación y la voz.
  2. **Cada lista o cuadro de texto (`P.cuenta`, etiquetas largas) se cambia por algo que se ve:** íconos, una mini animación 2D que
     haga lo que dice el texto (termómetro que sube, varilla que baja, botella que se infla, paquete → tarima → camión), la foto o
     pegatina del objeto. Texto solo cuando importa (cifras clave, nombres propios, trivia) y corto.
  3. **Nada grande en el centro tapando lo que describe la voz**; si va texto, chico y contra un borde. En `fx hoja`, comprobar
     que cada 3D y cada máquina se vean completos.
- **Motor:** SECUENCIA YT (`docs/estilo_secuencia_yt.md`): clip real por beat (videos oficiales de planta y anuncios de la marca, tours de
  fábrica, noticias) con yt-dlp, recortes cortos y transformados; lo que la voz dice SE VE en ese momento; lista de PROMESAS VISUALES.
- **Firma propia (lo que nos separa de los canales de metraje reciclado):**
  1. **El CONTADOR de producción** en una esquina: cuántas piezas salieron de la planta desde que empezó el video (cifra real ÷ segundos).
  2. **PLANO de la línea** (dibujo técnico animado por código, estación por estación, el producto avanza por la banda) = kit nuevo
     `nucleo/mg_planta.py`, PENDIENTE del 1.er video (con fotos reales de las máquinas como referencia; nada de memoria).
  3. **Cifras gigantes** de dinero y volumen (MG), **mapa real con ruta** de plantas → frontera → tiendas (`mg_mapa`, tema `planta` a crear),
     pegatinas de productos y fundadores, recreación Flow marcada «RECREACIÓN» de lo que no tenga video (interior de una máquina).
  4. **MG «documental de negocios» (30-nov-2026)** = `nucleo/mg_docu.py`, acabado tipo CNBC con nuestros colores: 34 animaciones probadas (gráficas, mapas, globo, relieve con ruta, carrera de barras, VS, cortina, línea de tiempo, bolsa, líneas de producción 2D…), catálogo en `docs/estilo_mg_docu.md`. **R48: ≥ 3 animaciones NUEVAS por video**, que se suman al kit.
- **Estructura fija (15-18 min):** gancho con la cifra → origen de la marca → proceso en 8-12 estaciones → suscripción (~4:30) → trivia
  (~9:00) → escala y números → mitos con datos → logística/mapa → el negocio → cierre circular + trivia + suscripción.
- **Títulos** (regla de títulos): «Así se FABRICAN las Maruchan por dentro», «Cómo se hacen los TAKIS y el negocio de 1.100 millones».
- **Voz:** **Brian C** de ElevenLabs (`Czw3Dn181ypdrCOnPfif`, «Clean, professional, warm», Latinoamérica), SIN filtro; finalista del
  casting de Radio Yermo (muestra `videos/_muestras_voz_fallout/04_brian.mp3`), ningún otro canal la usa. Corchetes de actuación, sin
  [whispers]/[excited]/[shouts]; tono de quien recorrió la planta, cálido y sin prisa.
- **Música:** no es canal de juegos → Lyria apegada al guion (`fab.py biblioteca sugerir <v>` primero). **SFX:** máquinas, bandas,
  vapor, prensas (`SFX_ELEVEN`); si la voz nombra un sonido, se oye.
- **Miniaturas:** Flow (Nano Banana escribe el texto): el producto gigante + la máquina + cifra o palabra en MAYÚSCULAS.
- **Comentarios:** canal sin videos → el 1.º va sin agradecimientos ni críticas; suscripción sin cifra.
- **Protegido en `nucleo/filtro_canal.py`** como Tamriel/Radio Yermo (prefijo de videos `mpm_`). Sin promo cruzada hasta que tenga ≥ 2 públicos.
- **Frecuencia y hora:** ciclo 4 días, **15:00 CDMX** desde el 25-nov-2026 (antes 18:37; el usuario pidió más temprano). TV 77 %, MX 100 %, sugeridos 90 %: salir 3-4 h antes del pico de TV de la noche. Revisar con «Horas de actividad» de Studio cuando haya datos.

## FÓRMULA VIGENTE — investigación del 2026-12-18 (R45; para `mpm_colgate`)
**Fuentes:** `yt metricas mil_por_minuto 90` (`canales/metricas/mil_por_minuto_2026-12-18.json`) + `ideas mil_por_minuto --actualizar` (18-dic 18:18 UTC, 25 de 349 canales, ~1 352 de cuota; `canales/metricas/ideas/mil_por_minuto.md`) + `yt comentarios` (21 d: 0 nuevos) + yt-dlp (metraje).

**Lo nuestro (90 d):** 9 subs, 1 640 vistas, 9 397 min, 420 s de media, 47,9 % visto. Tráfico: sugeridos 72 % de vistas y 93 % del tiempo; suscripciones 20 %; búsqueda 4 %. TV 55 %, MX 52 %.
| video | vistas | % visto | dur. media | variable que probaba | ret. 10 % → final |
|---|---:|---:|---:|---|---|
| Takis (cifra) | 839 | 43,2 | 367 s | — (base) | 0,66 → 0,25 |
| Coca-Cola (cifra) | 421 | **55,2** | 493 s | — (base) | **0,72 → 0,44** |
| Monster (curiosidad «lo que hay DENTRO») | 314 | 49,9 | 496 s | gancho de curiosidad | 0,66 → 0,37 |
| Nescafé (noticia/pleito) | 168 | 43,5 | 307 s | noticia caliente | 0,62 → 0,27 |
| **Ferrero (temporada navideña) — 7 d** | **13** | **23,5** | 220 s | temporada + Atlas diorama en el gancho | sin curva |
- **Ferrero = el peor arranque del canal** (13 vistas a 7 días; Monster llevaba 49 a 4,6 d). Cambió DOS cosas a la vez (temporada y Atlas diorama en el gancho; §R79: se anota, no se repite). Las dos pruebas «de empaque» (noticia, temporada) quedaron bajo la base; la de curiosidad (Monster) quedó cerca de Coca-Cola.
- **Lo que sostiene:** la forma Takis/Coca-Cola (marca cotidiana + «Así se FABRICA» + cifra/dato + proceso con firma). Coca-Cola retiene mejor que todos (0,44 al final).

**Fuera (60 d, español, × sobre su mediana):** Nivea ×1 750 (Lo que Comes, 7 mil subs, https://youtu.be/UgVhKM1o5D4) · Nescafé ×519 (Fábricas del Mundo) · Coca-Cola ×341 (Lo que Comes) · Timberland ×304 / Levi's ×239 (Fábrica Secreta) · azúcar ×234 · Takis ×145 · Ferrero ×111 (Mundo Fábricas: el tema SÍ jala fuera; lo nuestro falló en el empaque) · **Colgate ×65 (El Mundo del Reciclaje, 8,8 mil subs, https://youtu.be/AsS2VSgrH3g)** · Maruchan ×83 · Dove ×35 · Tang ×34.
- **Señal de TEMA que se repite (≥ 3 canales): cuidado personal/casa NO comestible** (Nivea ×1 750, Colgate ×65, Dove ×35; antes Vicks ×2 290, Roma ×18) — **sigue sin probarse aquí** (la hipótesis del 10-dic se cambió por Ferrero).
- **Formato:** sin cambio: el título-pregunta gana y pierde en el mismo canal; los ×100+ van de 10 a 23 min.

**Fórmula vigente (18-dic):** = la del 10-dic, regresando a la base de Takis/Coca-Cola: marca cotidiana + «Así se FABRICA…» con la marca y UN dato con fuente + miniatura con el producto gigante y UNA palabra/cifra + curiosidad visual en el primer 10 % (la pregunta que todos se hicieron de niños) + proceso con nuestra firma (3D arcilla, plano, contador) + el negocio como CAPA a mitad + mitos con fuente; **14-16 min**; 15:00 CDMX. **Sin Atlas** (no es canal de mapas; Ferrero lo metió en el gancho y no se puede separar su efecto). **UNA variable: categoría NO comestible de cuidado personal.**
**Evitar:** temporada como gancho (Ferrero) · noticia como gancho (Nescafé, en pausa hasta 28-dic) · Takis/Nescafé otra vez · cifras sin fuente · copiar título/cifra de competidor · cambiar más de una variable.
**Comentarios:** 0 nuevos en 21 días (el único, @argomcia6405, ya se usó en Ferrero y caducó) → **sin agradecimientos ni críticas** (nunca inventar, §R18); pedir comentarios con una pregunta en el cierre.

**3 temas (18-dic):**
1. **Colgate (pasta dental)** ← ELEGIDO. Fuera: Colgate ×65 (El Mundo del Reciclaje) + categoría en 3 canales (Nivea ×1 750, Dove ×35) · nuestro: Coca-Cola ×1,17 y 55 % visto (marca cotidiana global con «secreto» de fábrica) + Monster (curiosidad «¿cómo meten…?»). En México «Colgate» = sinónimo de pasta de dientes (público MX 52 %). Gancho de curiosidad visual: **¿cómo le meten las RAYAS?** Metraje real: TNECD Morristown (planta de EE. UU., `YEM5eG7w8pc`), canal oficial Colgate-Palmolive (`q6d-lT-sa2Y`), CNN (`k3p7R280caw`); el resto de yt-dlp son canales de IA/reciclados (no se usan). **Variable:** no comestible. 14-16 min.
2. **Nivea Creme (lata azul)** — fuera ×1 750 (pero ×0,6 y ×1,46 en otros 2 canales) · metraje: «Nivea Factory Development Film» (Katchlight) + poco oficial. Reserva.
3. **Vicks VapoRub** — fuera ×2 290 (fuera de ventana) · metraje casi todo IA/reciclado y mitos médicos delicados. Reserva.

## (historial) FÓRMULA del 2026-12-10 — reemplazada por la del 2026-12-18 (R45; corregida el mismo día tras revisión)
**Fuentes:** `yt metricas mil_por_minuto 90` (`canales/metricas/mil_por_minuto_2026-12-10.json`) + panel (`canales/metricas/panel/mil_por_minuto.json`, ventana «últimos 7 d» = `p.7`) + `ideas mil_por_minuto` (`canales/metricas/ideas/mil_por_minuto.json`, 13:22 UTC, 25 de 325 canales, 1 352 de cuota) + yt-dlp (sin cuota) + `yt comentarios` (21 d). Nexlev/vidIQ apagados (producción): sin outliers ni keywords de ahí. **Sin datos por API:** CTR, impresiones y BÚSQUEDAS que nos encuentran (`busquedas: []` por 4.ª foto seguida; 29 vistas por búsqueda sin términos → solo Studio → Alcance, a mano). Lista de suscritos: «An internal error has occurred».

**Lo nuestro (90 d):** 4 subs, 1 105 vistas, 5 853 min, duración media 394 s, 46,3 % visto. Mediana de los 3 maduros = 276 vistas (= Coca-Cola, así que su ×1 es por definición).
| × med. | vistas | % visto | dur. media / duración | título | nota |
|---:|---:|---:|---|---|---|
| ×2,69 | 746 | 43,5 | 370 s / 14:12 | Takis «un negocio de 1,100 millones» (cifra) | −33 % al 10 % (~85 s) |
| ×1,0 | 281 | 50,6 | 451 s / 14:53 | Coca-Cola «9,553 millones al año» (cifra) | «muerto» el 29-nov (7 vistas); revivió solo: 178 vistas en los ÚLTIMOS 7 d (panel `p.7`) |
| ×0,54 | 148 | 46,1 | 326 s / 11:48 | Nescafé «y el PLEITO con Chiapas» (noticia) | −36 % al 10 % (~71 s); en los últimos 7 d: 43 vistas, 29,8 % visto (panel `p.7`) |
| sin madurar (4,6 d) | 106 | **58,9** | **585 s** / 16:35 | Monster «lo que hay DENTRO de la lata» (curiosidad) | −23 % al 10 % (~100 s), 0 subs; **muestra de 49 vistas**; madura el 12-dic |
- Retención (ponderada por vistas): 0,68 al 10 % · 0,47 a la mitad · 0,33 al final; la sangría está en el primer 10 % (23-36 %; ventanas de 71-100 s según la duración).
- Pico del CANAL: 121 vistas el 6-dic (día siguiente a Monster). Es total del canal, no de un video: Monster suma solo 49 en sus 7 d, así que el grueso parece Coca-Cola, pero no hay dato por video y día.
- Tráfico: **sugeridos 71 % de vistas y 93 % del tiempo** (6,9 min/vista); exploración (Inicio/suscripciones) 23 % de vistas pero 0,7 min/vista; búsqueda 2,6 %. TV 55 % (603/1 105), MX 49 % (538/1 105), hombres 25-34 (dato parcial: 100 % de una muestra mínima).
- Duración: en 4 videos, más duración = más minutos por vista (11:48 → 326 s; 14-15 min → 370-451 s; 16:35 → 585 s), pero n = 4 y el mejor (Monster) aún no madura. Observación, no regla.

**Fuera (60 d, español; × sobre la mediana de largos de su canal):**
| × | canal (subs, mediana) | video | min |
|---:|---|---|---:|
| ×2290 | Mundo de la Comida (6 100, med. 963) | «Así se Fabrica Vicks VapoRub: Dentro de la Fábrica…» (SIN pregunta) https://youtu.be/H9jpoy83CkM | 22,3 |
| ×1315 | Lo que Comes (6 810) | «¿Usas Crema NIVEA, pero sabes cómo se fabrica?» https://youtu.be/UgVhKM1o5D4 | 20,4 |
| ×398 | Mundo de la Comida (6 100) | Caldo MAGGI (pregunta) https://youtu.be/i1RjxEjJH0U | 21,5 |
| ×345 | Fábricas del Mundo (45 200) | Nescafé «lo que hay dentro del frasco te ASUSTARÁ» https://youtu.be/O0CbbkW_-Ug | 11,4 |
| ×257 / ×191 | Fábrica Secreta (21 400) | Levi's 501 https://youtu.be/wL2yXqzOJRc · Timberland https://youtu.be/hwvpRvatDf4 | 22,6 / 20,4 |
| ×241 | Lo que Comes (6 810) | Coca-Cola (pregunta) https://youtu.be/ygBlhJ6ilf8 | 21,8 |
| ×110 | Fabricas De Millones (386) | Takis, $1.130 millones https://youtu.be/6-fP4hsnnYg (194 781 vistas; nosotros 746 con casi el mismo título) | 12,8 |
| ×98 | Mundo Fábricas (31 700) | Ferrero Rocher «40 millones cada DÍA» https://youtu.be/Tg_aMu1z_Lc | 11,7 |
| ×61 / ×91 | Proceso México (5 930) | Billetes de $200 https://youtu.be/a-hRch1lVpQ · blindados https://youtu.be/OjZvx_gnSY4 | 22,5 / 22,0 |
| ×48 | Fábricas del Mundo (45 200) | Pavo navideño https://youtu.be/x78VteMwQGs | 10,0 |
| ×30 | Mega Fabricas (229 000, no replicable) | Chiles La Costeña https://youtu.be/DZNMmii45PY (767 296 vistas) | 13,4 |
| ×29 | Mundo Fábricas (31 700) | Pepsi «100 millones de litros cada día» https://youtu.be/nVnjvsWopZE | 9,7 |
| ×24 | Fábricas del Mundo (45 200) | Dove «¿TIENE INGREDIENTES CANCERÍGENOS? ¡CUIDADO!» (gancho de miedo) https://youtu.be/a8DXzscvTQ0 | 10,1 |
| ×18 | Lo que Comes (6 810) | Jabón Roma https://youtu.be/25bgByxbAOw | 17,5 |
**Contraejemplos del mismo JSON (no se omiten):** Takis «¿Comes TAKIS, pero sabes…?» Mundo de la Comida ×0,63 (https://youtu.be/7A1CaF4bDdI, mismo canal y fórmula del Vicks) · Panetón «Comes PANETÓN, pero ¿sabes…?» Fábricas del Mundo ×1,15 (https://youtu.be/Vm13BkrQ91k) · otros Takis ×0,47 (https://youtu.be/mW734EvsVa4) y ×1,89 (https://youtu.be/WxS7Tln-HCk) · Nivea Mega Fabricas ×0,6 (https://youtu.be/Yc5c-dIwdbc, 15 351 vistas, 23,9 min) y Fabricando ×1,46 (https://youtu.be/rNrbw5QQJ2g) · pavo Fabricando ×1,37 (https://youtu.be/k2ajvNvm9SE) y Mundo Fábricas ×0,02 (https://youtu.be/vMfznljbKrA, 1 día de vida).
- **Señal de TEMA (≥ 2 canales):** cuidado personal y casa (Vicks, Nivea, Roma, Dove; 3 canales, **no lo hemos tocado**), aunque más débil de lo que parece: Nivea dio ×1315 en un canal pero ×0,6 y ×1,46 en otros dos, y Dove ganó con gancho de miedo · refrescos (4 canales) · marcas mexicanas (6 canales) · temporada navideña: salió bien en 1 de 3 canales (pavo ×48; ×1,37 y ×0,02 en los otros) y Ferrero ×98 · Takis SATURADO (4 canales, solo uno ganó).
- **Señal de FORMATO: no concluyente.** El título-pregunta «¿Usas/Comes X, pero sabes…?» gana y pierde en el mismo canal (Vicks ×2290 sin pregunta, Takis con pregunta ×0,63; Panetón ×1,15). Los ×100+ van de **11 a 23 min**: la duración no los separa. «X millones cada día» (Ferrero, Pepsi) y «lo que hay DENTRO te asustará» (Fábricas del Mundo) aparecen en ganadores y en flojos.
- **El negocio solo no jala:** va como capa, nunca como gancho (las cifras en inglés de «How Coca-Cola makes money» y de M&M's no se guardaron: no se citan).

**Cruce → fórmula (10-dic):** con el MISMO tema y casi el mismo título (Takis), otro canal sacó ×110 y nosotros 746 vistas; lo que separa a los ganadores **no se ve en el título**: puede ser la miniatura, los primeros segundos o el azar del algoritmo (hay mucha varianza: Takis ×0,47 a ×110 en 4 canales). Lo que SÍ se repite es la **categoría casa/cuidado personal** en 3 canales. Además, el patrón «outlier de canal diminuto» todavía no funciona aquí: Monster se eligió por un ×1647 de AI Factory (1 360 subs) y lleva 106 vistas en 4,6 d; el Vicks ×2290 también es de un canal chico (6 100 subs, mediana 963).
**Fórmula vigente:** producto de casa que todos tienen + título «Así se FABRICA…» con la marca y un dato con fuente al inicio (§R08) + miniatura con el producto gigante y UNA palabra o cifra + gancho de curiosidad en el primer 10 % (Monster −23 % en ~100 s, Nescafé −36 % en ~71 s; la de Monster es de 49 vistas) + proceso con nuestra firma (3D, plano, contador) + el negocio como CAPA a mitad del video + mitos con datos y fuente; **14-16 min** (la duración del canal; 18-20 min queda como prueba aparte cuando Monster madure el 12-dic). Salir a las 15:00 CDMX en punto (Nescafé salió a las 17:12).
- Se corrige la del 29-nov: «la cifra en la miniatura mata» queda **sin dato para sostenerla ni tumbarla** (hablaba de la miniatura y del CTR, y hoy la API no da CTR; Takis y Coca llevan la cifra en el TÍTULO). Se decide con el CTR de Studio a mano.

**Evitar:** noticia o pleito como gancho mientras se mide (el experimento «noticia viral caliente» del 30-nov queda **EN PAUSA, no descartado**: 1 caso malo con duración —11:48, la más corta— y hora —17:12— mezcladas; se cierra con la medición del 28-dic) · Takis y Nescafé otra vez · el negocio como gancho del título · «te asustará» / «lo que no quieren que sepas» sin un dato real que sorprenda (§R46) · título o cifra copiados del competidor · cifras sin fuente · cambiar más de UNA variable por video (`docs/que_funciona.md`) · cuernos de toro / seda (fuera de marcas; ya doblados al español).

**Comentarios (§R18/§R50/§R46):** 1 solo en 21 días. **Usar:** @argomcia6405 (`Ugw07WmpkID243H_EOd4AaABAg`, 3-dic, en Nescafé; grep: sin usar en ningún video) = **queja suave + aporte**: abre con «Algo romántico para toda la sangre que quieren por la nota» (crítica al gancho de nota roja), felicita la explicación y dice que el problema real está en los contratos privados «suicidas o leoninos», no en la nota. Tarjeta dentro del punto de precio final / márgenes, con ironía ligera A SU FAVOR (regla del 5-dic, nunca ácido): darle la razón («y por eso esta vez seguimos el dinero, no el escándalo»). Sirve además como dato contra la noticia como gancho. El ~30 % de margen que cita es de café y autoservicios: **no va en la voz** salvo con fuente del margen en ese canal de venta (en Vicks = farmacias, no aplica). **Plazo:** el límite de 10 días (§R18) es de lo que sale en pantalla → `yt comentario` y PUBLICAR antes del **13-dic**; si no da tiempo, no se usa. **Corregir:** su punto (el contrato, no la nota) se reconoce en la tarjeta. **Críticas para burla:** 0 reales → no se inventan. Contestarle lo decide el usuario.
**Competidores (propuesta, no aplicada al json):** `@JPaniaguaDocs` SÍ existe con otro handle → reemplazar por el id `UCNhV7Jf9yRQsdP7lyLoVu7g` (@JPDocsOficial; yt-dlp sobre GOXp1qU_yik, 2,97 M vistas); quitar Detrás del Clip y Por Dentro De Todo (solo Shorts, fuera del nicho); sumar Fabricas De Millones `UC_nSH6Q5qkEnUSfqmnU9gnQ`, Lo que Comes `UC1u1GaF92pdDpjfTtlLghdg`, Mundo de la Comida `UCdI0zu7Cwrjst4HP6QqVfnw` (Adentro de la Fábrica NO: solo publica Shorts, sin mediana de largos); búsquedas «historia de la marca», «megafábrica», «millones al día» (sin «el negocio de» ni «cómo gana dinero»: chocan con «el negocio solo no jala»).
**Hueco atrasado:** ciclo de 4 d → tocaba el 9-dic.

**Hipótesis siguiente (UNA variable):** con un producto de casa **NO comestible** y todo lo demás igual a Takis/Coca-Cola (título «Así se FABRICA…» + dato, 14-16 min, 15:00 CDMX), el video pasa ×2 la mediana (≥ 550 vistas) a 7 días. Medir a 48 h y 7 días contra Takis y Coca-Cola; pedir el CTR de Studio a mano; en `publicados` anotar `formato` y `prueba: "categoría no comestible"`. Pendiente aparte: cerrar la curiosidad de Monster el 12-dic y el experimento de noticia el 28-dic.

**3 temas (10-dic; ninguno es noticia ni lista de secretos: §R46 aplica solo a la parte de mitos):**
1. **Vicks VapoRub** ← CANDIDATO, con condiciones (no «el recomendado» a ciegas) — fuera: Mundo de la Comida ×2290 (6 100 subs, med. 963) + Fábricas del Mundo ya lo hizo (https://youtu.be/9sQF9zjAQvc, 320 157 vistas, fuera de la ventana de 60 d) + categoría en 3 canales (Nivea ×1315 pero también ×0,6 y ×1,46; Roma ×18; Dove ×24 con gancho de miedo) · nuestro: Coca-Cola ×1 (producto de casa con «fórmula»), público MX/TV. **Variable:** categoría no comestible. Diciembre = resfriados. **Duración:** 14-16 min. **Datos verificados:** el ungüento es de 1894 (Lunsford Richardson, Greensboro; vendido como «Vick's Magic Croup Salve»); el nombre VapoRub y el frasco azul son de 1911 (vicks.com/en-us/vicks-history, NCpedia). **Condiciones antes de `nuevo`:** (a) metraje real de planta (P&G o prensa, México o EE. UU.) para ≥ 8 estaciones: en yt-dlp salen sobre todo canales de IA/reciclados (Process World, «Bone Vicks», Industrial ES); si no alcanza, el video quedaría casi todo en Flow «RECREACIÓN» → subir Nivea o Jabón Roma de la reserva (misma variable); (b) cada mito de salud (pies, niños < 2 años, alcanfor) con fuente oficial (FDA, COFEPRIS, etiqueta de P&G): riesgo de desinformación médica. Títulos: «Vicks VapoRub: así se FABRICA el ungüento de 1894» (49) · «Así se FABRICA el Vicks VapoRub: el ungüento de 1894» (52; formato idéntico a Takis/Coca) · reserva para una prueba de título aparte: «¿Usas Vicks VapoRub? Así se FABRICA por DENTRO» (46).
2. **Ferrero Rocher** (temporada) — fuera: Mundo Fábricas ×98 (https://youtu.be/Tg_aMu1z_Lc) + temporada navideña con señal en 1 de 3 canales (pavo ×48; ×1,37 y ×0,02) · nuestro: Takis ×2,69 (golosina de antojo). **Variable:** temporada navideña (publicar antes del ~20-dic). **Duración:** 14-16 min. **Cifra:** los «40 millones al día» son del título de otro canal; la fuente publicada da ~24 millones al día en Alba, dato de 2015 y de temporada alta (The Guardian, Wikipedia), y Expansión (sep-2024) da 12 millones → la cifra va DENTRO del video con año y fuente, nunca en el título. Títulos: «Ferrero Rocher: así se FABRICA el bombón de NAVIDAD» (51) · «Así se FABRICA el Ferrero Rocher que regalas en NAVIDAD» (55).
3. **La Costeña** — fuera: Mega Fabricas ×30 (https://youtu.be/DZNMmii45PY, 767 296 vistas; 229 mil subs, no replicable, y lo hizo hace 1 mes) + marcas mexicanas en 6 canales · nuestro: Takis ×2,69 (marca mexicana; MX 49 % del público). **Variable:** icono mexicano fuera del antojo (enlatado de despensa). **Duración:** 14-16 min. Títulos: «La Costeña: así se FABRICAN los chiles de MÉXICO» (48) · «Chiles La Costeña: así se FABRICAN por DENTRO» (45).
Reserva (misma variable que el 1): Nivea, Jabón Roma/Zote, Fabuloso · Jumex/Jarritos (refrescos MX). Todos los títulos pasan `youtube.revisar_titulo`.

## (historial) FÓRMULA del 29-nov-2026 (R45) — reemplazada por la del 2026-12-10
**Lo nuestro (yt metricas 90 d, 29-nov):** 2 subs, 532 vistas.
| video | vistas | % visto | impresiones | nota |
|---|---:|---:|---:|---|
| Takis «un negocio de 1,100 millones» (14:12) | 554 | 46 | 8,1 mil (CTR 3,2 %) | sugeridos 66 %, TV 77 %, 27 % se va antes del 10 % |
| Coca-Cola «9,553 millones al año» (14:53) | 7 | 2,3 | **36 en 3 días** (CTR 5,6 %) | sin avisos ni reclamos (Studio «—»): YouTube casi no lo probó |
Público: MX, hombres 25-34, TV 58 %. Búsquedas: sin datos. Retención Takis: 71 % al 10 %, 46 % a la mitad, 26 % al final.

**Fuera (ideas --actualizar 29-nov, 60 días, 9 competidores fijos en `canales/mil_por_minuto.json`):**
- TEMA con señal en ≥ 2 canales: **Monster Energy** — AI Factory (1 360 subs) ×1647 «Así fabrican MONSTER ENERGY: el INGREDIENTE que preocupa a los cardiólogos» https://youtu.be/pafzEOZK0hY · Fábricas del Mundo ×317 (5 M) https://youtu.be/b6gPSI0DSaY · JPaniagua ×5,5 (alta).
- FORMATO repetido en canales chicos: **«¿Usas/Comes X, pero sabes cómo se fabrica?» con producto de casa** — Vicks VapoRub ×2729 (Mundo de la Comida, 5,9 mil subs, 2,2 M) https://youtu.be/H9jpoy83CkM · NIVEA ×1129 (Lo que Comes, 3,6 M) https://youtu.be/UgVhKM1o5D4 · Mortadela ×253 · Coca-Cola ×186 (Lo que Comes, 588 mil).
- Iconos mexicanos: La Costeña ×167 (2,6 M), billetes de $200 ×83 y ×61 (Proceso México, 5,5 mil subs).
- Duración de los ganadores: 10-23 min (los de canales chicos 19-22).
- Ganchos de los ganadores: CURIOSIDAD/peligro («el INGREDIENTE que preocupa», «lo que HAY DENTRO te asusta»), no la cifra en dinero.

**Cruce → fórmula:** marca que todos tienen en casa + gancho de curiosidad o peligro en título Y miniatura (lo de dentro, el ingrediente, el secreto del negocio) + proceso con nuestra firma (3D, plano, contador) + mitos con datos; 16-18 min. La cifra de dinero se queda DENTRO del video, no en la miniatura (Coca-Cola: cifra → 36 impresiones; Takis: cifra → CTR 3,2 %).
**Evitar:** miniatura con solo una cifra; temas sin señal fuera; título copiado del competidor.

**3 temas (29-nov):**
1. **Monster Energy** — fuera ×1647 + ×317 (2 canales) · nuestro: Takis (marca de antojo, hombres 25-34). Variable: gancho de curiosidad + ángulo de negocio propio (verificar). ← ELEGIDO
2. **Vicks VapoRub** — fuera ×2729 (canal chico) · nuestro: público MX/TV. Variable: producto de casa no comestible.
3. **La Costeña** — fuera ×167 · nuestro: marca mexicana como Takis. Variable: icono nacional.
**Hipótesis:** el gancho de curiosidad sube el CTR > 5 % y YouTube vuelve a probar el canal. Medir a 48 h y 7 días contra Takis.

**Lecciones de producción (mpm_monster, 29-nov-2026):**
- `metraje.md` de un agente NO basta: 59 de 133 tramos fijados a mano estaban mal (otro año en pantalla, reportero a cámara, cifra que contradice, logos de Telefe, una menor en primer plano por una búsqueda abierta). Tras `bajar`: hojas `medios` revisadas por subagente + reemplazos buscados por 2 subagentes con hojas cada 2 s (`bajar N --url URL --desde S`). Las búsquedas abiertas (`["texto", ...]`) solo para b-roll neutro.
- Fuentes buenas para bebidas: B-roll 4K de producto (`_ylfSRbJX4o`, `lGlYH_kbzcM`), camiones Coca-Cola México (`XQD8XdCAFRI`), llenadora/engargoladora (`CrN37Wrnsrs`), Ball por dentro (`ucOBq_no96o`).
- Flow: el proyecto nuevo arranca en 1:1 → poner 16:9 ANTES del primer prompt. Un prompt de «río de latas de marca» falló 4 de 4: sin A/B, no insistir.
- Mitos con número (666) → pantalla propia que lo demuestre (letras, suma), no el clip del presentador.

## Primeros temas (los 3 con referencia ×; elegir con `fab.py ideas mil_por_minuto` cuando haya datos)
1. **Takis** (mexicano, Barcel/Bimbo; ref. JPaniagua ×6,8) · 2. **Coca-Cola en México** (FEMSA) · 3. **Bimbo / Gansito** · reserva:
   Sabritas, Maruchan con NUESTRA receta (no copiar su guion), Lego, Crayola, chicles, tortillas industriales (Maseca).

## Alta HECHA (19-nov-2026, 2.ª sesión): pasos 1-4 de abajo listos (descripción, palabras clave, MX, no es para niños en Studio; json, panel, filtro, tema `planta`, C20, bitácora, commit). QUEDA SOLO: el usuario verifica (SMS) y conecta la API → Claude sube banner (`banner_subido` en el json) e idioma es-419.

### (histórico) PENDIENTE del alta (19-nov-2026, sesión cortada por contexto)
1. Studio → Personalización: comprobar que el logo quedó publicado; **descripción** del canal, palabras clave, país MX, no es para niños
   (Configuración → Canal). Ver `canales/radio_yermo.json` y BITACORA del 17-nov como modelo.
2. `canales/mil_por_minuto.json` (copiar estructura de `canales/radio_yermo.json`: canal_id, nombre, handle, estilo, horario, banner,
   publicados: []), color en `nucleo/panel_v2.html` (`mil_por_minuto:"#ff6a1a"`), `PROTEGIDOS`+`PREFIJOS("mpm_")` en `nucleo/filtro_canal.py`,
   tema `planta` en `mg_mapa.py`/`peg_estilos.py` (naranja (255,106,26), acero (15,18,22), amarillo (255,196,0)).
3. Fila **§C20** en `CLAUDE.md` (tabla de estilos) + sección `### C20` en `docs/reglas_globales_completas.md`; línea en `BITACORA.md`;
   memoria `canal-mil-por-minuto.md` + línea en MEMORY.md.
4. `git status` → commit en español de código/config/arte (sin tokens ni métricas) y `git push`.
5. Decir al usuario: verificar por SMS (youtube.com/verify, con el canal Mil por Minuto activo) y conectarlo a la API → luego subir banner e idioma es-419.
