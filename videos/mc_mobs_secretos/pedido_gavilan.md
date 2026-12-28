# Pedido a Gavilán: tomas Atlas voxel de mc_mobs_secretos (Mapped in Blocks, video 4, primera LISTA) — 27-dic-2026

**Qué es:** 14 tomas (T1-T14) de `atlas_plan.md`, ≥ 50 % del video (~12 min → ≥ 365 s). Sale mar 29 o mié 30-dic a las 8:00 CDMX:
las 14 renderizadas idealmente el **lun 28 por la tarde** (la PC se suspende de ~21:00 a ~8:30).

**Leer primero (solo eso):** `atlas_plan.md` · `guion.py` (lo que dice la voz) · `docs/estilo_atlas3d.md` §11 completo y §8.16-§8.19 ·
`docs/revisor_atlas.md` · RGC §R58, §R78, §R87. Código de ejemplo: `videos/mc_pack_seed/atlas/` (mundos, tomas_def, tomas, tiempos,
revisa, cuadros, entrega) y `videos/mc_farlands/atlas/`. Se copia la receta, no las escenas.

**Orden**
1. **Cargador de mobs** (se puede empezar ya, sin la voz): módulo propio `atlas/capas_mobs.js` registrado con `E.modulos`
   (`registrar(api)` → `{tipo: async fn(c)}`, `nucleo/atlas3d/atlas.js` ~12719), SIN tocar `atlas.js`, `capas_mc.js`, `aire.py` ni `mg_mc.py`.
   Lee `atlas/geo_bedrock/*.geo.json` (huesos, pivotes, `inflate`, `mirror`, UV de caja; ojo con la herencia de versiones 1.8 y con
   `bind_pose_rotation`) y `*.animation.json` (molang básico: `query.anim_time`, `math.sin/cos`, claves con curvas), con las texturas
   Java de `videos/_kit_atlas3d/modelos_mc/textures/entity/`. Revisar el tamaño de cada textura contra el geo: zombie 64×32 en el geo de
   Bedrock y 64×64 en Java, etc. Los modelos que ya existen en `MODELOS_MC` (atlas.js ~15313: creeper, cerdo, lobo, calamar, steve) se
   aprovechan. Faltan en `geo_bedrock/`: gato, vaca y ender dragon si se usa → repo público `Mojang/bedrock-samples` (cada descarga en su
   carpeta vacía). Hoja de elenco `previews/atlas/elenco.jpg`: cada mob de 3/4 y de frente, comparado con el juego, ANTES de dirigir.
   Aldeano y bebés: el bebé es el mismo modelo a escala con la cabeza grande.
2. **Ventanas:** cuando exista `videos/mc_mobs_secretos/timeline.json` (sale hoy por la mañana), `atlas/tiempos.py` llena `tomas_def.TOMAS`
   en segundos DEL VIDEO. Las frases con `pausas` en `guion.py` dejan un hueco donde suena SOLO el sonido original: ahí la imagen manda.
3. **T1 de prueba** → revisor aparte → render. Luego las demás en lotes.
4. Cada toma: `aire.pon(...)` siempre · `aire.texto` máx. 2 en todo el video · escenario por los cuatro lados · `mundos.py Tn` →
   `tomas.py Tn` → `revisa.py` 0 ERROR → `cuadros.py` → **revisor aparte (subagente Opus sin tu contexto)** → «revisión pre-render ✔ Tn»
   en `atlas/REVISION.md` (NO en `ESTADO.md`: ese lo edita la sesión del video; adapta `entrega.py` a ese archivo) → `entrega.py Tn`.

**Reglas**
- Todo lo pesado (cuadros, render, Blender) dentro de `python nucleo/atlas3d/turno.py --yo mc_mobs_secretos "…"`, en segundo plano. Hay
  otras sesiones usando la máquina y la memoria anda justa: un trabajo a la vez, sin vigilar en bucle.
- Subagentes solo en Opus, pocos. Sin flujos. Nada en el disco E:. Nada por Rayo. No matar python ni el panel.
- Hay cambios ajenos sin commit en la carpeta: editar SOLO `videos/mc_mobs_secretos/atlas/` y `previews/atlas/`; commits solo con esas
  rutas (nunca renders ni horneados), nada de `git add -A`, stash, reset ni cambiar de rama.
- T6: ciudad flotante INVENTADA, sin calcar la película. T12: que sean 1 200 ajolotes de verdad (instancias), contables.
- Los sonidos originales de las pausas los pone `efectos.py`; la toma solo entrega pasos, golpes y ambiente en su `_sfx.json`.

**Hecho =** `atlas/render/T1-T14.mp4` + `atlas/tomas/_lista.json` en segundos del video + `atlas/REVISION.md` con cada ✔, y un mensaje
final con duración total, % del video y lo que haya quedado menor. Si no caben las 14 a tiempo, prioridad: T1, T13, T11, T12, T10, T8, T4,
T2, T9, T6, T7, T3, T5, T14.
