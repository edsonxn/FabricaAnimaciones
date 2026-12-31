# NEVER Enter Code 3612 in GTA 6 — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: neon_swamp_files (EN) · SHORT vertical ~53 s · sin fecha: detrás de Yermo y Warcraft
- estilo: secuencia_yt vertical: ~mitad gameplay real (iK8_QUbQKGU, bunker_hd, K5QPdfXQjrc en gta_secretos_leonida/recursos/ref y medios/scene-001,002,003,013-016,022-025) + 3 tomas 3D propias
- etapa: voz grabada (8 frases, 51,4 s, voz K3TeN3ZVK8WnOeJ0NYqZ la del canal); selección en la fila (_sel.log); Gavilán haciendo T1 isla (g_1), T2 pozo (b_0), T3 tres cuerpos (b_3) en atlas/
- siguiente: revisar cuadros 3D (revisor aparte), cortar clips a 9:16, efectos, mezcla, MASTER, portada, youtube.json


## Sesiones (plan de tramos · «continúa el video <alias>» retoma aquí · protocolo docs/sesiones.md)
- alias: <frases con las que el usuario nombra este video>
- vista previa: <¿ver el principio antes de seguir? p. ej. «tras el min 1», «cada tramo», «solo al final»; render: `python fab.py <v> video --hasta <s>`>
- leer al empezar: <archivos además de este ESTADO.md: guía del kit, plan de tomas…>
| # | Tramo | Estado | Nota |
|---|---|---|---|
| 1 | <guion, voz, tiempo + kit + escenas …> | ⏳ siguiente | <plan propuesto al usuario y elegido por él> |
| 2 | <cierre: sfx → mezcla → render → final → verificar → miniatura → youtube.json> | pendiente | |

## Decisiones del episodio (preguntadas al usuario al empezar)
- Sin el usuario (31-dic): clones = PREGUNTA, no afirmación; no se usa la pizarra de Hamlet (rumor); yt-dlp pidió «not a bot» en 2 videos: NO se usaron cookies, se tomó el material ya bajado.
- duración total: · puestos de la lista: · vía de Overgear (M+/raids/PvP/leveling):
- Runa/Tamriel: campaña de suscripción en el guion (cifra real, meta, ~75 %): docs/estilo_secuencia_yt.md § CAMPAÑA
- REGLA DE ORO: leer docs/estilo_secuencia_yt.md § REGLA DE ORO antes de `efectos.py` (todas las capas suman); `fab.py <v> chequeo` antes de renderizar

## En curso (checkpoint por si la cuenta se agota: docs/sesiones.md §6; bórralo al cerrar el tramo)
- (qué estás haciendo · archivos que tocas · qué falta · comando largo lanzado y hora)

## Hecho
- (guion, voz, beats, busquedas, clips bajados, armado... con cifras)

## Falta
- [ ] ...

## Cómo retomar (comandos)
```
python fab.py estado <video>
python fab.py <video> bajar           baja lo que falte (rehacer: bajar 12,15 --rehacer | --q "otra búsqueda")
python fab.py <video> medios          hojas previews/medios_NN.jpg (MÍRALAS)
```

## Archivos clave
- `guion.py`, `beats.json`, `busquedas.json`, `fuentes.json` (de dónde sale cada clip), `medios/`, `salida/creditos.txt`

## Lecciones de este video (solo lo no obvio)
- ...

## Cierre (regla del 12-oct-2026)
- [ ] subido y PROGRAMADO en el hueco del canal sin preguntar (regla 20-oct), miniatura y registrado (`canales/<alias>.json`, BITACORA)
- [ ] HALLAZGOS y mejoras documentados en el manual/estilo (ver CLAUDE.md «CIERRE DE VIDEO»)

## Decisiones sin el usuario (31-dic)
- Las 3 tomas 3D se quedan aunque sumen 36 % y la T3 caiga al final: es un short de 60 s y a Edson se le ofreció «mitad gameplay real, mitad 3D» (él dijo que sí). El tope de 30 % está pensado para videos largos; si `chequeo` lo frena, se le pregunta, no se rodea.
- 31-dic 11:50: **b_2 corregida**: decía «wake up outside your house»; gta.wiki y el gameplay (K5QPdfXQjrc 19:46) dicen que despiertas EN tu refugio → «back home». Regrabada; la vieja en voz/_v1. El largo en pausa gta_secretos_leonida dice lo mismo («afuera de tu casa», guion.py:109): corregirlo al retomarlo.
