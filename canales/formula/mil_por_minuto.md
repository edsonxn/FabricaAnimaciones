# Fórmula — Mil por Minuto (`mil_por_minuto`, cómo se fabrican las cosas)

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

## FÓRMULA VIGENTE — investigación del 29-nov-2026 (R45)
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
