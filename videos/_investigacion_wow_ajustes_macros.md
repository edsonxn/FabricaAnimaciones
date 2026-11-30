# Investigación: «30 AJUSTES y MACROS que DEBES poner en WoW Forever»

Hecha el **30-nov-2026** (26 días después del lanzamiento de WoW Forever, 4-nov-2026). Canal: Crónicas de Warcraft. Cuenta regresiva 30 → 1, sale el **vie 4-dic-2026** (5 días antes de las bandas del 9-dic). Patrocinador: Overgear (coaching).
Público: tramo 30-45, muchos nuevos o que vuelven tras años. Mezcla final: **16 AJUSTES + 14 MACROS** (+ 10 de reserva).

## Cómo leer la confianza
- **OFICIAL** = notas de hotfix de Blizzard de Forever (página única, leída hoy, último encabezado «November 25, 2026»).
- **CLIENTE-FOREVER** = se ve funcionando en el cliente de Forever en un video fechado después del 4-nov (o en la beta de octubre si se indica), con minuto.
- **GUÍA** = guía escrita para Forever (method.gg, rankedboost) — no siempre con fecha de prueba.
- **es-MX (DPT)** = nombre del menú tal como lo dice en voz DonPipeloTV (Colombia, cliente es-MX) en su video de ajustes; el texto exacto en pantalla hay que confirmarlo en el cuadro del video. **es-MX SIN CONFIRMAR** = solo tengo el nombre en inglés; el guion debe decirlo descrito o mirarlo en el cliente.
- **Nombres de hechizos y objetos en las macros:** comprobados hoy en Wowhead Forever `nether.wowhead.com/forever/tooltip/spell/<id>?locale=11` (es-MX). En un cliente en español **la macro tiene que llevar el nombre en español** [NORG 2:06]; en cliente inglés, el inglés.
- **SIN CONFIRMAR EN FOREVER** = solo visto en Classic Era/retail o en una sola fuente sin prueba.

## Método (para repetirlo)
- **Búsqueda YouTube** (Nexlev `youtube_search`) de «WoW Forever ajustes / settings / macros / macros español» → 60 resultados; elegidos 22.
- **Transcripciones:** Nexlev `get_video_transcript` / `get_bulk_video_transcripts` (8 videos leídos completos: Bellular ajustes y bindeos, Kunen bindeos y «primer cambio», DonPipeloTV, Xaryu foco, NorgannonHH, xenulias). OJO: Nexlev devuelve los videos en español **traducidos al inglés**; para los nombres del menú en español se bajaron los subtítulos originales con `yt-dlp --write-auto-subs --sub-langs "es.*" --skip-download` (DonPipeloTV, Twinz3n).
- **Texto exacto de macros:** descripciones de los videos con `yt-dlp --print description` (NorgannonHH, La Taberna del Gamer, Kunen, Lahmia, Cras WarSages, ZybakTV).
- **Nombres es-MX de hechizos/objetos:** tooltips de Wowhead Forever (`locale=11`) — tabla al final.
- **Chat/grupos:** foros de Blizzard US/EU de Forever + hotfixes oficiales + guías.

## Fuentes (claves usadas en las fichas)
- **[OFI-HF]** Blizzard, «WoW: Forever Hotfixes» (5 → **25-nov**), leída hoy: https://worldofwarcraft.blizzard.com/en-gb/news/24315281/ — confirma que existen en Forever el **Cooldown Manager** (entradas 6, 9, 10 y 16-nov), la herramienta **Looking For Group** (20-nov: «Resolved an issue that caused some players to see fewer groups than intended when looking for a group.») y un fallo de **barras de acción que se reiniciaban con los Talentos secundarios** (13-nov). No hay ningún hotfix sobre macros, cámara, chat ni tecla de interacción.
- **[METHOD]** method.gg, «WoW Forever UI: Is It The Same As Retail? Key Options Explained» (30-sep-2026): https://www.method.gg/wow-forever/understanding-wow-forevers-ui — ubicaciones de menú (ver fichas); dice que hay **barra de búsqueda de opciones arriba a la derecha**, **Gestor de equipo** en el panel del personaje, Profesiones en **K** y Talentos de legado en **Y**, y que el mouseover es «nuevo para jugadores de Classic».
- **[RB]** RankedBoost, «WoW Forever Macros» (25-sep, act. **19-nov-2026**): https://rankedboost.com/world-of-warcraft/forever/macros/ — lista de comandos y condicionales, tope de **255 caracteres**, arreglo de `/castsequence` que se atasca.
- **YouTube (transcripción o descripción leída; fecha = día de subida; vistas al 30-nov):**
  - **[BEL]** Bellular Warcraft, «Every Setting You Should Change in WoW Forever» (**13-nov**, 796 k) — https://www.youtube.com/watch?v=D7LQdqi8JEU — capítulos: 0:35 interacción y cámara · 2:29 misiones ocultas y marcos de grupo · 4:50 barras · 5:08 mouseover y mantener pulsado · 8:30 ping · 9:16 gestor y temporizador · 11:26 placas · 12:55 audio · 13:21 idioma. Descripción: `/console cameraDistanceMaxZoomFactor 4`.
  - **[BEL-KB]** Bellular Warcraft, «Give Me 17 Mins, I'll Perfect Your WoW Forever Keybinds» (~23-nov, 260 k) — https://www.youtube.com/watch?v=el3TGIbn2Oo
  - **[DPT]** DonPipeloTV, «Mejora tu interfaz de WoW Forever con estos ajustes clave» (~9-nov, 11,6 k, **español, cliente es-MX**; trae **anuncio de Overgear** 0:31-1:33) — https://www.youtube.com/watch?v=nP7ZKNTAorQ
  - **[KUN-1]** Kunen, «The FIRST thing you need to change in WoW Forever (no addons)» (~9-nov, 16,6 k; Kunen es de España → cliente es-ES) — https://www.youtube.com/watch?v=0gYPk_wFPzk
  - **[KUN-BIND]** Kunen, «Guía de BINDEOS para WoW Forever: de 4 botones a 12…» (~2-nov, 21,5 k) — https://www.youtube.com/watch?v=eczTHkHNMag
  - **[KUN-PRI]** Kunen, «Guía básica de PRIEST para WoW Forever…» (**27-oct**, 42 k) — https://www.youtube.com/watch?v=TXA7yNm9jpw · **[KUN-DRU]** «…DRUIDA… la macro de 3 en 1» (**28-oct**) https://www.youtube.com/watch?v=0IeErqty910 · **[KUN-HUN]** «…HUNTER…» (**25-oct**) https://www.youtube.com/watch?v=pjTBIrhZKsw · **[KUN-ROG]** «…ROGUE…» (**25-oct**) https://www.youtube.com/watch?v=7Up3VW8cP_E · **[KUN-WAR]** «…WARRIOR…» (**3-nov**) https://www.youtube.com/watch?v=SdKGUDQkqyY · **[KUN-7]** «La MACRO de healer que hace 7 COSAS» (**21-nov**) https://www.youtube.com/watch?v=O4Ab0g7cK5g — (las de octubre son de la **beta**).
  - **[NORG]** NorgannonHH, «Los únicos macros que realmente usas en WoW Forever» (**23-nov**, 8,9 k, **español, Argentina**) — https://www.youtube.com/watch?v=yEed_40hISE — capítulos: 0:51 stopcasting · 2:15 mouseover · 3:37 foco · 4:23 buscar objetivo · 5:25 pociones · 6:06 ataque/varita · 6:58 no cancelar canalización · 7:27 abalorios.
  - **[XAR]** Xaryu, «You're Playing WoW Forever Without Focus Target..?» (~21-nov, 183 k; **lleva cámara del streamer**) — https://www.youtube.com/watch?v=wT5_HHreR-s
  - **[XEN]** xenulias, «LA MEJOR CONFIGURACIÓN de WoW Forever para MÁXIMO RENDIMIENTO» (**3-nov**, 97,6 k, español) — https://www.youtube.com/watch?v=hLvKcw_ZTMA — capítulos 0:00 general · 13:38 imprescindibles · 15:38 comandos. Descripción con los 5 comandos `/console`.
  - **[TAB-HUN]** La Taberna del Gamer, «CAZADOR en WoW Forever… 8 macros en español» (**19-nov**) — https://www.youtube.com/watch?v=Gu6EbS9WYpw · **[TAB-MAG]** «MAGO DE ESCARCHA en WoW Forever… 8 macros en español» (**17-nov**) — https://www.youtube.com/watch?v=mbE1MgbqVOo («nombres del cliente en español», con el hotfix del 13-nov).
  - **[LAHM]** Lahmia · Tank en WoW Forever, «Macros del Warrior en WoW Forever: /startattack…» (~oct, 3,3 k, español) — https://www.youtube.com/watch?v=kIn3CXXb4fA
  - **[CRAS]** Cras WarSages, «MACROS para CAZADOR en WoW Forever» (**26-nov**, español de España) — https://www.youtube.com/watch?v=uhygRk2VYSY
  - **[TWZ]** Twinz3n, «GUIA FACIL DE MACROS Y BINDEOS PARA WOW FOREVER» (~16-nov, español, Argentina) — https://www.youtube.com/watch?v=8dP_JQsc7F8 — muestra `/castsequence` funcionando 7:16-8:49.
  - **[ZYB]** ZybakTV, «WoW Forever - The BEST MACRO for leveling!» (**23-nov**, 48 s) — https://www.youtube.com/watch?v=o-0L2pwrZXg
  - **[RAMP-H]** RampageWoW, «15 Hunter Macros I Actually Use While Levelling in WoW Forever» (**27-nov**, 23,5 k) — https://www.youtube.com/watch?v=vVC5Uj_HErA
  - Otras vistas solo por título/descripción: Drygos «WoW Forever UI Settings Guide» (**9-nov**, 66 k) https://www.youtube.com/watch?v=js-5FrAx1g0 · Zaki Shen (descripción: `/console cameraDistanceMaxZoomFactor 3.4`) https://www.youtube.com/watch?v=oPN3U7u_mjE · Loru Gaming macros (28-oct, 93 k) https://www.youtube.com/watch?v=f0UwUpYNDMU · Cynara «Warrior Macros» (28-oct, 115 k) https://www.youtube.com/watch?v=tfx4z4NNS2I.
  - **No encontrados:** SrHype «5 Ajustes…» y Mike Mickey «ANTES de jugar WoW Forever, CAMBIA ESTOS 9 AJUSTES» no salen en la búsqueda de YouTube (3 consultas). Usados en su lugar DonPipeloTV, xenulias y Kunen.
- **Foros y prensa sobre el chat:** [F-CHAT] «What's Going On With the Chat Channels in WoW Forever?» (Irish, **6-nov**) https://us.forums.blizzard.com/en/wow/t/whats-going-on-with-the-chat-channels-in-wow-forever/2404086 · [F-GLOBAL] «Remove chat layers and add back Global Channels into the game» (**13-nov**) https://us.forums.blizzard.com/en/wow/t/remove-chat-layers-and-add-back-global-channels-into-the-game/2414929 · [HBW] Half Baked Warcraft, guild chat y susurros entre capas (**16-nov**) https://halfbakedwarcraft.com/news/wow-forever-guild-chat-whispers-missing-across-layers/ · [GF] guildsforever.com, «Does WoW Forever Have a Group Finder?» https://guildsforever.com/guides/does-wow-forever-have-a-group-finder · [TFG] theforeverguides.com, «Group Finder» (revisada 21-nov) https://theforeverguides.com/dungeons/group-finder/

---

## AVISO PARA EL GUION
- **Patrocinador (Overgear):** siempre «WoW Forever», nunca «Classic» (Xaryu, Bellular y Kunen dicen «Classic» para comparar: no copiarlo; decir «el WoW original de 2004» si hace falta). Nada contra comprar oro ni servicios. **Nada de «mejor clase»** ni tier lists: OJO, Bellular-KB habla de «S tier / A tier keybinds» (5:08) — no usar esa palabra; decir «teclas de primera / de segunda». Nada de «sáltate el grind». Nada de Heroico/Mítico/M+/arenas (Kunen menciona arenas en sus videos: no repetir).
- **Macros legales = un pulsado, una acción del juego.** Todas las de este documento son de las que Blizzard permite (condicionales, `/castsequence` avanza **solo** con cada pulsación). No hay nada de bots, ni addons de automatización, ni cambio de capa. La macro de «buscar raro» (#7) no busca sola: marca y señala **cuando tú la pulsas**.
- **Cambio de capa:** Kunen enseña a aceptar el mensaje azul para unirte a la capa de tu grupo [KUN-1 1:02]. Es una función normal del juego, pero el canal no toca capas: **no lo numeramos** (reserva R10, solo si sobra tiempo y dicho como «para jugar con tu grupo»).
- **Addons:** Lahmia dice que en Forever «WeakAuras está capado y el Combat Log, cerrado» [LAHM, descripción]. Por eso el video es **100 % sin addons** (todo lo de abajo viene en el juego). No prometer addons.
- **Truco general para el intro (no numerado):** el menú de Opciones tiene **buscador arriba a la derecha** [METHOD]. Como los nombres en español cambian entre es-MX y es-ES, la voz puede decir «escribe "cámara" en el buscador» en cada ajuste.
- **No citar fuentes en la voz.** Las anécdotas: «un jugador cuenta que…», «un creador lo probó y…».

---

## CANDIDATOS (40)
Formato: **Tipo** (AJUSTE / MACRO) · ★ = secreto de verdad (el jugador normal no lo sabe) · Ruta · Qué hace y por qué ayuda en el 30-45 / mazmorra / banda · Texto exacto (macros) · Fuente de que funciona en Forever · VISUAL.

### C01 — AJUSTE — Apaga la voz de «no tengo suficiente maná» (Sonidos de error)
- **Ruta:** Opciones → Audio → Diálogo → **Sonidos de error** (quitar la palomita) — es-MX (DPT 4:10). EN: «Error Speech».
- **Qué hace:** el personaje deja de repetir «No tengo suficiente maná / ira», «Está fuera de alcance»… Al spamear botones en mazmorra lo oyes cientos de veces.
- **Dato:** DonPipeloTV: «si no te va a tener fastidiado hasta nivel 60, y en nivel 60 mucho peor» [DPT 4:10]. Bellular: «a bit of a nuisance, especially if you're a big button spammer» [BEL 13:15]. Kunen lo pone en su guía de brujo, capítulo «Quita los mensajes de error» [KUN-BRU 13:30, https://www.youtube.com/watch?v=-wFoqNarRQs].
- **Fuente Forever:** CLIENTE-FOREVER [DPT 4:10] [BEL 13:15].
- **VISUAL:** DPT nP7ZKNTAorQ 4:10 (menú en español) · BEL D7LQdqi8JEU 13:15. Recreación barata: el texto rojo «No tengo suficiente maná» repetido en pantalla.

### C02 — MACRO — La varita / el Disparo automático que NO se apaga al volver a pulsar (`!`)
- **Clases:** sacerdote, mago, brujo (varita); cazador (Disparo automático).
- **Texto:** 
  ```
  #showtooltip
  /cast !Disparar
  ```
  Cazador: `/cast !Disparo automático` [KUN-HUN, descripción: «en español: /cast !Disparo automático»] [TAB-MAG macro 7 «Varita que no se apaga»].
- **Qué hace:** sin el `!`, pulsar dos veces la varita la **apaga**; con `!` solo la enciende. Al spamear en mazmorra o con ping alto («si somos de Latinoamérica y tenemos un poco de ping» [NORG 6:58]) ya no cortas tu propio daño.
- **Fuente Forever:** CLIENTE-FOREVER [NORG 6:06; descripción: `#showtooltip Disparar` / `/cast !Disparar` / `/petattack [harm,nodead]`] [TAB-MAG 10:40]. Nombres es-MX: Disparar (5019), Disparo automático (75) [Wowhead Forever].
- **VISUAL:** NORG yEed_40hISE 6:06-6:58 · TAB-MAG mbE1MgbqVOo 10:40.

### C03 — AJUSTE — Texto de estado en «Ambos» + números en los tiempos de reutilización
- **Ruta:** Opciones → Interfaz → **Texto de estado → Ambos** (es-MX DPT 3:39). Opciones → Barras de acción → **Mostrar números para tiempos de reutilización** (es-MX DPT 5:12; Kunen: «última opción» de Barras de acción [KUN-1 5:07]).
- **Qué hace:** ves vida/maná en número y en %; la barra del enemigo con % (útil para Ejecutar del guerrero [BEL 2:26]); cada botón muestra los segundos que faltan.
- **Dato:** method.gg: en Forever el texto de vida/maná viene **oculto por defecto** [METHOD]. DonPipeloTV: «dices "100 % de vida", pero te meten 20 de daño y te tumban» [DPT 3:39].
- **Fuente Forever:** CLIENTE-FOREVER [DPT 3:39, 5:12] [KUN-1 4:05] [BEL 2:26].
- **VISUAL:** DPT 3:39 y 5:12 (Ira sangrienta contando 58, 57, 56) · KUN-1 0gYPk_wFPzk 4:05.

### C04 — MACRO — Pociones por prioridad en un solo botón
- **Clases:** todas.
- **Texto (versión segura, solo pociones = comparten reutilización, así un pulsado usa una):**
  ```
  #showtooltip
  /use Poción de sanación superior
  /use Poción de sanación
  ```
  Versión de Norgannon (con piedra de salud primero): `/use Piedra de salud superior` / `/use Poción de sanación excelente` / `/use Poción de sanación superior` [NORG, descripción].
- **Qué hace:** usa la mejor que tengas; cuando se acaba una, el mismo botón pasa a la siguiente. Del 30 al 45 cambias de poción varias veces sin tocar la barra.
- **Fuente Forever:** CLIENTE-FOREVER [NORG 5:25]; [RB] (macro «Healthstone and healing potion»). Nombres es-MX: Poción de sanación (929), Poción de sanación superior (1710), Poción de sanación excelente (3928), Piedra de salud (5509), Piedra de salud superior (5510) [Wowhead Forever].
- **AVISO:** la piedra de salud y las pociones tienen reutilizaciones distintas: con la versión de Norgannon **comprobar en el cliente** si un pulsado gasta las dos a la vez; si es así, usar la versión segura (regla «un pulsado = una acción»).
- **VISUAL:** NORG 5:25-6:06.

### C05 — AJUSTE ★ — «Alt» sobre una ranura del personaje: te enseña lo que tienes en las bolsas para esa ranura
- **Ruta:** no es un menú: abre el personaje (C) y mantén **Alt** con el ratón sobre una ranura (guantes, anillo…). Si en las bolsas hay piezas para esa ranura se despliegan al lado; **Alt + clic** la equipa [KUN-1 9:19-9:51].
- **Por qué:** del 30 al 45 llenas las bolsas de verdes; esto te dice en un segundo si traes algo mejor sin abrir cinco bolsas. Kunen: «especialmente cuando tienes un montón de basura en la bolsa».
- **Fuente Forever:** CLIENTE-FOREVER [KUN-1 9:19].
- **VISUAL:** KUN-1 0gYPk_wFPzk 9:19-9:51 (se quita los guantes y los encuentra con Alt).

### C06 — MACRO — Venda a ti mismo sin soltar al enemigo
- **Clases:** todas (sobre todo guerrero y pícaro sin curas).
- **Texto:** `/use [@player] Venda de lino gruesa` [LAHM, descripción: `/use [@player] Heavy Linen Bandage`]; del 30 al 45 cambia a **Venda de seda** (6450) [Wowhead Forever].
- **Qué hace:** te vendas sin perder el objetivo (si no, la venda va a quien tengas marcado).
- **Fuente Forever:** CLIENTE-FOREVER [LAHM 0:00-6:59] (video de octubre: **beta**). 
- **VISUAL:** LAHM kIn3CXXb4fA 0:00-6:59.

### C07 — AJUSTE — Barras 2 a 5 encendidas + el sistema de 12 teclas × Mayús/Ctrl/Alt (y la montura en Mayús+Espacio)
- **Ruta:** Opciones → Barras de acción → activar 2, 3, 4 y 5 (es-MX DPT 5:05). Teclas: Opciones → **Atajos de teclado** (Kunen: «Atajos… Movimiento»).
- **Qué hace:** 12 teclas cómodas (1-4, Q, E, R, F, Z, X, C, V) y la misma tecla con Mayús, Ctrl y Alt = **48 botones** sin estirar la mano [BEL-KB 3:05-4:38]. Bellular: «la montura en Mayús+Espacio, mi mejor consejo desde hace 16-17 años» [BEL-KB 12:26].
- **Dato Forever:** Bellular: Forever salió con **un solo cambio de teclas respecto al juego original: A y D ahora desplazan de lado** en vez de girar [BEL-KB 0:32]. Kunen: con un ratón de 2-3 botones laterales configurados como Mayús/Ctrl/Alt, 4 teclas se vuelven 12 [KUN-BIND 7:15-7:46].
- **AVISO:** Bellular dice que los botones del ratón con el bindeo por defecto **no funcionan con el lanzamiento sobre el ratón** [BEL-KB 15:32]: reasignarlos en el software del ratón.
- **Fuente Forever:** CLIENTE-FOREVER [BEL-KB] [DPT 5:05] [KUN-BIND].
- **VISUAL:** DPT 5:05 · BEL-KB el3TGIbn2Oo 3:05-4:38 y 12:26.

### C08 — MACRO — Grito de batalla que no gasta ira si ya lo tienes
- **Clases:** guerrero (adaptable a cualquier mejora: Intelecto Arcano, Marca de lo Salvaje…).
- **Texto:** `/cast [nobuff:Grito de batalla] Grito de batalla` [LAHM, descripción: `/cast [nobuff:Battle Shout] Battle Shout`]. es-MX: Grito de batalla (6673) [Wowhead Forever].
- **Qué hace:** si ya tienes el grito puesto, el botón no hace nada → no tiras ira a la basura en la rotación.
- **Fuente Forever:** CLIENTE-FOREVER [LAHM] (beta, octubre). Condicional `[nobuff]` no está en la lista de [RB]: **comprobar en el cliente** antes de grabar.
- **VISUAL:** LAHM kIn3CXXb4fA 0:00-6:59.

### C09 — AJUSTE — Cámara: «Nunca ajustar» (el giro en L)
- **Ruta:** Opciones → Controles → **Estilo de seguimiento de cámara → Nunca ajustar la cámara** (es-MX DPT 2:56). method.gg: viene en «Siempre» por defecto [METHOD].
- **Qué hace:** la cámara deja de regresarse sola detrás del personaje: puedes correr mirando de lado/atrás (el «giro en L» de Kunen) y ver qué te persigue.
- **Dato:** Kunen: «para todos, es obligatorio… sin esto no puedes hacer la L» [KUN-1 2:34]. Bellular: el ajuste automático «se ve y se siente horrible» [BEL 1:44].
- **Fuente Forever:** CLIENTE-FOREVER [KUN-1 2:34] [BEL 1:44] [DPT 2:56].
- **VISUAL:** DPT 2:56 · KUN-1 2:34 · BEL 1:44 (corre viendo al personaje de lado).

### C10 — MACRO — Mascota del cazador: Revivir / Llamar / Aliviar en un botón
- **Clases:** cazador (desde el 12).
- **Texto:** `/cast [mod:shift] Revivir mascota; [nopet] Llamar a mascota; Aliviar mascota` [TAB-HUN, macro 4, «nombres del cliente en español»]. es-MX comprobados: Revivir mascota (982), Llamar a mascota (883), Aliviar mascota (136) [Wowhead Forever].
- **Qué hace:** si la mascota está viva → la curas; si no está → la llamas; con Mayús → la revives. Tres botones en uno.
- **Fuente Forever:** [TAB-HUN 9:24] (19-nov); RampageWoW tiene la misma idea «Call / Mend / Revive / Dismiss Pet» [RAMP-H 5:26].
- **VISUAL:** TAB-HUN Gu6EbS9WYpw 9:24-9:41 · RAMP-H vVC5Uj_HErA 5:26.

### C11 — AJUSTE — Placas de nombre: aviso de aggro + apilar + color de clase
- **Ruta:** Opciones → **Placas de nombre** (sección propia en Forever; antes estaba en Interfaz [METHOD]). Dentro: **visualización del agro** (color de la barra de vida o «destello»), estilo **Apilar**, **color de clase** (es-MX DPT 9:49-11:23).
- **Qué hace:** la barra del bicho se pone roja cuando TE está pegando a ti → si no eres el tanque, paras. Apilar evita que las placas se encimen en un pull grande.
- **Dato:** Bellular: el aviso de aggro «viene apagado por defecto» [BEL 11:26]. DPT: «si no eres tanque, que nunca esté en rojo; si eres tanque, que siempre lo esté» [DPT 10:51].
- **Fuente Forever:** CLIENTE-FOREVER [BEL 11:26] [DPT 9:49].
- **VISUAL:** DPT 9:49-11:23 · BEL 11:26.

### C12 — MACRO — `/castsequence`: Nova de Escarcha y luego Lanza de hielo con la misma tecla
- **Clases:** mago (el patrón sirve para cualquier «A y luego B»).
- **Texto:** 
  ```
  /stopcasting
  /castsequence reset=6/target Nova de Escarcha, Lanza de hielo
  ```
  [TAB-MAG macro 4, «desde el 27»].
- **Qué hace:** primer pulsado congela, segundo remata. Avanza **solo cuando tú pulsas y el hechizo sale**; si falla o lo interrumpen, se queda en el mismo paso; `reset=` la regresa al inicio [RB, «Castsequence troubleshooting»].
- **¿Existe en Forever?** Sí: Twinz3n la escribe y la prueba en el cliente (Cólera → Toque de sanación) [TWZ 7:16-8:49]; [RB] la documenta para Forever.
- **Nombres es-MX:** Nova de Escarcha (122) [Wowhead Forever]; «Lanza de hielo» según [TAB-MAG] (id no comprobado en Wowhead: la búsqueda devolvió 403).
- **VISUAL:** TWZ 8dP_JQsc7F8 7:16-8:49 (escribe la macro en español) · TAB-MAG 9:24.

### C13 — AJUSTE ★ — Marcos de grupo «estilo banda» + barras de poder: ves el maná del sanador
- **Ruta:** Esc → **Modo de edición** → Marcos de grupo → usar estilo de banda. Luego Opciones → Interfaz → Marcos de banda → **Mostrar barras de poder**, **Mostrar colores de clase** y, al final, texto en **porcentaje** [KUN-1 4:36] [BEL 3:30] (es-MX SIN CONFIRMAR salvo «Mostrar color de clase», DPT 4:42).
- **Qué hace:** con los marcos de grupo normales, «mostrar barras de poder» **no hace nada**; solo funciona con el estilo de banda [BEL 3:30]. Así el tanque ve si el sanador se quedó sin maná antes de jalar el siguiente grupo.
- **Dato:** es el gancho de la descripción de Bellular: «¿tu tanque puede ver cuánto maná le queda al sanador? WoW Forever lo esconde detrás de un ajuste de los marcos de grupo» [BEL, descripción].
- **Fuente Forever:** CLIENTE-FOREVER [BEL 3:30] [KUN-1 4:36].
- **VISUAL:** BEL D7LQdqi8JEU 3:30-4:33 · KUN-1 4:36.

### C14 — MACRO — El hechizo que se busca objetivo solo (y no le pega a tu amigo)
- **Clases:** todas (ejemplo de mago).
- **Texto:**
  ```
  /cleartarget [dead][help]
  /targetenemy [noexists]
  /cast [harm] Descarga de Escarcha
  ```
  [TAB-MAG macro 3]. Variante melé/caza de [RB]: `/targetenemy [noharm][dead]` / `/startattack` / `/cast [@target,harm,nodead] HECHIZO`.
- **Qué hace:** si tu objetivo murió o es un aliado, lo suelta y agarra al enemigo más cercano; luego lanza. Al limpiar un campamento del 30-45 no pierdes tiempo tabulando.
- **AVISO:** [RB]: no ponerla en barras de cura (cambia un aliado por un enemigo).
- **Fuente Forever:** [TAB-MAG 8:54]; [RB].
- **VISUAL:** TAB-MAG mbE1MgbqVOo 8:54.

### C15 — AJUSTE — Objetivo del objetivo (viene apagado)
- **Ruta:** Opciones → Combate → **Objetivo del objetivo** [METHOD: «Off by default»] (es-MX SIN CONFIRMAR).
- **Qué hace:** junto al marco del enemigo sale a quién le está pegando. En mazmorra sabes al instante si el bicho dejó al tanque y va por ti o por el sanador.
- **Dato:** Bellular: «vital para cualquier contenido… debería venir encendido» [BEL 5:55].
- **Fuente Forever:** GUÍA [METHOD] + CLIENTE-FOREVER [BEL 5:55].
- **VISUAL:** BEL 5:55.

### C16 — MACRO — Actitud + habilidad en un botón (guerrero) y cambiar a escudo en combate
- **Clases:** guerrero (paladín: sello + habilidad, según [NORG 8:13]).
- **Texto 1:** 
  ```
  /startattack
  /cast [stance:1] Abrumar; Actitud de batalla
  ```
  Texto 2 (escudo de pánico):
  ```
  /cast Actitud defensiva
  /stopcasting
  /equipslot 16 NOMBRE DEL ARMA DE UNA MANO
  /equipslot 17 NOMBRE DEL ESCUDO
  ```
  [LAHM, descripción, en inglés: Overpower / Battle Stance / Defensive Stance]. es-MX: Abrumar (7384), Actitud de batalla (2457), Actitud defensiva (71) [Wowhead Forever].
- **Qué hace:** si no estás en la actitud correcta, el primer pulsado te cambia y el segundo lanza. El 2 te pone escudo cuando la cosa se pone fea en una mazmorra del 30-45.
- **Fuente Forever:** [LAHM]; Kunen tiene capítulos «Las actitudes» y «Cambia de arma en combate» [KUN-WAR 16:55, 18:51]; [RB] (macro «Weapon swap»).
- **VISUAL:** KUN-WAR SdKGUDQkqyY 16:55-22:54 · LAHM 0:00-6:59.

### C17 — AJUSTE ★ — Temporizador de golpes y medidor de daño YA vienen en el juego
- **Ruta:** Opciones → **Opciones avanzadas** → **Activar temporizador de golpes** (es-MX DPT 7:48) y **medidor de daño** (DPT 9:00; method.gg lo pone en Controles: buscarlo con el buscador). Después, **Modo de edición** para achicarlo y ponerlo «solo en combate» [BEL 10:28].
- **Qué hace:** una barra te dice cuándo cae tu próximo golpe automático (guerrero: cuándo llega la ira; cazador: cuándo moverte sin cortar el disparo); el medidor dice cuánto daño/cura haces. Sin addons.
- **Dato:** Sardaco, «Guía de IU y ajustes | Wow Forever» (~sep-oct, **beta**, 67 k; https://www.youtube.com/watch?v=m7z33nLnGrI ~4:11): muchos de los addons que usaba (temporizador de golpes, medidor de daño, placas de amenaza) «ya vienen de serie». method.gg lo describe como «función nueva integrada» [METHOD].
- **Fuente Forever:** CLIENTE-FOREVER [DPT 7:48] [BEL 10:28] [KUN-1 6:08].
- **VISUAL:** DPT 7:48-9:19 (pega, corre, pega) · BEL 10:28.

### C18 — MACRO — `/stopcasting`: corta lo que estés lanzando y tira el hechizo de emergencia
- **Clases:** todas las que lanzan (brujo Miedo, mago Contrahechizo/Nova, sacerdote…).
- **Texto:**
  ```
  #showtooltip
  /stopcasting
  /cast Miedo
  ```
  [NORG, descripción, con NombreDeLaHabilidad]; [TAB-MAG macro 2: `/stopcasting` / `/cast Nova de Escarcha`]. es-MX: Miedo (5782), Contrahechizo (2139) [Wowhead Forever].
- **Qué hace:** no tienes que moverte para cortar tu Descarga de sombras: el mismo botón la corta y lanza el Miedo. Norgannon lo muestra contra un Moco corrupto [NORG 0:51-1:35].
- **Fuente Forever:** CLIENTE-FOREVER [NORG 0:51].
- **VISUAL:** NORG yEed_40hISE 0:51-2:06.

### C19 — AJUSTE — Gestor de reutilizaciones (Cooldown Manager): tus botones importantes junto al personaje
- **Ruta:** Opciones → **Opciones avanzadas** → Gestor de reutilizaciones / «administrador de habilidades» (es-MX DPT 7:20, dicho en voz) → luego **Modo de edición** para moverlo [KUN-1 5:37].
- **Qué hace:** muestra en el centro de la pantalla los tiempos de tus habilidades clave (y de los efectos, p. ej. los DoT del brujo) [BEL 9:47]. Kunen lo usa para no decir «me morí y tenía la burbuja» [KUN-1 6:08].
- **Fuente Forever:** **OFICIAL** — Blizzard lo ajustó en hotfixes del 6, 9, 10 y 16-nov (Sellos, Lacerar, Arma vorágine, Golpes temerarios…) [OFI-HF].
- **VISUAL:** DPT 7:20 · KUN-1 5:37 · BEL 9:47.

### C20 — MACRO ★ — Tortura mental que no se corta a sí misma (`[nochanneling]`)
- **Clases:** sacerdote (sirve para cualquier canalización: Drenar vida, Ventisca…).
- **Texto:** `/cast [nochanneling:Tortura mental] Tortura mental` [KUN-PRI, descripción: `/cast [nochanneling:Mind Flay] Mind Flay`]. Genérica de Norgannon: `#showtooltip` / `/cast [nochanneling] NombreDeLaHabilidad` [NORG]. es-MX: Tortura mental (15407) [Wowhead Forever].
- **Qué hace:** si spameas el botón mientras canalizas, **no** reinicia la canalización ni pierdes ticks. Solo se corta si te mueves o lanzas otra cosa [NORG 6:58-7:14].
- **Fuente Forever:** CLIENTE-FOREVER [NORG 6:58] [KUN-PRI 19:44 (beta, 27-oct)] [KUN-7 7:52 (21-nov)].
- **VISUAL:** KUN-PRI TXA7yNm9jpw 19:44 · NORG 6:58.

### C21 — AJUSTE ★ — Modelos clásicos o nuevos + campo de visión
- **Ruta:** Opciones → Gráficos → **Modelos de personaje** (original de 2004 o actualizados) y **Campo de visión** de la cámara [XEN 3:39-4:09] (es-MX SIN CONFIRMAR).
- **Qué hace:** la pregunta que te hizo el juego al instalar se puede cambiar cuando quieras (mucha gente cree que es para siempre). Campo de visión al máximo = ves más de lo que hay a tu alrededor [XEN 4:09].
- **Fuente Forever:** CLIENTE-FOREVER [XEN 3:39] (3-nov, día antes del lanzamiento: cliente de lanzamiento).
- **VISUAL:** XEN hLvKcw_ZTMA 3:39-4:39. Mostrar el mismo personaje con los dos modelos (captura propia o recreación).

### C22 — MACRO ★ — `[@cursor]`: la Bengala (y las áreas) caen donde está el ratón, sin círculo
- **Clases:** cazador (Bengala); patrón para áreas de suelo (Ventisca, Salva, Lluvia de Fuego, Fogonazo).
- **Texto:** `/cast [@cursor] Bengala` [CRAS, descripción]. es-MX: Bengala (1543), Ventisca (10), Salva (1510), Lluvia de Fuego (5740), Fogonazo (2120) [Wowhead Forever].
- **Qué hace:** sale al instante donde apuntas, sin el paso de «poner el círculo y hacer clic».
- **Fuente Forever:** [CRAS] (26-nov, macro escrita para Forever en español). **Para Ventisca/Salva/Lluvia/Fogonazo: SIN CONFIRMAR EN FOREVER** (no la vi probada; decir solo Bengala o probarlo).
- **VISUAL:** CRAS uhygRk2VYSY (minuto sin anotar: buscarlo) — si no se ve, recreación con captura del círculo de suelo.

### C23 — AJUSTE ★ — Más distancia de cámara con un comando de consola
- **Ruta:** Opciones → Controles → **Distancia máxima de la cámara** al tope; y en el chat: `/console cameraDistanceMaxZoomFactor 2.6` [XEN, descripción].
- **Qué hace:** alejas la cámara más de lo que deja el menú → ves la patrulla antes de que te vea. Bellular: «en Forever, si te rodean los bichos, te matan» [BEL 2:06].
- **Dato:** xenulias: el menú llega a **2** y el comando a **2.6** [XEN 15:59-16:31]. **Discrepancia:** Bellular pone `4` [BEL, descripción] y Zaki Shen `3.4` [descripción]. Probable que el cliente lo limite (en retail el tope es 2.6 — de memoria, SIN CONFIRMAR). **Decir 2.6** (el que se ve funcionar) y no prometer más.
- **Fuente Forever:** CLIENTE-FOREVER [XEN 15:59].
- **VISUAL:** XEN hLvKcw_ZTMA 15:59-16:31 (escribe el comando y la cámara se aleja) · BEL 2:06.

### C24 — MACRO ★ — Buscar un bicho (o un raro) por nombre: lo selecciona, le pone calavera y lo señala
- **Clases:** todas.
- **Texto (ZybakTV):**
  ```
  /cleartarget
  /tar NombreDelBicho
  /cleartarget [dead]
  /tm [exists,nodead] !8
  /ping [@target,exists,nodead] Ping
  /startattack
  ```
  [ZYB, descripción]. Variante corta de Norgannon: `/target NombreDelObjetivo` / `/ping [@target] attack` / `/cast NombreDeLaHabilidad` [NORG]. Variante exacta de mago: `/targetexact Nombre del bicho` / `/cast Explosión de Fuego` [TAB-MAG macro 8].
- **Qué hace:** en zonas llenas de jugadores, un pulsado selecciona el bicho de misión o el raro aunque esté detrás de ti; `!8` le pone la **calavera** (sin quitarla si ya la tiene) y el `/ping` lo señala al grupo. Norgannon: «no hace falta estar en el radio del tabulador ni mirándolo» [NORG 4:39-5:11].
- **Legal:** solo actúa cuando tú pulsas (no rastrea ni avisa sola).
- **Fuente Forever:** CLIENTE-FOREVER [NORG 4:23] [ZYB, 23-nov]. `/targetmarker` (=`/tm`) documentado en [RB].
- **VISUAL:** ZYB o-0L2pwrZXg (48 s completos, sin cara) · NORG 4:23-5:11 · TAB-MAG 10:58.

### C25 — AJUSTE ★ — Tecla de interacción: hablar, saquear, minar y recoger objetos de misión sin clic
- **Ruta:** Opciones → Controles → activar la **tecla de interacción** y asignarla en Atajos de teclado (Bellular sugiere 5, la tilde a la izquierda del 1 o un botón del ratón [BEL-KB 12:57]) (es-MX SIN CONFIRMAR; EN «Interact Key»). Acompañar con **Despojar automáticamente** (Controles; es-MX DPT 1:35).
- **Qué hace:** sirve con PNJ, buzones, vetas, hierbas y objetos de misión. Bellular: «si lo spameas mientras corres hacia un objeto de misión, puede que lo agarres antes que otro jugador» [BEL 1:02] — oro en el megaservidor, donde todos pelean el mismo objeto. «Una de las mayores mejoras de calidad de vida de la última década» [BEL-KB 12:57].
- **AVISO:** un post de foro (retail) dice que la tecla de interacción **interfiere** con el autolanzamiento y algunas macros `@mouseover` cuando hay objetos cerca — SIN CONFIRMAR EN FOREVER.
- **Fuente Forever:** CLIENTE-FOREVER [BEL 0:41-1:22] [BEL-KB 12:57].
- **VISUAL:** BEL D7LQdqi8JEU 0:41-1:22 · BEL-KB 12:57.

### C26 — MACRO ★ — «Pega y cura con el mismo botón» (mouseover 3 en 1)
- **Clases:** sacerdote, druida, paladín, chamán.
- **Texto (sacerdote):**
  ```
  #showtooltip
  /cast [@mouseover,help,nodead] Sanación relámpago
  /cast [@target,help] Sanación relámpago
  /cast [@target,harm] Punición
  ```
  [KUN-PRI, descripción, en inglés: Flash Heal / Smite]. Druida: Rejuvenecimiento + Fuego lunar [KUN-DRU, descripción]. Kunen da las parejas: «Paladín: Sentencia + Destello de Luz · Chamán: Choque de tierra + Ola de sanación» [KUN-PRI]. es-MX comprobados: Sanación relámpago (2061), Punición (585), Rejuvenecimiento (774), Fuego lunar (8921) [Wowhead Forever].
- **Qué hace:** con un enemigo seleccionado → le pegas; con un aliado (o tú) → lo curas; **con el ratón encima del nombre o de la barra de vida de un compañero** → lo curas **sin soltar al enemigo**. Kunen: «Un botón del ratón te hace tres cosas. Cine absoluto» [KUN-BIND 15:29-16:00].
- **Fuente Forever:** CLIENTE-FOREVER [KUN-BIND 13:26-16:34] [KUN-7 0:12-1:12 (21-nov)].
- **VISUAL:** KUN-BIND eczTHkHNMag 15:29-16:00 (cura a «Lococunejalagillo» con el ratón encima) · KUN-DRU 0IeErqty910 13:24.

### C27 — AJUSTE ★ — Idioma preferido = te pone en capas con gente que habla español (y cómo buscar grupo si el chat se siente vacío)
- **Ruta:** Opciones → **Idioma y social** → Social → **Idioma preferido → Español** [KUN-1 0:00-0:32; BEL 13:21] (es-MX SIN CONFIRMAR; Kunen lo dice en es-ES).
- **Qué hace:** «guía en qué capa te ponen» [BEL 13:21]. Kunen lo tenía en **francés sin razón** y lo juntaba con franceses: «no es que haya poca gente, es que hay pocos hispanos en esa zona» [KUN-1 0:32-1:02]. A jugadores de Europa les venía en francés por defecto [BEL 13:21].
- **Respuesta al suscriptor («¿cuál será el chat global para las mazmorras? se siente vacío el chat»):**
  1. En Forever **el chat General va por capa**: si tu capa está vacía, tu General también. Jugadores en los foros: el canal «Mundo» «parece no existir» y «Servicios» solo funciona en capitales [F-CHAT, 6-nov]; un jugador dice que «Mundo» funcionó entre capas «una hora y se fue» [F-CHAT]. Prensa: los canales **LookingForGroup y Comercio también están separados por capa** [HBW, 16-nov]. Hay quejas de que no hay canal global [F-GLOBAL, 13-nov]. **Ninguna respuesta de Blizzard** en esos hilos.
  2. Lo que sí usa todo el mundo: la **herramienta «Buscar grupo» (Looking For Group)** del juego — no te mete en cola automática: publicas tu rol y la mazmorra o miras los grupos publicados, susurras e invitas [GF] [TFG]. Existe en Forever: **OFICIAL**, hotfix del 20-nov la arregla («algunos jugadores veían menos grupos de los previstos») [OFI-HF]. Tiene casilla **«Mostrar todos los rangos de nivel»** y modo de voz por publicación [TFG]. Un jugador del foro dice que el canal «LFG» parece entre servidores [F-CHAT] (sin confirmar).
  3. Con el **idioma preferido en español**, la capa y su General quedan con más hispanohablantes.
  - Nombre del canal en el cliente en español (`/join BuscarGrupo`?): **SIN CONFIRMAR** — no lo encontré; no decir el comando.
- **Fuente Forever:** CLIENTE-FOREVER [KUN-1] [BEL 13:21]; OFICIAL (LFG) [OFI-HF].
- **VISUAL:** KUN-1 0gYPk_wFPzk 0:00-0:32 (menú de idioma) · BEL 13:21. Para la herramienta de grupos: buscar un clip de la ventana «Buscar grupo» en Forever (no encontré minuto: **pendiente**); si no, captura propia o recreación.

### C28 — MACRO — `/assist` al foco: pégale a lo que le pega el tanque
- **Clases:** todos los DPS en mazmorra/banda.
- **Texto:** `/assist [@focus,exists,nodead]` [NORG, descripción]. Uso: pon al tanque de **foco** (ver C30) y este botón te selecciona el bicho que él tiene.
- **Qué hace:** nunca le pegas al bicho equivocado ni rompes una oveja. Norgannon: «permite mantener el daño siempre sobre el objetivo que el tanque está agarrando» [NORG 3:37-4:09]; también sirve en campos de batalla.
- **Fuente Forever:** CLIENTE-FOREVER [NORG 3:37].
- **VISUAL:** NORG yEed_40hISE 3:37-4:23.

### C29 — AJUSTE ★ — Lanzamiento sobre el ratón, lanzamiento al foco y autolanzamiento… sin escribir macros
- **Ruta:** Opciones → **Combate** → **Lanzamiento sobre el ratón** (y su tecla), **Tecla de lanzamiento al foco** (Ctrl/Alt/Mayús) y **Autolanzamiento** en «Automático» [METHOD: «Mouseover cast / self-cast: Options > Combat… new for Classic players»] [XAR 3:35-4:06] [BEL 6:56-7:41] (es-MX SIN CONFIRMAR).
- **Qué hace:** con el lanzamiento sobre el ratón activado, **cualquier** botón de tu barra cae sobre el compañero o el bicho que tengas bajo el ratón. Con la tecla de foco (p. ej. Mayús) cualquier hechizo va a tu foco. Bellular: «una bendición… el brujo pone DoTs en varios bichos sin tabular» [BEL 7:00].
- **AVISO:** Xaryu: si esa combinación (Mayús+1) ya tiene otra cosa asignada, el modificador no gana [XAR 3:35-4:06]. Bellular aconseja no gastar un modificador entero en el foco y usar macro (C30) [BEL 7:41].
- **Fuente Forever:** CLIENTE-FOREVER [XAR] [BEL]; GUÍA [METHOD].
- **VISUAL:** BEL 6:56-8:02 · XAR wT5_HHreR-s 3:35 (con cámara del streamer: recortar).

### C30 — MACRO ★ — El FOCO: un segundo objetivo que el WoW original no tenía
- **Clases:** todas; clave para mago (Polimorfia), brujo (Miedo/Desterrar), cazador (Trampa), pícaro (Porrazo), interrupciones.
- **Texto 1 — poner/quitar foco:** `/focus` (con objetivo lo pone; sin objetivo lo quita) [XAR 1:01-1:32].
- **Texto 2 — oveja al foco sin soltar a tu objetivo:**
  ```
  #showtooltip
  /cast [@focus,harm,nodead][] Polimorfia
  ```
  (Xaryu: `/cast [@focus] Polymorph` [XAR 2:33]). Versión todo-en-uno de [RB] («Crowd control»): `/focus [@focus,noexists][@focus,dead][mod:ctrl] target` / `/cast [@focus,harm,nodead][@target,harm,nodead] HECHIZO`. Mouseover + foco de Norgannon: `/cast [@mouseover,harm,nodead][@focus,harm,nodead][] NombreDeLaHabilidad` [NORG]. es-MX: Polimorfia (118), Contrahechizo (2139) [Wowhead Forever].
- **Qué hace:** pones de foco al bicho que vas a controlar; ves su barra de lanzamiento y cuánto le queda a tu oveja **mientras sigues pegándole a la calavera**. Xaryu: «esto no existía en el Classic Era… fue una gran decisión traerlo a WoW Forever» [XAR 9:13]. En banda: «si te toca oveja en un jefe, lo pones de foco y sabes antes de que se rompa» [XAR 12:21-12:52] — justo para las bandas del 9-dic.
- **Fuente Forever:** CLIENTE-FOREVER [XAR] (183 k vistas, 21-nov); [RB]; [NORG].
- **VISUAL:** XAR wT5_HHreR-s 2:03-2:33 (oveja a la X mientras pega a la calavera) y 5:07-6:39 (misión de escolta) — **lleva cámara del streamer**: recortar o tapar. Alternativa sin cara: Loru Gaming «Focus» 14:18 https://www.youtube.com/watch?v=f0UwUpYNDMU (no revisado a mano).

---

### RESERVAS (por si algo no se puede mostrar)
- **R01 — AJUSTE — Sonido en segundo plano** (Opciones → Audio): oyes la campana del barco o que te atacan con la ventana minimizada [BEL 12:55]. VISUAL BEL 12:55.
- **R02 — AJUSTE — Mantener pulsado para lanzar** (Opciones → Combate; EN «Press and Hold Casting»): dejas presionada la tecla y la Descarga de Escarcha sale una tras otra; «podría ahorrarte millones de pulsaciones» [BEL 8:02]. SIN es-MX. **OJO: es una opción del juego, no un bot**, pero suena a «automatización»: si se usa, explicarlo como «el juego repite mientras mantienes el dedo».
- **R03 — AJUSTE — Ping con tecla** (Atajos de teclado → «marcas», es-MX DPT 6:45; botón central del ratón = marca; mantener = rueda «En camino / Atacar / Ayuda / Advertencia») [DPT 6:14-7:16] [BEL 8:30]. Muy visual. (Se puede fundir con C24.)
- **R04 — AJUSTE — Combinar bolsas + Despojar automáticamente** (es-MX DPT 1:35-2:30). Ubicación rara: Kunen lo encuentra en «Sistema → Preset, debajo de Gráficos» [KUN-1 6:42]; method.gg en Controles. Usar el buscador.
- **R05 — AJUSTE — Misiones de nivel bajo + manchas de misión en el mapa:** Opciones → Interfaz → **Mostrar misiones de nivel bajo** [METHOD]; las «manchas» de objetivos en el mapa están, rarísimo, en la sección **Preset**, justo debajo de Gráficos [BEL 12:17-12:38]. Bellular: «ignorarlas es una trampa de novato: cadenas que empiezan bajas y terminan altas» [BEL 2:52].
- **R06 — AJUSTE — Límite de FPS en primer plano** (Gráficos): Kunen: «no quemes tu tarjeta gráfica… ponlo a los Hz de tu monitor» [KUN-1 3:05-3:35]. xenulias: la **Escala de renderizado** tiene un fallo conocido [XEN ~2:00].
- **R07 — AJUSTE — Comandos visuales:** `/console set ResampleAlwaysSharpen 1` (nitidez), `/console groundEffectDensity 256`, `/console groundEffectFade 370`, `/console groundEffectDist 500` (más vegetación); para quitar: poner el número original [XEN 16:31-17:34, descripción].
- **R08 — AJUSTE — Desactivar «Habilitar combate de acciones»** (Combate; es-MX DPT 5:43): si está encendido, selecciona solo lo que tienes enfrente. **Ctrl+Tab = aliado más cercano** (reasignable en Atajos → Objetivos) [KUN-BIND 17:35-18:36].
- **R09 — MACRO — Abalorios con tu habilidad fuerte:** `#showtooltip` / `/use 13` / `/use 14` [NORG 7:27]. **OJO regla «un pulsado = una acción»**: usa dos objetos en un pulsado (legal en el juego, pero choca con la regla del canal): mejor no.
- **R10 — AJUSTE — Unirte a la capa de tu grupo ya:** al invitarte, el mensaje azul sobre el chat → clic → «Aceptar» (si no, tarda ~media hora) [KUN-1 1:02-2:03]. **El canal no toca capas: solo si se dice «para jugar con tu grupo», nunca para farmear.**
- Otras ideas vistas: Gestor de equipo integrado en el panel del personaje (dos conjuntos para la doble especialización) [METHOD] — y el hotfix del 13-nov arregló que **las barras de acción se reiniciaban al aprender los Talentos secundarios** [OFI-HF]; `/cast !Sigilo` del pícaro [KUN-ROG]; mascota de cazador `/petpassive` + `/petfollow` [TAB-HUN macro 3]; `SpellQueueWindow` (**SIN CONFIRMAR EN FOREVER**, no lo incluyo).

---

## PROPUESTA DE ORDEN (30 → 1)
Alterna ajuste/macro (A/M). ★ = secreto de verdad (10). Los primeros puestos son lo conocido pero útil; los últimos, lo que más cambia una mazmorra o banda.

| # | Tipo | Candidato | ★ |
|---|---|---|---|
| **30** | A | C01 Apaga la voz de «no tengo suficiente maná» — **GANCHO** | |
| — | | **PROMO Overgear aquí (tras el primer puesto)** | |
| 29 | M | C02 Varita / Disparo automático con `!` | |
| 28 | A | C03 Texto de estado «Ambos» + números de reutilización | |
| 27 | M | C04 Pociones por prioridad | |
| 26 | A | C05 Alt sobre la ranura del personaje | ★ |
| 25 | A | R03 Ping con tecla (rueda de marcas) | |
| 24 | A | C07 Barras 2-5 + 12 teclas × modificadores + montura en Mayús+Espacio | |
| 23 | M | C08 Grito de batalla sin desperdiciar ira | |
| 22 | A | C09 Cámara «Nunca ajustar» | |
| 21 | M | C10 Mascota: Revivir / Llamar / Aliviar | |
| 20 | A | C11 Placas: aggro + apilar + color de clase | |
| 19 | M | C12 `/castsequence` Nova → Lanza de hielo | |
| 18 | A | C13 Marcos estilo banda: ver el maná del sanador | |
| 17 | M | C14 El hechizo que se busca objetivo solo | |
| 16 | A | C15 Objetivo del objetivo | |
| 15 | M | C16 Actitud + habilidad / escudo en combate | |
| 14 | A | C17 Temporizador de golpes + medidor de daño integrados | |
| 13 | M | C18 `/stopcasting` + hechizo de emergencia | |
| 12 | A | C19 Gestor de reutilizaciones | |
| 11 | M | C20 `[nochanneling]` Tortura mental | ★ |
| 10 | A | C21 Modelos clásicos/nuevos + campo de visión | ★ |
| 9 | M | C22 `[@cursor]` Bengala | |
| 8 | A | C23 `/console cameraDistanceMaxZoomFactor 2.6` | ★ |
| 7 | M | C24 Buscar bicho/raro: calavera + ping | ★ |
| 6 | A | C25 Tecla de interacción | ★ |
| 5 | M | C26 Pega y cura con el mismo botón | ★ |
| 4 | A | C27 Idioma preferido + cómo buscar grupo (respuesta al suscriptor) | ★ |
| 3 | M | C28 `/assist` al foco del tanque | |
| 2 | A | C29 Lanzamiento sobre el ratón / al foco / autolanzamiento | ★ |
| **1** | M | C30 El FOCO (no existía en el WoW original) | ★ |

- **Gancho (#30):** todos han oído «No tengo suficiente maná» mil veces; se arregla en 5 segundos y abre con humor. Alternativa de gancho más fuerte en imagen: **#26 Alt sobre la ranura** (sorpresa inmediata).
- **Promo:** tras el #30 (primer puesto) como pide el encargo. (La memoria del canal dice «entre el 1.º y el 2.º punto, min 4-5»: si el #30 dura poco, moverla tras el #29 para que caiga cerca del minuto 4.)
- **Cierre con las bandas:** #1 enlaza con la Cumbre Hyjal/Onyxia del 9-dic: «el foco es lo que te deja controlar tu bicho en una banda».
- **Ajustes vs macros:** 16 A + 14 M. Si se quiere 18 A, cambiar #23 (Grito, dudoso `[nobuff]`) por R01 Sonido en segundo plano y #21 por R05 Misiones de nivel bajo.

## AVISOS
1. **Nombres de menú en español:** solo los que dice DonPipeloTV (cliente es-MX) están en español con cierta seguridad, y los dice en voz (no los leí en pantalla). Interacción, lanzamiento sobre el ratón, foco, autolanzamiento, objetivo del objetivo, modelos de personaje, campo de visión, idioma preferido y marcos de banda: **es-MX SIN CONFIRMAR**. Antes de grabar, sacar un cuadro del menú de DonPipeloTV (nP7ZKNTAorQ) o del cliente, o que la voz diga «busca "…" en el buscador de opciones».
2. **Distancia de cámara:** tres cifras distintas (2.6 xenulias, 3.4 Zaki Shen, 4 Bellular). Solo el 2.6 se ve funcionar con el número en pantalla. Decir 2.6.
3. **Combinar bolsas / medidor de daño:** las fuentes los ponen en menús distintos (Controles, Opciones avanzadas, «Preset»). No decir la ruta exacta: usar el buscador.
4. **Chat global:** no hay respuesta de Blizzard; todo lo de «chat por capa» son jugadores y prensa (6, 13 y 16-nov). Lo único OFICIAL es que la herramienta «Buscar grupo» existe (hotfix 20-nov). No encontré el nombre del canal en el cliente en español ni el `/join`. No encontré un clip con la ventana «Buscar grupo» en Forever: hace falta captura o recreación.
5. **Ataque automático:** Kunen dice que en Forever «el atacar va a ser automático» al usar una habilidad de melé [KUN-BIND 20:08]; Lahmia dice lo contrario (Golpe mortal con un bicho al lado «no pega» sin `/startattack`) [LAHM]. Por eso `/startattack` no tiene puesto propio; aparece dentro de C16 y C24.
6. **Lanza de hielo:** su id en Wowhead Forever no se pudo comprobar (búsqueda bloqueada, 403); el nombre viene de La Taberna del Gamer. Lo mismo para «Destello de Luz», «Sentencia», «Choque de tierra», «Ola de sanación» (nombres de Kunen sin comprobar).
7. **`[nobuff]`, `[@cursor]` en áreas, `SpellQueueWindow`:** sin prueba clara en Forever (ver fichas).
8. **Videos de la beta:** Kunen (25-28 oct) y Lahmia (octubre) grabaron en la beta; las macros siguen siendo las mismas, pero el minuto puede mostrar el cliente de beta.
9. **Clips con cara:** Xaryu lleva cámara (C29/C30); DonPipeloTV trae anuncio de Overgear (bien) en 0:31-1:33. Bellular, xenulias y NorgannonHH no los revisé cuadro a cuadro (comprobar con `fx hoja` si llevan cámara).
10. **SrHype y Mike Mickey** (referencias del encargo): no aparecen en la búsqueda de YouTube; no se usaron.
11. **Términos del canal:** Bellular-KB usa «S tier / A tier» para teclas y Kunen dice «Classic» y «arenas»: no copiar esas palabras.

## Tabla de nombres es-MX comprobados hoy (Wowhead Forever, `locale=11`)
Hechizos: Polimorfia (118) · Bengala (1543) · Tortura mental (15407) · Nova de Escarcha (122) · Descarga de Escarcha (116) · Cono de frío (120) · Explosión de Fuego (2136) · Ventisca (10) · Contrahechizo (2139) · Disparo automático (75) · Disparar (5019) · Marca del cazador (1130) · Revivir mascota (982) · Llamar a mascota (883) · Aliviar mascota (136) · Multidisparo (2643) · Salva (1510) · Trampa congelante (1499) · Fingir muerte (5384) · Grito de batalla (6673) · Abrumar (7384) · Actitud de batalla (2457) · Actitud defensiva (71) · Ira sangrienta (2687) · Sanación relámpago (2061) · Punición (585) · Palabra de poder: escudo (17) · Rejuvenecimiento (774) · Fuego lunar (8921) · Sigilo (1784) · Golpe siniestro (1752) · Miedo (5782) · Lluvia de Fuego (5740) · Fogonazo (2120) · Tótem Nexo Terrestre (2484) · Atacar (6603).
Objetos: Venda de lino gruesa (2581) · Venda de seda (6450) · Poción de sanación (929) · Poción de sanación superior (1710) · Poción de sanación excelente (3928) · Piedra de salud menor (5512) · Piedra de salud (5509) · Piedra de salud superior (5510).
