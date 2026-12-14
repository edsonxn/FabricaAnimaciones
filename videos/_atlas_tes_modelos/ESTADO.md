# _atlas_tes_modelos — DEMO (no se publica)
Primera prueba del Kit Atlas con MODELOS 3D REALES de Skyrim SE sacados del juego (pedido del usuario 13-dic-2026: «hagamos
una prueba de ambos juegos, digamos de 30 segundos»). Gemela: `videos/_atlas_fo_modelos/`. Doc: `docs/estilo_atlas3d.md` §8.17.

## En curso
✔ 13-dic 19:21 — `atlas/render/atlas_tes_modelos.mp4` (30 s, 1080p, audio del juego). Mandado al celular por Rayo.
13-dic noche: visto bueno del usuario con UNA corrección: «el dragón no tiene animación de vuelo» → `dragon_aleteo.glb`
(esqueleto real + aleteo por código, `bethesda/aleteo_dragon.py`); B y montaje rehechos y mandados por Rayo.

## Guion visual (~30 s, sin voz)
- 0-2,8 mesa con utilería DE SKYRIM (libros, jarra, copa, candelabro y vela de cuerno, todo .glb del juego) + mapa de papel
  original; zoom con desenfoque de pantalla.
- 2,6-30 la comarca de Carrera Blanca BROTA con su relieve REAL (celdas LAND del .esm, ×1,3) → la ciudad entera en su roca
  (457 piezas del WhiterunWorld en su sitio) + granjas de fuera (Tamriel) + matorral, pinos y rocas del juego → «Yol Toor Shul»:
  un dragón llega del oeste y escupe fuego (rayo con núcleo + chispas + anillos + humo + brasas + luz naranja) → se va sobre
  Dragonsreach → vuelve al mapa con la ciudad en mini.
- 2D (mg_tes): «Ubicación descubierta · Carrera Blanca», medallón de Dragonsreach («el palacio del jarl»), ficha del grito
  «Aliento de fuego» (Yol · Toor · Shul = fuego, infierno, sol), medallón del dragón, medallón final de Carrera Blanca.
- Audio OFICIAL del juego (`audio_juego/`, sacado de «Skyrim - Sounds.bsa»): mus_reveal_02 + mus_combat_boss, rugidos y
  aliento de fuego del dragón.

## Material
- Modelos: `videos/_kit_atlas3d/modelos_tes/` (no van a git: son del juego). Extracción: `atlas/sacar_modelos.py`.
- Diorama: `atlas/diorama/terreno.json` → `carrera_*` (terreno.py). Tomas: `atlas/tomas.py`. Montaje: `atlas/montaje2d.py`.

## Lecciones
- Estirar la ciudad ×2,5 (como el relieve) la vuelve una aguja: relieve y ciudad ×1,3 como máximo (hoja1 vs hoja2).
- Granjas fuera del polígono del diorama flotan sobre el papel: la caja de las afueras ≤ radio del diorama − 2 500 u.
- `dragonsreach.nif` suelto sale incompleto (los muros son otras piezas): el medallón se recorta de la propia toma B.
- El dragón con recorte alfa sale translúcido → `NIF_OPACO=1` al exportarlo.

## Sesiones
- 13-dic: extractor (bsa/esm/terreno/ciudad/modelo), modelos, diorama, tomas, 2 rondas de cuadros, montaje.
