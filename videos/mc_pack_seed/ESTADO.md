# 10 YEARS Hunting Minecraft's Most Famous Picture — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: mapped_in_blocks · primer 8:00 CDMX que alcance (vie 25 o sáb 26-dic; el hueco del jue 24 no da por la espera del Ajolote)
- estilo: secuencia_yt + Kit Atlas VOXEL ≥ 50 % (§C22) → docs/estilo_atlas3d.md §11 (+ §11.5 del Ajolote cuando la entregue)
- etapa: guion ✔ (93 frases, ~12 min) → voz en turno
- siguiente: guion en inglés con `investigacion.md` → voz Alex → seleccionar → idioma_voz → tiempo

## Decisiones sin el usuario (§R79)
- 23-dic · TEMA: cacería de las SEMILLAS de las imágenes famosas (pack.png, panorama del título…). Motivo con datos: Far Lands = 13 vistas en 2 d vs Herobrine 460 el 1.er día (1 832 a 5 d, casi todo de sugeridos): el canal necesita un término con demanda probada fuera (Wifies «Searching For A World That Doesn't Exist» 33,7 M) + misterio/investigación. Fórmula vigente 23-dic en `canales/formula/mapped_in_blocks.md`.
- 23-dic · Duración 12-15 min (fórmula); Atlas ≥ 50 % en papel ahora, tomas cuando entregue el Ajolote (pedido del usuario vía Tlacuache).
- 23-dic · Animaciones 2D nuevas: el Ajolote está editando `nucleo/mg_mc.py` (añade `rotulo`, `cifra`, `escala`, `corte` al final) → las mías van en un módulo aparte (`nucleo/mg_mc_semillas.py`) y se pasan a mg_mc.py tras su entrega; nada parecido a sus piezas (tarjetas, letreros, transiciones) hasta entonces.

## Animaciones nuevas (R48, ≥ 3; en `nucleo/mg_mc_semillas.py`, se fusionan a mg_mc.py tras la entrega del Ajolote)
1. `busqueda`: barra de BOINC en bloques de esmeralda que recorre 2^48 semillas (revisadas + voluntarios); ALARMA «FOUND IN THE LAST 5%» + la semilla en oro.
2. `embudo`: filtros de la cacería en losas de bloques que se angostan (281,474,976,710,656 → 700,000 → 1).
3. `casilla`: «Create New World» con la casilla vacía; el texto gris se ilumina y se teclea: ES la semilla del 26.4.
4. `pasto`: cuadrícula de pasto con la flecha de su giro; se marcan bloques y sale la coordenada.
Prueba: `previews/mg_semillas_prueba.jpg` ✔ (se lee sobre fondo verde).

## Sesiones
- Tlacuache (`local_b2947d08…`) pidió el video el 23-dic; Ajolote (`local_34bbe53d…`) avisa cuando el kit esté; tomas → Gavilán (`mc-atlas`, `local_e71b0784…`) con toma de prueba y revisor aparte (§R78).
- Retomar: «continúa el video mc_pack_seed».

## En curso (checkpoint)
- ◐ 23-dic: voz → seleccionar → idioma_voz → tiempo en `turno.py` (log `_voz.log`). Investigación ✔ (`investigacion.md`), guion ✔, youtube.json ✔ (EN + es; CAPITULOS tras `tiempo`), 4 animaciones 2D ✔.

## Hecho
- 23-dic: MINIATURAS en Flow (Nano Banana 3, proyecto fa2f4f40… del canal): colina pack.png + cascada + cerdo, Steve con mapa y lupa; EN «1 IN 281 / TRILLION» → `salida/miniatura.jpg`, ES «1 EN 281 / BILLONES» (misma imagen editada) → `salida/miniatura_es.jpg`; originales 2720×1530 `miniatura*_flow.jpg`. Bajadas desde Chrome con fetch + `recibe.py` (sin ventanas). Lista Atlas en papel: `atlas_plan.md` (14 tomas ≈ 414 s ≈ 57 %).
- 23-dic: métricas 90 d + API, fórmula vigente, `fab.py nuevo mc_pack_seed --yt`.

## Falta
- [ ] guion · voz · seleccionar · idioma_voz · tiempo · clips · música (Lyria, sin C418/Lena Raine) · SFX · animaciones 2D (≥ 3 nuevas)
- [ ] miniaturas EN/ES en Flow (curl, sin «Guardar como») · youtube.json · lista de tomas Atlas en papel (≥ 50 %)
- [ ] (tras el Ajolote) tomas con Gavilán · fx · chequeo · MASTER · verificar · subir y programar · doblaje ES · Studio (clic del usuario)
