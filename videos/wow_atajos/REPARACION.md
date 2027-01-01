# Reparación de `wow_atajos` (§R92) · encargo completo, 1-ene-2027
**LO LLEVA: la sesión «Fabrica» (`local_b2947d08-afcf-4b1d-ba83-3690803c8fb5`).** Si Edson abre una sesión nueva para esto: cambiar esta línea por la tuya ANTES de tocar nada y avisar a «Fabrica» con SendMessage para que suelte el video. No trabajar las dos a la vez.

Problema: la versión `7dxNNa8Tuds` (privada, programada lun 4-ene 9:00 CDMX) tenía 39 % de fotos con acercamiento y 55 % de clips ampliados. Edson: «reparemos esas partes».

Hecho: respaldo en `_antes_nitidez/` y `salida/_v1/`; `CAJA` y recortes a mano fuera de `_plan_clips.py` (cuadro completo con HUD; solo se recortan PR, XK y SQ por marco, web y Discord). Falta correr `cortar` con esto.

Descargas: `_bodega.py` corre desde «Fabrica» (`_bodega.log`); no lanzarlo otra vez mientras viva. yt-dlp 2026.12.12 ya instalado (`yt-dlp`, no `python -m yt_dlp`). «not a bot» = esperar; sin cookies ni rodeos.

1. Cada crudo nuevo: hoja → mirarla → en `PLAN`, cambiar `FOTO_*` por `(id, ini, fin, "qué se ve")`, planos ≤ 4 s, segundos del original. «POR MIRAR» dice qué buscar. `G6Y5vRFKM4k@10-85`: vuelo en guiverno, muy bueno; recortar solo sus franjas negras y evitar los primeros 2 s. `7nVmZ7kHpvQ@40-240` casi no se usa.
2. Solo WoW Forever. Sin clip: otro video de la misma zona antes que foto. Si no alcanza, mar 5-ene y avisarle; nunca taparlo con fotos.
3. `asignar_clips.py cortar` (en `carril_cpu.py`) → `seco` (ningún REPITE > 1 s) → `colocar` → mirar cada plano → `candados_entrega.mide_nitidez` (fotos ≤ 5 %, recortes ≤ 25 %).
4. Promesas, `chequeo`, MASTER y revisión en hojas, todo en `turno.py`. No cambian voz, tiempos, mezcla ni tomas 3D: NO correr `beats` ni `tiempo`.
5. Subir NUEVO en privado, `--publicar 2027-01-04T15:00:00Z`; a la vieja se le quita la fecha cuando la nueva esté completa (privada, SIN borrar; nunca las dos con la misma hora).
6. Studio: 5 miniaturas por idioma, pista EN (`salida/audio_en_subir.m4a` sirve) y quitar la automática en inglés, anuncios + mid-roll, pantalla final (izq. `MNY1NqLXvKs`, der. «Mejor opción para el usuario»), A/B con las mismas tres. Solo `file_upload`.
7. Registrar el id definitivo en `canales/cronicas_warcraft.json`, `BITACORA.md`, `docs/pruebas_ab_miniaturas.md` y `ESTADO.md`. Commit con rutas propias.
