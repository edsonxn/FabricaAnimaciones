# ORO al 60 en WoW Forever — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_warcraft · **mié 9-dic-2026 09:00 CDMX (2026-12-09T15:00:00Z)** · Overgear campaña 3, integración 4: http://overgear.s.gy/CRONICAS/9 · CRONICAS10
- estilo: secuencia_yt + KIT ATLAS 3D (≥ 50 % del tiempo en tomas de mapa, el usuario 5-dic) → docs: docs/estilo_secuencia_yt.md · docs/estilo_atlas3d.md (leer ENTERO antes de diseñar tomas) · copiar de `videos/wow_bandas_9dic/`
- etapa: ✅ voz + tiempo (28:31) · lo pesado el mar 8 (5-dic, cuota semanal al 96 %: hoy SOLO lo ligero; lo pesado el mar 8 tras el reinicio de las 11:59 CDMX)
- siguiente: mar 8: coordenadas Wowhead + diseño de las 12 tomas Atlas largas (bloques en el docstring de guion.py) → clips en segundo plano → efectos

## Sesiones
- alias: «el video de Warcraft del 9 de diciembre», «oro al 60»
- vista previa: ninguna (directo al MASTER)
- leer al empezar: este ESTADO.md · `videos/_investigacion_wow_oro_60.md` · `canales/formula/cronicas_warcraft.md` § FÓRMULA VIGENTE (2-dic) · docs/estilo_atlas3d.md

## Decisiones del episodio (5-dic, el usuario)
- Duración ≥ 24 min · ≥ 50 % Atlas 3D → **tomas LARGAS (~12 de ~60 s)** en vez de ~24 cortas (elegido por él tras el aviso: Bandas = 404 s de Atlas en 13 tomas y 3 días; aquí ~21 h entre el reinicio y la publicación).
- Tema: **ORO AL 60** (montura épica + consumibles de las bandas que abren el 9-dic). Él dudó de «mazmorras por nivel»: lo que funciona son guías de oro y de leveleo (ORO 39 mil, RUTA 38 mil, FARMEOS 15 mil/1 d). Riesgo aceptado: 3.er video de oro en ~3 semanas.
- Voces: como Bandas del 5-dic = Profeta 75 % / Remy Eleven 25 % en bloques (sin Humano: ya explicó el cambio en Bandas).
- Rutas de farmeo sobre el mapa = el esqueleto de las tomas Atlas; cada farmeo con zona y coordenadas de Wowhead (la investigación NO trae x,y: sacarlas el martes al diseñar tomas).
- Rigor: casi todo el farmeo al 60 es del juego original SIN confirmar en Forever → la voz no da oro/hora como hecho de Forever; cifras solo «estimación» con fuente; confirmados: montura (equitación 1 000 g + ~200 g la épica, Method.gg 21-oct; paladín/brujo gratis, hotfix 25-nov), tope 5 mazmorras/h (20-nov), hotfix 1-dic (+10 % daño en mazmorras 50+, +20 % mundo; botín Jarien y Sothos al grupo).

## En curso (checkpoint)
- ◐ 5-dic: investigación hecha (`videos/_investigacion_wow_oro_60.md`, subagente Sonnet). ✅ `guion.py` (subagente Opus): «ORO al 60 en WoW Forever: 15 FARMEOS para tu ÉPICA», 28 escenas, 151 frases, 4 203 palabras (Profeta 76 % / Remy 24 %: fer_1 fer_2 tue_1 strat_1 nofun_1 nofun_2), ~27 min; 12 bloques de mapa (sil_1 sil_3 ung_1 fer_1 tue_1 cuna_1 cuna_3 peste_1 strat_1 oeste_1 est_1 roca_1) con rutas en el docstring; «tela rúnica» (esMX) en vez de «paño rúnico»; `yt repetidos` OK. Lore puesto fuera de la investigación (revisar): Capilla de la Esperanza de la Luz, Crestagrana, Eldre'Thalas, vuelo del Refugio del Alguacil (Un'Goro), Arthas en Stratholme. ✅ voz 151/151 (1 596 s de voz; línea de tiempo 1 711 s = 28:31), `idioma_voz` OK, `tiempo` OK. 22 frases aprobadas con CER/TAIL_MAX_POR_FRASE tras revisar la transcripción a mano (nombres + el Profeta habla hasta el final); reescritas por sonar a inglés: intro_4/sil_1_5 («en esta versión»), sil_1_2, oeste_1_2, peste_2_3 (sin «The Blumer»); nofun_2_0 «hace poco» (Whisper oía «una semana»). ~4 700 créditos ElevenLabs (saldo ≈ 60 900). ✅ 5-dic noche: música OST (`musica_wow.py`, 16 tramos con tema por zona: Un'Goro, Peste del Oeste, Roca Negra bajados; `fab.py musica` OK, Overgear 305-397,5 s con musica_promo; `aparta` pendiente hasta tener `ambiente_por`) · `beats` 199 · `busquedas.json` (subagente Sonnet; dudosos: 007/106-110 transmutar, 180-181, 073/078/080, 175-177, 191-192, 132-135) · ✅ `bajar` 199/199; revisión de hojas (subagente Sonnet): 60 rechazados (retail/TBC/SoD, webcams, tablas y rótulos encima; 196/199 = TBC) con búsquedas nuevas en `busquedas.json` → ⏳ `bajar <60> --rehacer` + `medios` + `texto_clips` (logs `_bajar2.log`, `_texto.log`); al terminar, mirar las hojas de los rehechos. Comentarios candidatos: gracias @jorgesolersillero-bv1td @javicarrillo4594 @alexanderherrera8682 @Kaizerola @theblumer9688 · burla @españoleitorT1000 @srperiss (@rukiv0130 puede tener razón: tratar con cuidado) · antes de usar: `yt comentario <id>`.

- ◐ 5-dic noche (tramo de prueba 0-180 s, pedido del usuario: «los primeros 2-3 minutos renderizados por Rayo, ver el Kit Atlas funcionando»): ✅ `bajar` + `medios` (scene-010 = copia de la 015; scene-008 recortada) · ✅ toma Atlas **sil_1** (85-167,5 s, subagente): `atlas/tomas.py`, `atlas/render/sil_1.mp4`, hoja `previews/atlas_sil_1.jpg`, chequeo 0 ERROR/0 AVISO, 5 ★ (nidadas, Fuerte con luz, láminas de botín, ráfaga de arena, campamentos morado→rojo); campamentos y encaje de Silithus aproximados · ✅ `efectos.py` 0-180 (intro + sil_1 con 2 ventanas de clip W1 111,9-117,5 y W2 141,2-145 + inicio de sil_2) · ✅ `fx` + `mezcla` (0 SFX aún) · ⏳ `video --hasta 180.4` (log `_video180.log`) → Rayo. Faltan en el tramo: tarjeta con CARA del cultista (no hay `caras/`), íconos 2D de vendedor. **La scene-018 es retail: nunca en ventana.** · ✅ `texto_clips`: 28/199 con texto (`previews/texto_clips.json`; recortes sugeridos en `_texto.log`); mar 8: aplicar recortes y `bajar 5,35,40,89,109,126,130,198 --rehacer` (la 005 = nombres de jugador > 45 % del alto, está en la intro).

## Animaciones nuevas (§R48)
- `M.factura` (mg_wow): la cuenta de 1 200 de oro que se va llenando línea por línea (intro f0).
- `M.transmuta` (mg_wow): transmutación con 5 marcas sincronizadas a la voz (intro f4).
- [ ] tercera: pendiente para el mar 8.

## Falta
- [x] guion · [x] voz · [x] tiempo (28:31) · [ ] coordenadas + diseño de ~12 tomas Atlas largas (mar 8) · [◐] clips · [x] música · [ ] efectos · [ ] miniatura Flow · [ ] chequeo · [ ] render · [ ] verificar · [ ] subir --publicar 2026-12-09T15:00:00Z · [ ] monetización
