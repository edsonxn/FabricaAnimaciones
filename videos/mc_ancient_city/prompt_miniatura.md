# Miniaturas de mc_ancient_city (31-dic-2026)

Flow, cuenta Edsonxn, Nano Banana 3, 16:9, 0 puntos. Proyecto: https://flow.google.com/project/5fcb1385-3f71-4749-90c2-9223ebbc23a3
Hoja de muestra (grande y a 320x180): `previews/miniaturas.jpg`. Nada subido a YouTube.

| Archivo | Texto | Uso |
|---|---|---|
| `salida/miniatura.jpg` | EAT / TO OPEN | principal, inglés |
| `salida/miniatura_sintexto.jpg` | (sin texto) | la principal sin letras, para 20 idiomas |
| `salida/miniatura_es.jpg` | COME / PARA ABRIR | español; misma imagen, solo cambia el texto |
| `miniatura_ing/ab_warden.jpg` | IT WAS SICK? | alternativa para la prueba A/B |
| `miniatura_ing/atlas_a.jpg` | LOOK BELOW | alternativa «Atlas a la vista» para la prueba A/B |



## Ingredientes (sueltos, en `miniatura_ing/`)
- `mc_steve.png`: piel real de Steve, de espaldas y de frente (de `modelos_mc/textures/entity/player/wide/steve.png`).
- `mc_manzana.png`: `textures/item/golden_apple.png` ampliada sin suavizar.
- `mc_ladrillo.png`: `textures/block/deepslate_bricks.png` en mosaico.
- `mc_puerta.jpg`, `mc_centro.jpg`: `medios/wiki/Ancient_city_piston_door.png` y `Ancient_city_center.png`.
- `mc_marco.png`: marco del portal armado a su medida real (22 x 8) con `reinforced_deepslate_side.png`. Sin él, Flow lo hacía alto y angosto.
- `mc_warden.jpg`: `mc_mobs_secretos/miniatura_ing/mob_warden.png` · `mc_singer.jpg`: `medios/wiki/MCD2_Singer.png`.

## Prompts (resumen fiel; en inglés, como se enviaron)
**1. Principal, base** (mc_steve + mc_manzana + mc_puerta + mc_ladrillo + mc_centro): «YouTube thumbnail, 16:9, that looks like a real in-game Minecraft Java screenshot with good shaders. Image 1 = the player (Steve), exact skin… Image 2 = the golden apple item, exact pixel-art shape… Image 3 = the real secret piston door… Image 4 = the exact deepslate bricks texture… Image 5 = the place… SCENE: Steve is LARGE at the right side, seen from behind in three-quarter view, head turned to the left in profile, arm raised holding the big golden apple in front of his mouth… In the CENTER a tall wall of deepslate bricks is SPLITTING OPEN in two halves like sliding doors, each half pushed by two pistons with wooden heads… strong turquoise soul-fire glow… hidden room with gray wool walls and a small redstone machine… The golden apple is the ONLY warm bright thing… TEXT: "EAT" golden yellow, "TO OPEN" white… No other text, no HUD, no logos. NOT a painting, NOT cinematic CGI.»

**2. Principal, final** (la anterior + mc_puerta): «Edit image 1. Keep the same scene… Make ONLY these changes: (1) in Minecraft an arm is ONE single straight rectangular box, so replace the bent arm with one straight box arm… NO elbow, no hand, no fingers. (2) The opening is a little wider and the turquoise light much stronger… (3) The text at the top left is bigger…»

**3. Español** (sobre la 2): «Change ONLY the text and keep absolutely everything else in this image identical… Replace "EAT" with "COME" and "TO OPEN" with "PARA ABRIR"… The second line must not touch the golden apple… No other text.»

**4. A/B warden** (mc_warden + mc_singer + mc_marco + mc_centro): «Image 1 = the Warden: keep his EXACT blocky model and pixel textures. Image 2 = the Singer: keep its EXACT blocky model… do not mix their features. Image 3 = the giant portal frame: a WIDE LOW rectangle… keep its proportions and texture. SCENE: the frame stands in the background spanning almost the whole width, filled with glowing turquoise mist; the Singer on the LEFT rotated towards the right, the Warden on the RIGHT rotated towards the left, full body, both faces visible… TEXT: "IT WAS" in white and "SICK?" in bright cyan…»

**5. Atlas a la vista** (mca_maqueta = T2 a los 8 s + mca_cuarto = T9 a los 12 s + mca_marco3d = T13 a los 5 s, sin letrero + mc_marco + mc_warden): «…a real in-game Minecraft voxel diorama, built ONLY with the real assets I attached… camera high, looking down about 35 degrees at the city slab, which floats in a dark teal void… The FRONT of the slab is cut with a clean vertical cut, like a slice of cake, showing… the redstone laboratory of image 2… On top, directly above the room, the ruined wall with the wide portal frame, its inside glowing bright turquoise. On the RIGHT, the Warden stands ENORMOUS on top of the city… TEXT: "LOOK" in white, "BELOW" in bright redstone red…» Retoque final (la anterior + mca_cuarto + mc_warden): «the cutaway room must be MUCH BIGGER… few and LARGE pieces… brightly lit with warm red-orange light that spills out of the cut…»

**6. Sin texto** (`salida/miniatura.jpg` como único ingrediente): «Remove ALL the text from this image and keep absolutely everything else identical… Where the letters "EAT" and "TO OPEN" and their black outline were, continue the scene that is behind them: the deepslate brick wall with the same brick size, the same perspective lines and the same dark lighting… No letters, no outlines, no ghost marks, no new objects.»
