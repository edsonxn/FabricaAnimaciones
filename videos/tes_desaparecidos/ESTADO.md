# 15 DESAPARECIDOS de Skyrim que NUNCA fuiste a buscar — ESTADO
- canal: cronicas_tamriel · dom 3-ene-2027 12:07 CDMX (18:07Z); límite del MASTER: sáb 2 en la noche, si no lun 4
- estilo: secuencia yt § Tamriel → docs/estilo_secuencia_yt.md; Atlas 20-30 % al inicio
- etapa: guion ✔ · voz ✔ 99/99 · tiempos ✔ (845,6 s) · efectos ✔ 103 colocados y mirados en su cuadro final · música ✔ · clips y tomas 3D en curso (31-dic 14:50)
- siguiente: clips → tomas Atlas (gancho + 15, 14, 13, 11/10, 8) → `_QUITA` de efectos.py → miniaturas → MASTER

## En curso
**CLIPS Y PEGATINAS (subagente, 31-dic 15:20) — ◐ parcial: 52 de 99 frases con clip visto (4 son solo fondo bajo la tarjeta: p11_4, p7_4, p6_4, p5_4).**
- YouTube: 5 videos bajados (Haming/Froki, Torkild, Glover/Zafiro, Valdr, Firir). La bajada `_bodega.py` la lleva el hilo director: no lanzar otra. Se para sola a los 3 rechazos; sin cookies ni rodeos.
- Orden que más destraba: qJo9TbU63sY · bdmUKclM9TE · Fo9C9xiZghI · V3eTrg0fU8k · 00bGHac-Ndg · BMeWP1AqLCE · SdwLN33OWvE · zJhcHybyGeg · yD9NAzKU2Lc · urzFU81__OE · YiYf9Obxj1A · PBqEp0CVdZ0 · ye94uvQWfOg · 4BxR8hJ6w6I · NQ4eI9ra1do · M-WQSqRlLJA · FlrDYxSkZwU · zn4r_lUYxpE · dsX0lN0yPZM · H9eBD3yOCW8 · cfvaKiAXQyk · ccBQZVpVvAE · LyOt979dv7g · AEgCPjeN77A · 4uplWn0fBBM · ZRfTLoAAiNc. Ya no hacen falta: gXSS0FJz1cU, PRXYAdBaXas, liPz00mF2sk.
- Al bajar cada uno: `_hoja.py <id>` → cambiar en `_plan_clips.py` el «POR MIRAR» por cortes ≤ 4 s → `carril_cpu` con `asignar_clips.py cortar` → `asignar_clips.py hoja` → `seco` → `colocar` (probado con los 111 beats: 53 colocados, 16 a medias, 42 sin nada; se repite tras cada tanda y no coloca un beat con alguna frase sin clip).
- Hechos: `plan_frases.json`, 127 cortes en `bodega/` mirados en `previews/clips_01-04.jpg`, `clips_p13-p12-p3_*` y `clips_disco_01-04.jpg` (las `clips_01-04` traen cortes viejos ya quitados); lo colocado, en `medios_colocados.jpg`; imágenes de respaldo por puesto en `_plan_clips.RESPALDO`.
- Del disco: `medios/_respaldo` de tes_nivel_mal, tes_seguidores_nunca y tes_enemigos_mal = clips DESCARTADOS, cotejados con los medios de esos tres videos (ninguno coincide). Los `medios/scene-NNN` de esos videos NO se usan: ya se publicaron; se quitaron los que había.

| Puesto | Clip visto | Falta (video apuntado, por mirar) |
|---|---|---|
| intro | Helgen con el niño, Haming, a caballo hacia Carrera Blanca, saqueando un cofre | carreta y Alduin (qJo9TbU63sY), Wyndelio, Fjola, Varona |
| 15, 14 | nada | todo: zn4r/H9eB/dsX0 · FlrDYx (Gavilán los cubre de preferencia) |
| 13 Valdr | las 6 frases (Valdr, entrada, un cazador muerto, osa, spriggan, daga) | taberna de Falkreath sin fuente (p13_4 lleva a Valdr de pie); segundo cadáver casi no se distingue |
| 12 Firir | p12_0, 1, 2 y 4 (cadáver, falmer, nota rota) | p12_3 Viejo Hroldan (cfva); p12_5 sin plan |
| 11 Fura | Soledad, Carrera Blanca | Angeline (YiYf), Aldis (ye94) |
| 10 Derkeeto | Cruce de Agua Oscura (Annekke: mismo plano fijo que el video del 28-dic, otros segundos), ganzúas, perro Vigilancia | Derkeeto, foso, cueva por fuera p10_5 (zJhc), Meeko (ZRfT) |
| 9 Isabelle | mapa de Hibernalia, espada vinculada (3,6 s de 12: el resto se repite) | Fo9C |
| 8 Torkild | COMPLETO (mapa, aldea, Wulf, transformación, carta) | — |
| 7 Savela | mapa de Riften | Selveni (SdwL), orfanato (LyOt) |
| 6, 5, 4 | nada (6 y 5: solo fondo de la tarjeta) | bdmU · yD9N/urzF/AEgC (a ciegas) · PBqE/NQ4e/M-WQ/4BxR |
| 2 Varona | Neloth, camino de ceniza a Tel Mithryn | Varona y los tres engendros: V3eT/BMeW/00bG |
| 3 Zafiro | COMPLETO (Zafiro, Glover, sótano, carta, zafiro) | — (de VPfz sigue PROHIBIDO 2:49-3:54) |
| 1 Haming | Haming y Froki en la choza, niño en Helgen, dragón | carreta, Torolf (qJo9), choza por fuera (4upl) |
| campaña, cierre | paisaje, jinete, Fallout 4 (4,7 s de 11: se repite) | choza por fuera, más Fallout 4 |

- PEGATINAS ✔ 56 miradas a mano (`previews/pegatinas_check.jpg`), 8 comentarios (`com_<id>.png`; Lobb0Alpha en dos: `_b` para `cierre_2`), lugares en `pantallas/` (`previews/pantallas_check.jpg`), mapa original `mapas/skyrim.jpg` (8K en `videos/_atlas_tamriel/mapas/skyrim_8k.jpg`).
- Nuevas, recortadas del clip: `nota_rota.png` y `carta_glover.png` (`previews/pegatinas_cartas.jpg`). Sin imagen: Grosta. No existen en el juego: Fura y Savela. **NO usar** `graciano.png` ni `graciano_b.png` (hombre vivo que en Skyrim no sale): `graciano_esqueleto` (p5_2) y `graciano_bloodmoon` (p5_3). Isabelle se ve anciana por error del juego. `espada_vinculada` es un ícono con hacha y espada. Leifnarr, Ari, Niels y Firir son cadáveres, sin cara.

## Animaciones nuevas (R48), en `nucleo/mg_tes_casos.py`
- 6: `caso` (firma: cartel SE BUSCA con sello por puesto) · `hilo` (12, 11, 7) · `anios` (5: 191 rayas) · `diario` (14: 3 399 años) · `gatillo` (2: dos pulsos) · `tablero` (cierre, para captura).
- Revisión sin GPU: `carril_cpu.py … "cd videos/tes_desaparecidos && python _hoja_efectos.py"` → `previews/ef_1-5.jpg` (31-dic 14:47, sin choques). Falta mirarlos sobre los clips reales con `fx hoja`.
- `beats.json` = 111 beats ajustados con `_cortes.py`: NO volver a correr `beats`.
- Música: `armar_musica_ost.py` lee las pistas de `tes_seguidores_nunca` y `tes_enemigos_mal` (no borrar esos `audio/ost`).

## Sesiones
- alias: «continúa el video de los desaparecidos de Skyrim»
- leer al empezar: guion.py, dossier.md (clips con segundos y «No afirmar»)

## Decisiones sin el usuario (§R79)
- Tema: «EVERY Missing Person» despegó ×25 fuera; lista de personajes con nombre = clic en nuestro canal.
- Orden: 13 Valdr, 11 Fura, 10 Derkeeto (el dossier traía otro) para que su comentario caiga después del min 5.
- Savela sí se dice: el diálogo de Selveni la nombra. Que Varona muera por hablarle: una sola fuente, contado tal cual.
- Promo final: Radio Yermo (el comentario de Lobb0Alpha nombra Fallout 4).

## Falta
- [ ] clips · [ ] tomas Atlas + `_QUITA` · [ ] promesas (lista ✔ `_promesas.py`, 60; correrlo con los clips puestos) · [ ] mezcla · [x] miniaturas · [ ] MASTER (✔ `_youtube.py` → `youtube.json` en 5 idiomas: repetirlo tras los clips y tras el render)
- MINIATURAS ✔ (31-dic, Flow Nano Banana 3, 0 puntos; nada subido a YouTube): principal `salida/miniatura.jpg` + `_en` `_pt` `_ar` `_id` · A/B `miniatura_ing/atlas_a.jpg` («15 DESAPARECIDOS») y `atlas_b.jpg` («NO ES UN OSO», Torkild) · ingredientes `miniatura_ing/subir/` · hoja `previews/miniaturas.jpg` · proyecto https://flow.google.com/project/d6fc6570-d9bd-4566-ad7d-282716e11b37
