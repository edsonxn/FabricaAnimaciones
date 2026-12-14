# _atlas_fo_modelos — DEMO (no se publica)
Primera prueba del Kit Atlas con MODELOS 3D REALES de Fallout: New Vegas sacados del juego (pedido del usuario 13-dic-2026:
«hagamos una prueba de ambos juegos, digamos de 30 segundos»). Gemela: `videos/_atlas_tes_modelos/`. Doc: `docs/estilo_atlas3d.md` §8.17.

## En curso
✔ 13-dic ~19:40 — `atlas/render/atlas_fo_modelos.mp4` (30 s, 1080p, audio del juego). Mandado al celular por Rayo.
Falta solo su visto bueno.

## Guion visual (~30 s, sin voz)
- 0-2,8 mesa con utilería DE NEW VEGAS (fichas del casino, cenicero, chapas, Nuka-Cola Quartz: .glb del juego) + mapa del
  Pip-Boy; zoom con desenfoque.
- 2,6-30 el Strip BROTA con su relieve REAL (LAND del WastelandNV, ×1,3) y pasa de fósforo verde a desierto → el Strip entero
  en su sitio (669 piezas: casinos, Lucky 38, monorriel) + gobernadoras, yucas, nopales reales + palmeras del bulevar → ★ la
  defensa de Mr. House: el Lucky 38 dispara láseres al cielo y revienta 4 ojivas (rayo con núcleo + chispas + anillos + novas
  en el cielo + humo + esquirlas que caen + luz roja en la aguja) → vuelve al mapa del Pip-Boy.
- 2D (mg_fo, verde Pip-Boy): «El Strip · Ubicación descubierta», medallón del Casino Lucky 38 («la torre de Mr. House»), ficha
  «Defensa antimisiles» (Lucky 38 · Mr. House · 23-oct-2077), medallón final del Strip con las fichas del casino.
  Nombres de la versión en español (FalloutNV.esm: «Casino Lucky 38», «el Strip»).
- Audio OFICIAL (`audio_juego/`): MainTitle.mp3 + láseres de Helios One + explosiones lejanas de Nellis + nuke chica.

## Material
- Modelos: `videos/_kit_atlas3d/modelos_fo/` (no van a git). Extracción: `atlas/sacar_modelos.py`.
- Diorama: `atlas/diorama/terreno.json` → `vegas_*`. Tomas: `atlas/tomas.py`. Montaje: `atlas/montaje2d.py`.

## Lecciones
- El Strip del mundo TheStripWorldNew tiene coordenadas LOCALES: se usa su versión del WastelandNV (lucky38_wl, -18889, 96472).
- PyNifly 19.4 no lee las texturas de FO3/NV → `nucleo/atlas3d/bethesda/nif.py` (lector propio del NIF 20.2.0.7).
- `lucky38.nif` del Strip es solo la base (872 u): la torre entera es `lucky38_wl` (9 772 u).
- Hoja 1-2 blanca de niebla: no era el ambiente, eran las cúpulas de contaminación lumínica y los cilindros de brillo del
  .glb → fuera. Alfa de NV por `NiAlphaProperty` (nif.ALFA), recorte MASK explícito (hoja 3 ya limpia).
- Láseres: ojivas a 10-11 de altura (no 15-18) y cámara a 16-17 para que torre y estallidos quepan en cuadro.

## Sesiones
- 13-dic: extractor, modelos (con texturas tras nif.py), diorama, tomas, montaje.
