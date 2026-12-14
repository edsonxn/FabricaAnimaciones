# _atlas_minecraft — demo de 30 s para el canal NUEVO de Minecraft (13-dic-2026)

Pedido (sesión madre, 13-dic): «1 de prueba para un canal nuevo de Minecraft, con su estilo voxel y objetos del Minecraft,
de 30 segundos con narración como si fuera el inicio de 1 video». NO se publica (no hay canal todavía).

## Qué es
Kit Atlas 3D en VOXEL con material DEL JUEGO (Minecraft Java 1.21.10, jar de `%APPDATA%/.minecraft`), al piso §8.16
(receta de `_ref_forsaken`) traducido a Minecraft. Doc: `docs/estilo_atlas3d.md` §11.

- Material: `nucleo/atlas3d/minecraft/extraer.py` → `videos/_kit_atlas3d/modelos_mc/` (texturas, modelos, blockstates,
  fuentes, idiomas es_mx, sonidos). Nada de eso va a git.
- Mundo: `atlas/mundo.py` (llanura con aldea: 3 casas, pozo, huerto, faroles, estanque, robles y abedules; 41 697 bloques)
  con `nucleo/atlas3d/minecraft/{bloques,construir,mapa}.py` → `atlas/voxel/zona.*` + `mapa_antes.jpg` / `mapa_despues.jpg`
  (mapa del juego con sus colores MapColor y el cráter). `atlas/mesa.py` → `voxel/mesa.*` (piso de tablones de la toma A).
- Tiempos amarrados a la voz: `atlas/tiempos.py` (palabras de ElevenLabs with-timestamps).
- Tomas: `atlas/tomas.py` → `atlas/tomas/A.json`, `B.json`. Capas nuevas en `nucleo/atlas3d/atlas.js` §MINECRAFT
  (voxel, ente_mc, item_mc, particulas_mc, vuelan_mc, cielo_mc, calco_mc, temblor_mc).

## Voz
- **David - Energetic, Deep and Pleasant** (mexicana, biblioteca pública), voice_id `qRUgOhnxGASxirG4fKjv`, cuenta 4
  (1-3 sin saldo), `eleven_v4_turbo` (stab .5 / sim .8 / style .3). 28,3 s. Alternativa: Alejandro `YKUjKbMlejgvkOZlnnvt`.
- Whisper large-v3: 100 % español, ninguna etiqueta leída (`voz/oido_*.txt`).
- Guion (datos de minecraft.wiki, Creeper › Development / Behavior): error de Notch en el modelo del cerdo (alto ⇄ ancho),
  «I'll keep it for a creepy creature», casi sin sonido al acercarse, sisea y explota a los 1,5 s (30 ticks).

## Audio del juego (`audio_juego/`, wav de los .ogg oficiales)
Música C418 «Minecraft» (`music_game_minecraft.wav`); `random_fuse` (siseo), `random_explode1-3`, `random_pop`,
`mob_pig_say1-2`, `step_grass1-4`, `dig_*`, `ui_toast_*`.

## Hecho (13-dic, 23:51)
- ✔ `atlas/render/atlas_minecraft.mp4` (30 s, 1080p, voz + C418 «Minecraft» + SFX del juego; media −20,5 dB, pico −1,3 dB).
  Hoja: `atlas/render/hoja_final.jpg`. En el carrusel (`proyectos.json`) y mandado por Rayo. Espera su visto bueno.
- Re-hacer: `python atlas/mundo.py` → `atlas/tomas.py` → render.py A y B a `render/_3d/` (turno.py) → `atlas/montaje2d.py`.
- Sin comprobar con Whisper sobre la mezcla final (la voz sola sí se comprobó); el siseo entra en «sisear».

## Animaciones nuevas (§R48)
1. La zona BROTA bloque a bloque (malla voxel animada en GPU: sube por grupos con rebote + «pop» de cada bloque).
2. Morfo del modelo: el cerdo se pone de pie (el error alto ⇄ ancho) y se disuelve texel a texel en creeper.
3. Explosión en capas con material del juego: bolas `explosion_0-15`, humo `generic`, luz, bloques que vuelan con su textura
   y caen como objetos tirados, cráter real en la malla y en el mapa.
4. Mecha de Java (escala f⁴ y destello blanco por décimas) en cámara lenta con barra de 1,5 s.

## Sesiones
- 13-dic: sesión hija de la madre del día (Atlas). «continúa el video _atlas_minecraft».

## Decisiones del 14-dic (el usuario)
- El canal será en INGLÉS (doblaje automático de YouTube: inglés → 20 idiomas; español → 3).
- Voz elegida: **Alex** `yl2ZDV1MzN4HbQJbMihG` (de 5 muestras en `videos/_muestras_voz_mc_en/`).
- Música: nada de C418/Lena Raine (un reclamo apaga el doblaje); música propia sin reclamos + SFX del juego.
- Competencia y detalle: `docs/estilo_atlas3d.md` §11.0.

