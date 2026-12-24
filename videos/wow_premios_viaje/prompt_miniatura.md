# Miniatura — wow_premios_viaje (21-dic-2026, Flow Nano Banana 3, navegador integrado, Imagen · 16:9 · x2)
Título: «10 PREMIOS de WoW Forever que valen el VIAJE». La miniatura NO repite el título: pone el gancho (el gigante al que se le sirve la cena).
Distinta de hardcore (cementerio/caída), 16dic (Monasterio), raros (pantera), oro_60 (sable), bandas (Onyxia). Sin oro ni monedas.

## A — «SÍRVELE LA CENA»
```
YouTube thumbnail 16:9 for a World of Warcraft Classic quest rewards guide. Keep the exact in-game World of Warcraft Classic graphics (game screenshot look, painted low-poly textures, in-game character models); NOT a 3D animated movie, NOT Pixar, NOT clay, NOT cinematic CGI, NOT modern retail WoW. SCENE = a tropical beach in Stranglethorn Vale, bright daylight, turquoise sea and palm trees. On the right, a colossal World of Warcraft sea giant with turquoise scaly skin, barnacles and shells on his shoulders and a seaweed beard rises from the water, waist deep, leaning over the beach with a hungry, delighted face, looking down at the food. In the foreground, a small wrecked wooden rowboat used as a dinner table, with a big plate of grilled eagle wings and wine bottles. A tiny orc adventurer seen in three-quarter view stands beside it, nervous, holding up a round bronze compass that glows bright cyan. TEXT (bold YouTube thumbnail lettering in World of Warcraft style, thick black outline and drop shadow), exact, render perfectly, no extra words: top left in two lines a huge yellow (#FFD21A) "SÍRVELE" and "LA CENA". Under it, small white "y te da un tesoro". No coins, no gold piles, no logo, no watermark, no other text, no spelling mistakes, sharp text.
```
- Después: logo `pegatinas/logo_wow_forever.png` con `_logo_mini.py` → `salida/miniatura.jpg`.
- §R70: en-US («SERVE HIM / DINNER» · «and get a treasure»), pt-BR («SIRVA / O JANTAR» · «e ganhe um tesouro»), ar («قدّم له / العشاء» · «واحصل على كنز») con Editar, «change only the text».

## v2 (24-dic-2026) — la que quedó. Edson rechazó la v1: «se ve muy de IA, se te olvidó usar elementos reales del juego»
Ingredientes SUELTOS en Flow (Nano Banana 3, x2), idea de Edson; los tres son del juego:
1. `miniatura_ing/playa.jpg` = cuadro de la toma Atlas P5B (Tuercespina) · 2. `miniatura_ing/negolash.jpg` = modelo real de cuerpo ENTERO sobre gris
   (`miniatura_ing/modelo_cpu.py`, glb `pv_negolash`) · 3. `miniatura_ing/mesa.jpg` = el bote con la cena, recortado de P5B.
Prompt (resumen): una escena nueva con image 1 = SETTING, image 2 = MAIN CHARACTER (mismo modelo, cara, colores), image 3 = DINNER; gráficos exactos
de WoW Classic, NOT painting/Pixar/CGI; el gigante de pie EN el mar hasta los muslos con espuma, nunca enterrado en la arena; aventurero chico de espaldas;
texto arriba a la izquierda: rojo «¡Negolash tiene hambre!», amarillo «SÍRVELE», blanco «LA CENA».
- NO funcionó: componer yo la escena y pedir a Flow que solo la puliera (el gigante quedó enterrado en la arena y Flow lo respetó).
- Idiomas: Editar «Change ONLY the text» encadenado en la misma imagen (en, pt, id, ru, ar); ru y ar dicen «el gigante tiene hambre» porque no se
  encontró el nombre oficial de Negolash en esos idiomas.
- Logo real: `python -X utf8 miniatura_ing/logo.py <flow> <salida>` (arriba a la derecha). La v1 está en `miniatura_ing/_v1_ia/`.

## Pruebas «Atlas 3D a la vista» (24-dic-2026, pedidas por Edson: «que se vea el atlas 3d y mapas y objetos»)
Cinco, en `miniatura_ing/atlas5/` (`hoja_5_pruebas.jpg`; ingredientes en `sube/`, originales de Flow en `flow/`). Aún NO puestas en YouTube.
1. Mapamundi (toma G) + bolsa roja + bolsa morada + gigante · «¿DÓNDE ESTÁN?»
2. Bahía del Botín (P5A) alzada del mapa en losa con acantilado y brillo + gigante en el agua · «¡TIENE HAMBRE!»
3. Zepelín sobre el mapa nevado (P2B) + bolsa roja cayendo · «¿DÓNDE CAYÓ?»
4. Barco y ruta (P10B) + mapamundi, el mar se vuelve 3D · «¿VALE EL VIAJE?»
5. Meseta de Mulgore (P9A) rompiendo el pergamino + bolsa morada + arañas · «¡SUBE POR ELLA!»
Frase que da el efecto: «the parchment map lies flat like a tabletop atlas and fills the background; a thick slab of terrain has RISEN out of the map, with a visible
rocky cliff edge and a golden glow around its base». Un mapa completo como ingrediente + UN objeto 3D enorme encima. Con 3-4 ingredientes bastó.
Ojo: la lista de ingredientes de Flow se reordena al terminar cada imagen; mirar las miniaturas del cuadro antes de generar.

### Prueba A/B armada (24-dic): 1 «¿DÓNDE ESTÁN?», 2 «¡TIENE HAMBRE!» y 3 «¿DÓNDE CAYÓ?»
Archivos `miniatura_ing/atlas5/ab_1_mapa.jpg`, `ab_2_bahia.jpg`, `ab_3_zepelin.jpg`. Guardada en Studio en Hdn0w6qBLNo; arranca cuando el video salga (sáb 26-dic 9:00): comprobar ese día y leer el ganador. Los otros 5 idiomas siguen con «Sírvele la cena».
