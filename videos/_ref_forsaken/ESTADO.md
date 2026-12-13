# _ref_forsaken — ESTUDIO (no se publica)
Recrear «al milímetro» los primeros 25 s de IA6dEQpchy8 (Azeroth Mapped Out, «How the Forsaken Built a Kingdom») para medir si
el Kit Atlas llega a esa calidad. Pedido del usuario 13-dic-2026. Canal de referencia: Crónicas de Warcraft.

## Resultado (13-dic, 11:28)
✔ `atlas/render/lado_a_lado.mp4` (referencia | kit, 25 s, audio original) y `atlas/render/ref_forsaken.mp4` (1080p).
Igualado: planos, tiempos, diorama del mismo mapa con pinos del juego, ciudad en meseta, necrópolis que se encoge a mini,
rayo, tarjetas-clip con punteada, medallón con placa, fila de retratos tachada, tarjeta de Sylvanas y cita.
No igualado: mapa continental moderno (usamos mosaico de mapas M clásicos, con costuras), Maelstrom del mapa del mundo,
la mesa más oscura y cálida de la ref., el resplandor verde del rayo (el nuestro es más débil) y la ciudad algo plana.
Hallazgos en `docs/estilo_atlas3d.md` §8.15.

## Material
- Desglose y cuadros de la referencia: `canales/arte/cronicas_warcraft/ref_IA6dEQpchy8/` (`desglose_0-25.md`, clips/).
- Mapa: `atlas/mapas/norte_8k.jpg` (mosaico de mapas M de zona clásicos ×4 sobre el continente); diorama `atlas/diorama/lord_*`
  (caja 0.16,0.10,0.70,0.62; meseta de la ciudad pintada a mano en `lord_alt.png`).
- Modelos: `atlas/modelos/lordaeron_ligera.glb` (superficie del WMO de Entrañas, texturas a 256 px), `g_necropolis.glb`
  (en Forever no hay WMO de Naxxramas: la necrópolis del juego tiene su misma silueta).
- Piezas 2D nuevas: `nucleo/mg_atlas_ref.py` (titulo_zona, tarjeta_clip, medallon_lugar, fila_retratos, cita_placa).

## Sesiones
- 13-dic: desglose, material, tomas A/B, retratos, montaje 2D, lado a lado.
- 13-dic (2.ª ronda, pedido del usuario: terreno de la fortaleza, desenfoque, «el mapa de los 2 continentes», subida al 3D
  igualita): mapa del mundo = montaje de Classic + mapas M (`_kit_atlas3d/mapas/mundo/azeroth_mundo_4k.jpg`), mesa con tono
  sepia y desenfoque de pantalla en el zoom, Tirisfal en meseta con acantilado al lago y ciudad al filo, arbolitos densos,
  cámara a ras con la necrópolis entera. ◐ Render completo A+B + `montaje2d.py` en turno (log `atlas/render/_3d.log`).
- 13-dic (3.ª ronda, «la ciudad está despegada del suelo»): 24 cuadros comparados 3,6-14 s. Causa: el WMO traía Entrañas
  debajo → `sinSotano`/`nivel`/`estiraY` en el motor; meseta de la planta con frente en acantilado de roca (`paredK`); rayo
  sin destello blanco + humo verde; cámara a ras mirando arriba; título en FRIZQT; papel en vez de franja negra; necrópolis
  mini sobre el medallón. ✔ Render completo + `lado_a_lado.mp4` 16:12.
- 13-dic (4.ª ronda, «partículas en el rayo verde + enriquecer»): rayo con núcleo, 220 chispas que bajan girando y 3 anillos;
  luz verde bajo la necrópolis (panza encendida) y sobre la ciudad (golpe en el estallido); ceniza flotando; motas verdes
  más grandes. Proyecto agregado al carrusel (`nucleo/datos/carrusel/proyectos.json`). ✔ `lado_a_lado.mp4` 17:44, por Rayo.
