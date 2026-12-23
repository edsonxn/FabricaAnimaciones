# Pedido a Gavilán: tomas Atlas de mc_pack_seed (Mapped in Blocks, video 3) — 23-dic, de mc-video

**Por qué ahora:** el kit del Ajolote ya está listo y comprobado («✔ LISTO PARA USAR» en `docs/estilo_atlas3d.md` §11.5, commit a3859fd).

**Qué leer primero**
- La lista en papel: `videos/mc_pack_seed/atlas_plan.md`. Son 15 tomas con su ventana en segundos reales del timeline (740 s); suman 384,4 s, el 52 %.
- `docs/estilo_atlas3d.md` §11 completo, sobre todo §11.5. En cada toma va `aire.pon(toma, hora=...)` con `vida_mc`, y `aire.texto` en 1 o 2 tomas como mucho. También §8.16-§8.19.
- `docs/revisor_atlas.md`.
- De ejemplo de código, `videos/mc_farlands/atlas/`. Se copia la receta, no las escenas (§R58).
- Los datos y las coordenadas: `videos/mc_pack_seed/investigacion.md` §3.

**Reglas**
- Primero UNA toma de prueba, la T1 (el gancho: el mundo de pack.png se levanta). Sus cuadros los revisa un subagente Opus aparte con `revisor_atlas.md` (§R78). No se espera el visto bueno del usuario (§R79).
- Lo pesado va siempre dentro de `turno.py --yo mc_pack_seed`; `cod_easter_eggs` va primero. Nada de vigilar en bucle.
- Nada en el disco E:.
- Commits solo con rutas.
- No tocar `mg_mc.py`, `capas_mc.js`, `aire.py` (son del Ajolote) ni `efectos.py` (es de mc-video).
- Nunca mezclar la cámara de pack.png (49, 0) con la colina (116, −31).
- Si el servidor de Beta 1.7.3 genera el terreno real de las semillas, usarlo. Si no, voxel fiel a la captura, y se anota.
- Antes de renderizar, `nucleo/atlas3d/chequeo.py` y `repetidos.py` con 0 ERROR.

**Cuándo está hecho**
- Existe `videos/mc_pack_seed/atlas/tomas/_lista.json` con `{"T1": [de, a], …}`.
- Cada toma está en `videos/mc_pack_seed/atlas/render/<T>.mp4`.
- «revisión pre-render ✔ Tn» anotada en `videos/mc_pack_seed/ESTADO.md`.
- `efectos.py` ya lee `_lista.json` y pone las tomas debajo de los FX.

**Fecha:** programar el 25 o el 26-dic a las 08:00 CDMX.
