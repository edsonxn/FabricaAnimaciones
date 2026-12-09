# Miniatura — wow_oro_60 (8-dic-2026, Flow Nano Banana 2.1 en Chrome, Imagen · 16:9 · x2)

Título: «ORO al 60 en WoW Forever: 15 FARMEOS para tu ÉPICA». La miniatura NO repite «15 FARMEOS» ni «60»: pone la meta
(la montura épica) y su precio (1 200 de oro, frase 89 del guion), con la línea roja de error del juego como gancho.
Distinta de wow_oro_30_50 (buitre + «40 ORO POR HORA» + «¡No tienes suficiente dinero!») y de wow_bandas_9dic (Onyxia).
Proyecto: https://flow.google.com/project/e2c946ad-b54a-4f37-8403-e8782e2d0325

Ingrediente (Clipboard.SetImage + Ctrl+V en el cuadro del prompt):
1. `miniatura_ing/sable_presto_ing.jpg` — Sable de escarcha presto (Swift Frostsaber), captura in-game de Wowpedia (montura
   épica de Cuna del Invierno, encaja con los farmeos de Cuna).

```
YouTube thumbnail 16:9 for a World of Warcraft Classic video about farming gold at level 60 to buy the epic mount. Keep the exact in-game World of Warcraft Classic graphics of the ingredient (game screenshot look, painted textures, in-game model); NOT a 3D animated movie, NOT Pixar, NOT clay, NOT cinematic CGI, NOT modern retail WoW. MAIN CHARACTER = image 1: the white armored epic frostsaber mount with green gems and the rider on it, exact same in-game model and colors, made BIG on the right side, running toward the camera, snow flying under its paws. BACKGROUND: snowy Winterspring at dusk, pine trees and a blue-violet sky, slightly darkened. Around the frostsaber, a huge pile of shiny gold coins and gold coins bursting in the air, warm golden glow. TEXT (bold, eye-catching YouTube thumbnail lettering in World of Warcraft style, thick black outline and drop shadow), exact, render perfectly, no extra words: on the left a huge yellow (#FFE21E) "1200" and right under it big white "DE ORO". At the top left, one line of red World of Warcraft error-message text with black outline, exactly: "¡Te faltan 1188 de oro!". No logo, no watermark, no other text, no spelling mistakes, sharp text, Spanish accents and the inverted exclamation mark correct.
```
- A la primera, x2, 1376x768 (webp). Descarga sin diálogo: `fetch(img.src)` → blob → `<a download>`.
- `miniatura_ing/opciones/flow_1.webp` ← **ELEGIDA** (más oro alrededor del sable, que es la promesa del video) + logo real
  `../wow_bandas_9dic/pegatinas/logo_wow_forever.png` pegado con PIL arriba a la derecha (210 px, sombra suave) → `salida/miniatura.jpg` (1280x720).
- `flow_0.webp` → `salida/miniatura_b.jpg` (de reserva para una prueba A/B; sin logo).
