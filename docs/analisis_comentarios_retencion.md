# Comentarios en pantalla y retención: análisis del 30-nov-2026

**Pregunta:** ¿mostrar tantos comentarios en el video (agradecimientos, críticas con burla, tarjetas) baja la retención? ¿Hay que reducirlos?

**Respuesta corta:** no hay que reducir la cantidad. En conjunto los tramos de comentarios cuestan ~0 de retención (mediana por video −0.8 %, o sea, nada). Lo que sí importa es **el tipo y la forma**: las críticas con burla retienen MEJOR que el contenido de alrededor; los bloques de «gracias» genéricos son los únicos que pierden gente.

## Método
- 26 videos públicos con tramos de comentarios (Warcraft 12, Tamriel 10, CoD 4, Gaming 1) + 12 sin comentarios de control. Curva de retención completa de YouTube Analytics (`audienceWatchRatio` por `elapsedVideoTimeRatio`, 100 puntos).
- Tramos de comentarios sacados de cada `timeline.json` (escenas `gracias*`, `ag*`, `burla*`, `cr*`) y de las tarjetas `com("ancla", id)` de `efectos.py` (ancla → frase → segundo). 94 tramos medibles (fuera el primer minuto y los últimos 45 s).
- Medida: % de la audiencia que se va por minuto DENTRO del tramo, comparado con los 90 s de antes y de después (sin otros comentarios ni Overgear).
- **Control: el tramo de Overgear** pierde 5.2 veces más gente que su alrededor (5 de 5 tramos peores) → el método sí detecta los tramos que la gente salta.

## Resultados (pérdida por minuto vs los 90 s de alrededor; 1.0 = igual)
| Tipo de tramo | n | Mediana | Peores (≥ 1.5×) | Mejores que alrededor |
|---|---|---|---|---|
| OVERGEAR (control) | 5 | **×5.17** | 5/5 | 0/5 |
| Bloque de GRACIAS | 25 | **×1.33** | 12/25 | 11/25 |
| Tarjeta suelta dentro de un punto | 27 | ×1.20 | 9/27 | 11/27 |
| Bloque CRÍTICA + burla | 42 | **×0.65** | 13/42 | 23/42 |

- Por posición: 0-5 min ×0.95 · **5-12 min ×1.11** (la zona más delicada) · 12+ min ×0.84.
- Por canal: Tamriel ×0.62 · CoD ×1.06 · Warcraft ×1.25 (Warcraft es donde más pesan los «gracias»).
- Costo total por video: mediana −0.8 % de audiencia (nada). Los que más perdieron: `wow_oro_forever` (+15 %), `tes_builds_rotas` (+16 %), `wow_errores_forever` (+12 %), `wow_primera_semana` (+10 %); los que GANARON con sus comentarios: `wow_ruta_forever` (−16 %), `wow_objetos_secretos_forever` (−14 %), `wow_addons_forever` (−11 %), `tes_reina_loba` (−22 %).

## Qué separa un «gracias» que hunde la curva de uno que la sostiene
**Los que hundieron** (oro_forever gracias1 ×9, errores_forever gracias2 ×6, primera_semana ×5):
- Anuncian la pausa: «Antes de seguir, gracias…», «Y antes del número nueve, otra tanda de comentarios…». La gente oye «pausa» y salta.
- Relleno genérico: «Todos se leen, y todos se toman en cuenta para mejorar el canal».
- Pegados a otro tramo que no es contenido (primera_semana: gracias justo DESPUÉS de Overgear = dos tramos seguidos para saltar).

**Los que sostuvieron o subieron** (addons gracias2, errores_30_60 gracias2, ruta_forever gracias1):
- Un comentario gracioso con remate («Solo he jugado una tarde y ya cometí 25 errores. Tranquilo: con estos add-ons, a lo mejor solo cometes veinte»).
- Historias concretas de jugadores con respuesta personal (Sakaan, Mateo y la Feria de la Luna Negra).
- Cierran con un gancho al siguiente punto: «Y ahora, a la zona que casi nadie de la Alianza conoce».

## ¿Hay beneficio?
Correlación, no prueba (los videos con comentarios son más nuevos, más largos y del lanzamiento de Forever), pero todo apunta al mismo lado:
| Canal | Comentarios / 1000 vistas (sin → con) | Suscriptores / 1000 vistas (sin → con) |
|---|---|---|
| Warcraft | 0.4 → 1.3 | 0.9 → 3.2 |
| Tamriel | 1.3 → 2.5 | 1.6 → 6.9 |
| CoD | 1.3 → 3.1 | 4.2 → 3.5 |

Contraste: **Runa Caída casi no lee comentarios** y es el canal con mejor retención (AVP 50 % a 24 min) y más comentarios por cada mil vistas (4.1). Leer comentarios no es lo que genera comentarios; ayuda, pero el tema y la voz pesan más.

La AVP de Warcraft bajó de ~49 % (oct, sin comentarios, 15 min) a ~41 % (nov, con comentarios, 24 min). Corrigiendo por duración queda una brecha de ~7 puntos, pero los tramos de comentarios solo explican ~1 punto de eso (son el 5-13 % del video). El resto viene del cambio de formato (guías largas de Forever con varias voces en lugar de curiosidades de 15 min).

## Fuera de casa
No hay estudios que midan esto: las guías de retención solo repiten que los tramos que no son contenido (patrocinios, saludos) son puntos de salida y que hay que hacerlos cortos, ponerlos en pausas naturales y adelantar lo que viene. Nuestro control de Overgear lo confirma; nuestros comentarios no se comportan como un patrocinio.

## Propuesta de regla (pendiente del OK del usuario)
No recortar la cantidad. Cambiar la forma:
1. Críticas con burla: se quedan tal cual (retienen mejor que el contenido).
2. Los ≥ 4 agradecimientos de §R18 van **con algo dentro** (anécdota concreta, remate o respuesta personal), nunca solos con relleno; mejor repartidos como tarjetas dentro de los puntos que en un bloque aparte.
3. Prohibido anunciar la pausa («antes de seguir…», «otra tanda de comentarios…»): entrar directo al comentario.
4. Todo bloque de gracias cierra con gancho al siguiente punto. ≤ 25 s por bloque.
5. Nunca pegado a Overgear ni a otro tramo que no sea contenido; en el minuto 5-12, solo si es gracioso.

## Repetirlo
`python nucleo/ret_comentarios.py cronicas_warcraft cronicas_tamriel cronicas_cod` (curvas en `canales/metricas/`, fuera de git).
Con el script definitivo, que además reconoce las tarjetas `com("…", C_NOMBRE)` de Tamriel, las cifras quedan: GRACIAS ×1.55
(13/25 peores), tarjeta suelta ×1.24, CRÍTICA + burla ×0.68 (22/41 mejores que alrededor), Overgear ×5.17; minuto 5-12 ×1.25,
12+ ×0.84; costo mediano por video −0.2 %. Misma conclusión, algo más marcada para los «gracias».
