# Radar de noticias de los «buenos días» (el usuario, 19-dic-2026)

**Para qué:** aprovechar los picos de audiencia de los temas que ya controlamos. Cada «buenos días», un agente revisa las noticias
recientes de la categoría de cada canal y dice si hay algo lo bastante relevante para PRIORIZAR un video de ese canal. Ejemplo: en
T Menos Cero, un lanzamiento grande que la gente está buscando hoy. El usuario recibe un reporte con gráficas por Rayo (o WhatsApp).

**Canales (los que tienen producción):** Warcraft, Radio Yermo, Tamriel, Runa Caída, Expediente 141, Crónicas del gaming, Kuriox,
Mil por Minuto, T Menos Cero y Mapped in Blocks. Búsquedas y colores en `nucleo/datos/radar_canales.json` (agregar un canal = una
entrada ahí).

## Ventana de relevancia (el usuario, 19-dic-2026): ±3 DÍAS
- Cuenta lo que **pasó en los últimos 3 días** o lo que **va a pasar en los próximos 3 días** (un lanzamiento, un parche, un
  evento, un estreno, un despegue).
- **Excepción: anuncio especial.** Un anuncio grande del dueño del juego o del tema cuenta aunque lo anunciado sea lejano, si el
  ANUNCIO tiene ≤ 3 días. Ejemplo del usuario: «Bethesda acaba de anunciar el lanzamiento de Elder Scrolls 6». Aplica a revelaciones
  oficiales (fecha de salida, tráiler, juego o temporada nuevos, cierre o cancelación); no a rumores ni filtraciones sin confirmar.
- Fuera de esa ventana, una noticia solo entra como **dato dentro de otro video** (§R49), nunca para priorizar uno.
- Canales atemporales (Kuriox, Mil por Minuto, Mapped in Blocks): la noticia solo prioriza un video si además trae **pico de
  audiencia** medido (videos de 72 h con vistas por hora muy arriba de lo normal del tema) y encaja con la fórmula del canal (para
  Mil por Minuto, una marca en polémica; ver `canales/formula/mil_por_minuto.md` y el experimento de noticia caliente).

## Pasos (dentro de `python fab.py buenosdias`)
1. **Recolectar (sin tokens):** `python nucleo/radar_noticias.py recolectar` → `canales/metricas/radar/AAAA-MM-DD/radar.json`
   (Google News MX y EE. UU. con `when:3d` + YouTube: los videos de 72 h más vistos de cada tema, con vistas por hora). Gasta
   ~2 000 de cuota de la API de YouTube (20 búsquedas). Lo corre `buenosdias` solo.
2. **Agente (UNO, Opus, en segundo plano):** el hilo de «buenos días» lanza un subagente con el prompt de abajo. Escribe
   `veredicto.json` en la misma carpeta.
3. **Reporte:** `python nucleo/radar_noticias.py reporte --rayo` → láminas verticales 1080×1350 (portada con lo que haría hoy y
   urgencia por canal, picos de audiencia y noticias, una lámina por canal) en `…/reporte/` y las manda por Rayo.
4. En el plan del día, ≤ 2 líneas: qué canal tiene una ola que aprovechar y qué video propone el radar. Si un canal sale
   «priorizar» con urgencia ≥ 7, ese video pasa al frente del calendario (lo decide Claude con datos, §R79, y lo anota).

## Prompt del agente (paso 2)
> Eres el radar de noticias de la Fábrica de Animaciones (`C:\FabricaAnimaciones`). Lee `docs/radar_noticias.md` (la ventana de
> ±3 días y la excepción de anuncios especiales son obligatorias) y `canales/metricas/radar/<HOY>/radar.json`. Para cada canal:
> (1) mira sus noticias y sus videos de 72 h; (2) comprueba con WebSearch en modo «extended» (la búsqueda normal no trae lo de
> los últimos días: medido el 19-dic) y WebFetch, en fuente oficial o medio serio, los 1-3
> hechos candidatos (fecha exacta del hecho o del evento, qué pasó, que no sea rumor); (3) mira `canales/formula/<alias>.md`
> (sección FÓRMULA VIGENTE) y los títulos recientes del canal en `canales/<alias>.json` → `publicados` para no repetir tema;
> (4) decide. Escribe `canales/metricas/radar/<HOY>/veredicto.json` con:
> `{"global": {"decisiones": ["≤ 4 frases cortas en español, la más urgente primero, cada una con canal + qué video + cuándo"]},
>   "canales": {"<alias>": {"accion": "priorizar|dato|nada", "urgencia": 0-10, "tema": "el hecho en una línea",
>   "fecha_hecho": "AAAA-MM-DD (o la del evento próximo)", "edad_dias": n (negativo = faltan n días), "por_que": "≤ 2 frases:
>   por qué sí o por qué no, con el número que lo prueba (vistas/hora, noticias)", "titulo_propuesto": "si accion = priorizar,
>   40-55 caracteres según las reglas de títulos (§R08), en el idioma del canal", "fuentes": ["url", …]}}}`.
> Urgencia: 9-10 = la ola es hoy o mañana y es grande; 7-8 = vale la pena adelantar el calendario; 4-6 = dato dentro del próximo
> video; 0-3 = nada. Sé estricto: «priorizar» solo con hecho comprobado dentro de la ventana (o anuncio especial) Y señal de
> audiencia. No inventes cifras; si no se pudo comprobar, dilo. Sin Sonnet. Responde al final con las decisiones globales.

## Envío
- **ESTILO DE CADA CANAL, SIEMPRE (el usuario, 19-dic-2026):** cada página de canal lleva arriba el BANNER real del canal de fondo (recorte 4:1 fundido con la página), su avatar redondo con aro de su color, la píldora de la acción y el medidor de urgencia; la página entera en los tonos OSCUROS del canal (`TEMAS` en `radar_noticias.py`: fondo + acento) para leer cómodo. El arte se baja solo de YouTube (`radar_noticias.py arte`, queda en `canales/arte/<alias>/_radar_*.jpg`). Canal nuevo en el radar = agregar su par de colores en `TEMAS`.
- **SIEMPRE en PDF (el usuario, 19-dic-2026: «para poderlo leer más cómodo»):** `reporte` arma `Radar_fabrica_AAAA-MM-DD.pdf` (una lámina por página) y `--rayo` manda SOLO el PDF. Las PNG quedan en la carpeta como respaldo.
- Rayo: `python nucleo/radar_noticias.py reporte --rayo` (carpeta entera al POCO X7). El usuario pidió el reporte por Rayo o WhatsApp
  (19-dic-2026): esto es un pedido permanente para el radar, no para otros archivos (§R67 sigue para lo demás).
