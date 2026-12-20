# mc_farlands · Atlas VOXEL (Gavilán) — checkpoint

## En curso (19-dic tarde)
- Sombra por huella: HECHO y subido (b737b65, `estilo_atlas3d.md` §8.21).
- `mundos.py`: generador propio de Far Lands (`Borde`: densidad estirada en x del generador; muro al NORTE del mapa real por U20,
  adaptador `_MundoXZ`). `_prueba.py` = mundo + toma de ensayo de 10 s (NO va al video).
- Lobo programado en atlas.js (`MODELOS_MC.lobo` / `lobo_manso`), sin probar aún.
- Falta: guion EN + timeline de mc-video → `tiempos.py` / `tomas_def.py` / `tomas.py` (copiar la estructura de
  `videos/mc_herobrine/atlas/`, receta no escena) → toma de prueba T1 (gancho) → revisor aparte → render → medir s/h.

## Decisiones sin el usuario (§R79)
- El muro de las Far Lands va al NORTE del mapa (no al oeste): la cámara no gira más de ±35° (U20) y al caminante se le sigue
  por la espalda. En 3D no se ve brújula, así que no contradice «walking west» de la voz.
- Far Lands sin mundo del juego que copiar en voxel: generador propio (perfil (y, z) + 12 % de variación en x) calcado de la
  descripción de minecraft.wiki (Edge: columnas, franjas de cuevas, agua de los huecos bajo el mar).

## Ritmo medido
- (pendiente: tras la 1.ª toma)

## Reparto con mc-video (19-dic)
- 2D de mc-video ENCIMA (no duplicar): F3 (sup. izq.), /title (tercio superior centrado), contadores, toasts (sup. der.),
  subtítulos del juego (inf. der.). En mis tomas: dejar LIBRES la esquina sup. izq. y el tercio superior centrado.
- 3D mío: nametag «Wolfie», cartel de llegada_7 legible, world border (forcefield), lluvia negra + rayo sin fuego (raro_1),
  calamares (raro_2), arena/grava cayendo (raro_3), portal del Nether (raro_7). SFX = mc-video.
- Claves: T11 = cierre_5; llegada_6 F3, llegada_7 cartel, llegada_8 cifras; regreso_4 Nether sobre lava.
- promesas: videos/mc_farlands/promesas.md

## Checkpoint 19-dic noche (Gavilán)
- ◐ T1 escrita (tomas_def.py, tomas.py, tiempos PROVISIONALES de los wav: rehacer al salir timeline.json). Mundo en 2 archivos:
  T1 (suelo, chunks que cargan + árboles de los «years») y T1m (muro; la 2.ª capa = misma malla con desfase + popAdelanto).
- Motor nuevo (atlas.js, sin commit): nametag con la fuente del juego (textoMC/nametagMC, `nombre` en ente_mc), lobo/lobo_manso,
  `popAdelanto`, `desfase`, `hondoHunde`.
- Starship (T Menos Cero) tiene prioridad de GPU hoy hasta 23:59: los cuadros de T1 pueden esperar ~1 h en la fila.
- Siguiente: cuadros_T1.cmd en turno → hoja → revisor aparte → render → medir s/h → avisar a mc-video.
