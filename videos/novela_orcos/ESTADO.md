# Capítulo 3 de «Nadie Lee la Misión»: Una más y me duermo
Canal: `nadie_lee_la_mision` · comedia visual con pocas voces · reglas en `canales/formula/nadie_lee_la_mision.md` (§ comedia) y `docs/atlas3d_capas.md` §15.6.
## ▶ REANUDADO (31-dic-2026)
- Edson, con el capítulo 2 ya subido: «hya que hacer el video de los orcos el decomedia». Se produce completo hasta el MASTER.
- **Fecha meta: mié 6-ene-2027 12:00 CDMX** (1-ene + ciclo de 5 días). Es meta, no candado: la calidad va encima de la fecha (Edson) y no se parte el capítulo.
- **Voces: ya hay saldo.** Cuenta 4 = 48 988 créditos (31-dic); los diálogos del libreto suman ~2 100 letras. Tope para este capítulo: 8 000. Faltan voces de Tomasgarcia, Curita, Miomio y Sinsueño. No borrar voces de la cuenta sin preguntarle a Edson.
- **Orden:** escena 3 «La fila del jabalí» en borrador → las otras diez en borrador con voz → revisor aparte → dibujo final → mezcla (≥ 90 % sonidos del juego, música de Classic en todas) → MASTER.
- Máquina: fila normal, detrás de lo que tiene fecha antes (Yermo 2-ene, Warcraft 1-ene, Tamriel 3-ene).

## Pausa del 29-dic (LEVANTADA el 31-dic; sirve de lista para retomar)
- Edson, en la sesión de Runa: «pausa la novela de orcos y dale prioridad a lo tuyo despue sde lo tuyo sigue vancleef». Levantada por Edson el 31-dic.
- **Hecho:** escena 1 con voz de Thralldos y música, `render/escena1_voz_y_musica.mp4`, ya enseñada; falta saber si Edson la aprueba así.
- **Al reanudar, escena 3 «La fila del jabalí»:** 1) en turno.py: `python exp/exporta.py ver saca cosas sonidos` y luego `python exp/exporta.py terreno` (no alcanzaron a correr); 2) revisar armas, poses y ojos, y elegir desde qué segundo entra la música de Durotar (`exp/mus3.json`); 3) hojas de prueba con `exp/mira.py`; 4) `python corre_o.py 540 a b c junta`. Voces guía y mezcla ya están escritas; `mezcla_o.py` no se ha podido probar sin los sonidos.

## Escena 1 con voz de Thralldos y música: lista (29-dic, 20:04)
- `render/escena1_voz_y_musica.mp4` (31.2 s, borrador a 540 agrandado). Whisper entiende las frases; revisada entera en hojas; la música sola queda a 0-8 dB de la mezcla en casi todos los segundos, menos en «Dos.» y los instantes de rechazo.
- ElevenLabs cuenta 4: gastados 121 de 200; quedan 2,304. Flojo: la definición sube con el dibujo final.

## Nota de Edson del 29-dic, 20:00: «nomas le falta musica del juego»
- Con eso la escena 1 queda aprobada en lo demás y se arranca la escena 3. **En todo el capítulo cada escena lleva música del juego que se oiga.**
- `mezcla_1.py`: el tema de Classic suena de principio a fin (`tema()`); se desinfla en cada rechazo y vuelve más lento; silencio solo en «Dos.»; baja 5 dB bajo la voz en un solo paso al final. Imprime música sola contra mezcla, segundo a segundo. La versión anterior quedó en `mezcla_1_v1.py`.
- `corta_voz1.py`: tomas elegidas de Thralldos (g1 y g2 turbo semilla 7; g3 y g4 turbo semilla 21).
- Escena 3: `voz_guia3.py` (voces gratis, ya caben en sus planos), `mezcla_o.py` con la misma música continua, `python corre_o.py 540 a b c junta` hace todo. Falta sacar modelos del juego (`exp/exporta.log`) y elegir de qué segundo entra la música (`exp/mus3.json`).

## Avance del 29-dic, 20:00 (voz de Thralldos y escena 3)
- Edson: los orcos repetidos del final de la escena 1 «Se quedan» (lo pasó Tlacuache).
- Tlacuache autorizó 200 créditos SOLO para la voz de Thralldos en la escena 1: `voz_eleven1.py`, gasto en `audio/eleven/gasto.json` (van 121 en tres versiones). La versión con voz gratuita queda en `render/escena1_borrador_voz_gratuita.mp4` y `audio/guia/_alonso/`.
- Escena 3, sin máquina: `exp/comprueba.py` confirma en el catálogo del juego el jabalí clásico (`creature/boar/boar.m2`, piel `boarskinbrown`), los trols, la orca y los 39 sonidos y músicas. Las 7 armas y las poses se ven hasta sacarlas del juego: `python exp/exporta.py ver saca cosas sonidos terreno` en turno.py. Los de la fila respiran con `Stand` en movimiento, así que parpadean solos; solo las poses congeladas necesitan `ojos()`.

## Escena 1, notas de Edson del 29-dic por la noche
- «lavoz no esta tan chida se esuccha robot» → `voz_guia1.py`: voz neuronal de Edge (es-US Alonso, gratis) bajada como cinta; la de Windows quedó en `audio/guia/_pablo/`. La definitiva sigue siendo NLM Thralldos (ElevenLabs), pendiente de su sí.
- «la interfaz no es la del juego original… deberias ver como es la creacion de personaje de vanilla» → `post_1.py` calca `CharacterCreate.xml` de Classic 1.13.2 (github.com/Gethe/wow-ui-source, rama 1.13.2): medidas sobre 768 de alto, piezas y textos del juego (`exp/ui/`, `exp/ui/textos.json`). Nombre ×1.9 y avisos ×1.3 para que se lean en celular, en su sitio original. El orco va al centro. Versión anterior: `post_1_ui_vieja.py`.
- ✔ Dibujada y revisada completa el 29-dic 19:48: `render/escena1_borrador.mp4` (31.2 s, 24 MB). Falta el visto de Edson; la escena 3 espera.
- Fondo menos rojo: `menos_rojo()` en `post_1.py` (solo rojos y naranjas).

## En curso
- 29-dic-2026 · Edson cambió el capítulo 3: ya no Broxigar, sino los orcos iniciales, cómico. ✔ `escaleta.md` (10 escenas, 9-10 min) con textos oficiales. Enseñada a Edson: ESPERA lo que diga del chiste antes del libreto.
- ★ 29-dic · Edson: «antes de crear y renderizar dime como sera el guion y que chistes usaras y te digo que entra y que se va». NADA de voces, modelos ni render hasta que él escoja. Lista numerada de 14 chistes enseñada en el chat.
- ★ 29-dic · versión 1 RECHAZADA salvo la leña para hacer garrotes: «lo demas siento que no da risa… situaciones reales de jugadores y rompiendo un poco la cuarta pared». ✔ versión 2 en `escaleta.md` (el orco sabe que lo maneja un jugador). Enseñada; espera qué entra y qué se va.
- ★ 29-dic · versión 2: «estos ya estan mucho mejor» (no quitó ninguno). Y su molde: «el capitulo de la bandera de grito de guerra del capitan grim es un ejemplo perfecto un monton de situaciones reales de los jugadores en una batalla combinadas como desconexiones, jugadores pro, jugadores nuevos etc esa comedia es muy buena por eso» = `UViEYkpvbYE` (The Warsong Gulch Experience). SIGUE: versión 3 = los mismos chistes COMBINADOS en un mismo lugar con varios tipos de jugador a la vez.
- ✔ versión 3 en `escaleta.md`: un grupo, una meta (medallón 0/1), una noche; las manías chocan en la cueva. Enseñada; espera su sí para el libreto. Voces: a la cuenta 4 le quedan ~3 500 y Warcraft usa ~3 100, así que no caben hasta que renueve (16-ene) o se recargue.
- ★ 29-dic · Edson: «haz una prueba de voces comicas de orcos crea las voces en eleven labs de una conversacion de prueba de algun chiste». ✔ `voz_prueba.py` (3 voces nuevas × 3 versiones, Voice Design, cuenta 4) + `mezcla_prueba.py` → `salida/prueba_voces_orcos.mp4` (chiste de los garrotes, OPCIÓN 1/2/3). Las palabras NO se comprobaron con Whisper. Los ids provisionales están en `audio/diseno/ids.json`; la cuenta 4 tiene 30 de 30 lugares: para guardar la elegida hay que liberar uno (preguntar) o usar la 3 (1 lugar libre).
- ★ 29-dic · nombres sin números (solo letras, 2-12): Thralldos y Tomasgarcia.
- ★ 29-dic · **EDSON ELIGIÓ «las de la opcion 1»** = `roko_1` (Thralldos), `zog_1` (peón), `viejo_1` (Viejosabio). Muestras en `audio/diseno/`. ✔ GUARDADAS en la cuenta 4 (`voces.json`): NLM Thralldos `eW4GtMJS3d6h7hCA16ej` · NLM Zog peon `YpIkEBwuBr87Y5iE4nZd` · NLM Viejosabio `TrLChdGk2Eh2ah3dws6W`. Con el sí de Edson se quitaron Frodnar, Niña y Anciana del mod de Skyrim.
- ✔ 29-dic · LIBRETO COMPLETO en `libreto.md` (~7:30, 12 escenas). Cambios contra la v3: Miomio pasa a orco y Sinsueño a trol (taurens y no-muertos no empiezan en este valle); el grupo queda en 5, el máximo. ESPERA el sí de Edson: nada de voces, modelos ni render.
- ★ 29-dic · **REGLA DE EDSON: ≥ 90 % de los efectos (golpes, gritos, ambiente, interfaz) son del juego.** Tabla y cuenta en `libreto.md` § SONIDOS; volver a contar en la mezcla.
- ★ 29-dic · Edson no entendió «fue él» y pidió «situaciones comunes con humor y en algunas rompiendo la cuarta pared como la de la bandera de capitan grim» → `libreto.md` es la VERSIÓN 2: cada personaje ES un jugador, cuarta pared solo en 4 de 12 escenas. La anterior quedó en `libreto_v1.md`. ESPERA su sí.
- ★★ 29-dic · **EDSON APROBÓ EL LIBRETO v2: «entran todas»**, y pidió «animaciones rapidas o sea energeticas cambios de camara y animacion rapidas para no aburrirnos». → `planos.py`/`planos.md`: 255 planos, 356 s, un corte cada 1,4 s (Gorak 1,2-1,8; Grim 2,2-3,2). SIGUE: la sesión cómica (local_060d2f1f) hace el borrador de la escena 3 «La fila del jabalí» para probar la energía; con la reacción de Edson, las otras once. Voces: faltan 3 personajes y saldo. Máquina: después de Runa y VanCleef.
- ★ 29-dic 18:45 · Edson: «haz la primera escena en borrador y te digo si esta bien» → PRIMERO la escena 1 «El nombre» (~23 s); la del jabalí y las demás esperan su respuesta. Paso en la fila hasta mié 30 12:00.
- ★ 29-dic · Edson: «para estos de comedia recuerda usar los modelos de wow vanilla son mas graciosos» → SOLO modelos de WoW Classic (`novela_comica_prueba/exp/vanilla.py`). PROHIBIDOS aquí `o1_orco_nv1` (retail HD y además mujer), `o1_trol_nv1`, `o1_tauren_nv1`; `o1_jabali_durotar` sin comprobar.
- ⏸ 29-dic 20:03 · **EN PAUSA (Edson, en la sesión de Runa: «pausa la novela de orcos y dale prioridad a lo tuyo despue sde lo tuyo sigue vancleef»).** Orden: Runa → VanCleef → orcos cuando él diga. Al volver: dibujar la escena 1 (voz de Thralldos y música ya listas) y luego el borrador de la escena 3.
- DESPUÉS de que escoja: libreto y voces (no gastan máquina) → borrador barato con muñecos para probar si da risa → escenarios → animación. La máquina es primero de Runa y de VanCleef.
- ★ 29-dic 19:05 · Edson sobre la escena 1 (antes de verla animada, con la descripción): «Le falta gracia» → v2 de 31 s: la panza se suelta con el rechazo, y tras «Dos.» le cae al lado otro orco igual con el mismo discurso (Thralltres, «Tres.») y luego llueven más (cuatro a ocho); a todos se les cae la pose a la vez. Nombres verdes encima. La versión del libreto está en `toma1_v1.py`.
- ◐ Escena 1: `toma1.py` → `toma/e1_p.json` · `corre_1.py 540 e1` (en turno.py) → `render/e1_p.mp4` · `mezcla_1.py` · `post_1.py _p` → `render/escena1_borrador.mp4`. Escena 3 escrita sin probar (`toma3.py`), espera su respuesta.
- ★ 29-dic · Edson: «no tiene ojos ese orco» → el modelo de vanilla parpadea con el hueso `bone_26` (escala 1 = cerrado) y la pose quieta (`Stand` congelado en .1 s) caía en un parpadeo. `ojos(i)` en `toma1.py` los deja abiertos y `CIERRA` lleva los parpadeos. Aplicar lo mismo en las demás escenas con orcos.
## Decisiones sin el usuario
- Duración 9-10 min y no 12-14: la comedia visual cuesta más animación por minuto y no debe estirarse.
- Broxigar queda guardado en la fórmula, no borrado.
