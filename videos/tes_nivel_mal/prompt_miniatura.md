# Miniatura de «15 cosas que haces MAL al subir de NIVEL en Skyrim» (Flow, Nano Banana 3 §R76, 24-dic-2026)
Estilo propio de Tamriel (pergamino + píldoras, como `tes_builds_trampa`); idea = el n.º 1: un mago de «NIVEL 100» lanza fuego a un
dragón que ni se inmuta, y el número de daño es un «25» ridículo. Sale tal cual en el video (p1).
Ingrediente: `salida/miniatura.jpg` de tes_builds_trampa (composición y letra).

## Prompt ES
YouTube thumbnail, 16:9, same layout, style and typography as the reference image: aged parchment map background on the left, warm brown and
gold. On the left, huge bold white sans-serif lettering with thick black outline, slightly tilted, in two lines: "LO HACES" and "MAL". Under
it a rounded bright yellow pill label with bold black text: "SUBIR DE NIVEL". Under that a smaller rounded black pill label with bold white
text: "SKYRIM". On the right, replacing the werewolf and the ring: a mage in a dark blue hooded robe seen from behind at three-quarters,
shooting a bright orange firebolt from his hand into the face of a gigantic Skyrim dragon, faithful to the in-game Skyrim dragon (grey-brown
scales, horns, no front legs, wings as arms), which looks down at him completely unharmed and bored. At the point of impact, a small red damage number with
black outline: "25". Above the mage's head, a golden glowing label: "NIVEL 100". Stone ruins and snowy mountains behind. In-game Skyrim
graphics (game screenshot look), NOT a 3D animated movie, NOT Pixar, NOT clay. High contrast, crisp, readable at small size. Spell the text
exactly: "LO HACES MAL", "SUBIR DE NIVEL", "SKYRIM", "NIVEL 100", "25". No other text, no watermark, no border.

## Versiones por idioma (Editar sobre la ES elegida, SOLO el texto)
- en-US: "YOU'RE DOING IT WRONG" · "LEVELING UP" · "SKYRIM" · "LEVEL 100"
- pt-BR: "VOCÊ FAZ ERRADO" · "SUBIR DE NÍVEL" · "SKYRIM" · "NÍVEL 100"
- ar: "أنت مخطئ" · "رفع المستوى" · "SKYRIM" · "المستوى 100"


## v2 (la que vale, §R85, 24-dic): ingredientes REALES y SUELTOS
La v1 (arriba) se hizo solo con texto y parecía dibujo: guardada en `miniatura_ing/_v1_ia/`. La v2 lleva 3 piezas del juego + el diseño del canal:
1. `miniatura_ing/escenario.jpg` = Skyborn Altar (captura del juego, wiki) · 2. `dragon.jpg` = dragón de Skyrim recortado sobre gris ·
3. `mago.jpg` = personaje con túnica y capucha del juego, cuerpo entero sobre gris · 4. `diseno.jpg` = miniatura de tes_builds_trampa (SOLO diseño y letra).
Prompt: papel de cada imagen («Image 1 = SETTING… Image 4 = GRAPHIC DESIGN ONLY, do NOT copy its werewolf»), el dragón apoyado en patas y alas plegadas
con sombra de contacto, el mago con las botas hundidas en la nieve, «Exact look of an in-game screenshot… NOT a painting, NOT Pixar».
Después: «Change ONLY the two number labels» (25 y NIVEL 100 más grandes) y EN → PT → AR encadenados con «Change ONLY the text».
Subir archivos sueltos sin ventana: anular `HTMLInputElement.click`, mostrar el input y `file_upload`. Bajar: la opción **1K** del menú da la URL
firmada `flow-content.google` (la 2K no la dio hoy).

## Pruebas «Atlas 3D a la vista» (24-dic-2026, pedidas por Edson)
Ingredientes SUELTOS del juego en Flow (Nano Banana 3, 16:9, x2), en `miniatura_ing/atlas5/ingredientes/`; hoja numerada `miniatura_ing/atlas5/hoja.jpg` (última = la vigente). Base del prompt: «built ONLY with the real assets I attached… the map lies flat like a tabletop atlas seen from a 40 degree angle and fills the background; a thick slab of terrain has RISEN out of it, with a visible rocky cliff edge and a golden glow around its base; X stands ENORMOUS on the right, full body, 80-90% of the frame height, real contact shadow; NOT a digital painting, NOT Pixar, NOT cinematic CGI». Son PRUEBAS: ninguna puesta en YouTube, `salida/miniatura.jpg` sin tocar.
1. Gigante, mamut y guerrero que se deja pegar · «¿TE DEJAS / PEGAR?» (escuela de armadura)
2. Ruta 25-50-100 a la montaña y mago con flamita · «100 HORAS / PARA NADA» (p1)
3. Dragón sobre la montaña alzada, el fuego no le hace nada · «NIVEL 100 / MISMO DAÑO» (p1)

**Prueba A/B PENDIENTE (aprobada por Edson el 24-dic-2026: «Sí, las dos»):** compiten la vigente (`salida/miniatura.jpg`) y, de `miniatura_ing/atlas5/`, la 3 (`3_dragon.jpg`, «NIVEL 100 / MISMO DAÑO») y la 2 (`2_cien_horas.jpg`, «100 HORAS PARA NADA»). El video aún no está subido: se arma en Studio (Experimentos → Prueba A/B → Solo miniatura) en cuanto exista en privado; la arma la sesión principal de Tlacuache, con los «permitir» de Edson.

**VIGENTE desde el 24-dic 13:26 (Edson: «usa las nuevas miniaturas»):** la 3 (`3_dragon.jpg`) es la principal en español. Traducciones encadenadas en Flow a partir de ella (editar la imagen → «Change ONLY the two text labels, keep everything else exactly the same»): EN «LEVEL 100 / SAME DAMAGE» · PT «NÍVEL 100 / MESMO DANO» · AR «المستوى 100 / نفس الضرر» (`3_dragon_en/pt/ar.jpg`, copiadas a `salida/`). La opción **2K** del menú sí dio la URL firmada esta vez.
