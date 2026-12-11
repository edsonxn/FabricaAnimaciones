# 15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_tamriel · meta: lo antes posible, ciclo 3 d a las 12:00 CDMX (18:00Z; canal ATRASADO desde el lun 7-dic) → objetivo jue 10-dic 12:00 CDMX si la GPU se libera (Warcraft manda) · 17-19 min
- estilo: secuencia_yt de Tamriel (gameplay Skyrim por beat + MG `nucleo/mg_tes.py` + pegatinas) + **KIT ATLAS 3D ≤ 30 % del video** (pedido del usuario 8-dic; base `videos/_atlas_tamriel/`: papel original UESP, losa de comarca con glow, diorama solo donde haga falta, figuras = medallones con CARA) + CLIPS REALES (U13) · voz SOLO el Profeta · OST oficial de Skyrim sin canto → docs: estilo_secuencia_yt.md § Tamriel + § REGLA DE ORO · estilo_atlas3d.md (§1, §6, §10; ENTERO antes de diseñar tomas)
- etapa: voz hecha (sin seleccionar) · guion v1 8-dic, 2 622 palabras, 119 frases, 17,9 min de habla
- siguiente (CON GPU LIBRE, tras Warcraft): `seleccionar` → `python nucleo/idioma_voz.py tes_tesoros_escondidos` → `tiempo` → `python _busquedas.py` (ya escrito, 119 búsquedas = 119 frases) → `bajar` → `medios` (mirar hojas) → Atlas (leer estilo_atlas3d.md ENTERO; 1 toma de prueba con su OK)

## Sesiones (una sesión, directo al MASTER salvo la GPU · «continúa el video tes_tesoros_escondidos» retoma aquí)
- 9-dic (un hilo, ~10:30-16:45): seleccionar → clips → mezcla → Atlas en sesión aparte (atlas-tesoros, OK del usuario al gancho) → render paralelo → 1.er MASTER SIN Atlas (efectos.py no declaraba las tomas) → bloque TOMAS + clip de Bern sin congelado → `rehacer_tramos` de 15 rangos (230 s en 1,5 min) → final + verificar → subido y programado. Arreglos de núcleo: `rehacer_tramos.py` (cuenta los cuadros reales: video_paralelo deja int(total·30)), `video_paralelo.py` (no se cae si un tramo está en uso), `atlas3d/cuota.py` (ERROR si efectos.py no mete las tomas), `youtube.py` (la descripción final se mide en BYTES, tope 5000). **Video CERRADO** (queda solo `limpiar` tras su visto bueno).
- 8-dic noche: arranque. El usuario: «adelanta lo atrasado sin quitarle CPU/GPU a Warcraft» → «empecemos con Tamriel, Atlas máx. 30 %, con las reglas de oro».
- alias: tesoros escondidos, el de los tesoros, Tamriel del 10-dic
- vista previa: UNA toma Atlas de prueba con su visto bueno antes de las demás (§R54)
- leer al empezar: este ESTADO · `investigacion.md` · `canales/formula/cronicas_tamriel.md` § FÓRMULA VIGENTE 8-dic · `videos/_atlas_tamriel/ESTADO.md` · receta de pasos = `videos/tes_haces_mal/ESTADO.md`

## Decisiones del episodio (8-dic-2026)
- Tema: elegido por el usuario el 3-dic (no se empezó) y confirmado por la investigación R45 del 8-dic (recomendado 1 de 3). Ref. nuestra: PIERDES ×8,4, 40 SECRETOS ×4,9 (54,8 % visto); fuera: KriK ×5,9/×4,2/×3,5, UltraConner ×3,9, Skyrimloji ×20,5 (todo Shorts: en largo y en español no existe).
- Título: «15 tesoros ESCONDIDOS de Skyrim que NUNCA encontraste» (53 car., R08). 15 puestos de ~65 s, cuenta regresiva.
- Atlas ≤ 30 % (≈ 5-5:30 min de 17-19): mapa para UBICAR cada tesoro (comarca → punto) y luego clip real de cómo se llega. Sin minis 3D (Skyrim no tiene wow.export; dicho al usuario el 8-dic): medallones con cara + capas propias ★.
- Evitar (R28): todo lo de tes_pierdes_siempre (Nahkriin, Corona dentada, stalhrim…), tes_secretos_40, tes_armas_poderosas, tes_armaduras_poderosas.
- Campaña de suscripción: 7 590 subs (métricas 8-dic) → 10 000; 86,6 % de vistas de NO suscritos (13 de cada 100 ya se usó en tes_haces_mal: decirlo de otra forma). Promo de canal propio AL FINAL (R06).
- Comentarios (≤ 10 días al publicar; ninguno usado; confirmar con `fab.py yt repetidos tes_tesoros_escondidos`):
  agradecimientos: @javieraliagaperez110 UgxgbITXVuf4WbGpJX94AaABAg (8-dic, gallina en Cauce Boscoso, «eran vegetarianos») · @juancarloshermosillo3510 UgzA2haUqm758r3BX9l4AaABAg (6-dic, «Soy nuevo y jugando añoooos») · @fabrizio917 Ugxu9bnMOeJmatA_0pF4AaABAg (6-dic, «anulación de haters y elevación de lovers») · @Manyacds-c4p UgypWl9mHQivGB3k_QV4AaABAg (2-dic, «encontré oro… gracias algoritmo»; caduca 12-dic) · @dantestone546 UgyCye1v1Fhg8HhvfrR4AaABAg (9-dic UTC, novato, pide guía de mods) · @marcoadasmecruz795 UgyreuWIJ5if5EHEkNh4AaABAg (6-dic) · reserva: @Teenaged-h3r Ugyn89IKLLFV85Nhhfl4AaABAg («Un spriggan mató a mi lidya»), @carolinaperez2034 UgxWp5dPZyg6nuEVmwV4AaABAg (gigantes), @mikami66-99 UgxfI-W9tSfaUVuNA3V4AaABAg
  críticas con burla (blanco = su lógica): @rinakawaii4023 Ugy0ar1W8T1QAZ2ONKN4AaABAg (3-dic, «canal de 💩… ni un miligramo de criterio») · @edatronash1903 UgzVVN7bJ0ObOS4Xmbh4AaABAg (2-dic, «te equivocaste» con el encantamiento: VERIFICAR en UESP antes; @DarganLord27 dijo lo mismo, se contesta UNA vez) · @juanpexlou2581 UgyPscOlWJmSo0uGa_F4AaABAg (2-dic, «Cansa tanta IA»; no repetir la respuesta de siempre)
  pedidos (broma amable a su favor): @titomedeii7435 UgzxmXUCwMJYIUJxuRt4AaABAg («faltan capítulos de crónicas») · @StampidaSao UgyfngBaahGLRCr3UOt4AaABAg (misiones perdibles) · @pacholenycocusulew3631 (recompensas que se nivelan)

- ⚠ ya subido: solo si el usuario lo pide (10-dic, regla §R69 «cada ítem muestra lo que se narra»): auditoría beat por beat en `docs/auditoria_r69_10dic.md` § tes_tesoros_escondidos: cambiar con `bajar <scene> --rehacer --url … --desde …` los beats donde no se ve el ítem nombrado.
## Falta
- [x] guion · voz 119/119 · idioma · tiempo · 133 clips · OST · SFX · 14 tomas Atlas (14 %, al inicio) · ≥ 3 animaciones nuevas · promesas 44/44 · chequeo · hoja · miniatura Flow
- [x] MASTER (19:25, 9-dic 16:27) + `verificar` (CER 0,6 %, desfase 21 ms, promesas y citas OK; avisos aceptados: fundido a la pantalla final, acertijo de Kagrumez sobre fondo oscuro, marco de la pantalla final)
- [x] SUBIDO https://youtu.be/0PBe7kC5GBM privado → jue 10-dic 12:00 CDMX · .srt · miniatura · Anuncios ACTIVADOS + cuestionario («Adecuado para anuncios») · publicados + BITACORA · liviano 720p por Rayo (buzón)
- [x] Studio (17:25): mid-roll marcado + `yt monetizado` (0 pendientes) · pantalla final 19:05-19:25 = «Mejor opción» sobre RECOMENDADO, «SKYRIM con IA» sobre VIDEO ANTERIOR, Suscribirse arriba-izq., canal Runa Caída arriba-der. («Todo Elden Ring, con la misma receta»). Ojo: con los 4 elementos los videos tapan ~40 % de arriba de los letreros del clip de salida (Studio no deja achicarlos ni pegarlos más a los círculos); la plantilla importada del video anterior tapaba el «GRACIAS POR VER»
- [ ] tras aprobarlo: `python fab.py tes_tesoros_escondidos limpiar` (tramos y segmentos)

## Animaciones nuevas (R48) — propuestas del guion (8-dic), cada una UNA vez en el video (R58)
HECHAS 9-dic en `nucleo/mg_tes.py` (índice del módulo § tes_tesoros_escondidos) y usadas una vez cada una en `efectos.py`:
- ★ `ficha_oculta` (p10, Espina sangrienta): ficha del inventario; un barrido rojo destapa «DRENA SALUD» y sello «NO LO DICE».
- ★ `diario` (p8): pergamino escrito a mano, resaltador línea a línea con la voz; al final la página se corre y sale el corte de la mina (cascada, flecha que la cruza, nicho con 3 vetas y el cráneo de Bern).
- ★ `bendicion` (p3): anillo de 5 tramos alrededor del Arco de cristal del príncipe ciervo; contador 0/80 presas con muescas y +5 → +25 de salud y aguante. (El «reloj de medianoche» quedó en `agenda` del kit, con cambios: un solo tramo 0-5 h y remate «DE DÍA, VACÍO».)
- ★ `cerradura` (p5): pedestal de 5 huecos, 2 + 2 gemas que rebotan y brillan, el quinto con «?», 3 arenas que se encienden y la reja que se abre. Va FUERA del Atlas (746,7-766,6): la toma at_p5 debe acabar en 746,5.
- ★ `cortina` (p1): niebla que cruza la foto y deja la gruta de Emboscada nocturna (más fría), con aspa roja donde estaba la espada.
Del kit, con cambios: legajo (carta del padre, nota del calcinado, Raleth, Escrito de Bolar), cadena (orden de las 5 escuelas), receta (desencantar el hacha), contadores (30 días), rejilla (9 de 10), bifurcacion (robar o meter un arma), agenda (Falas).

- ★ Atlas (sesión atlas-tesoros): `equis_tesoro` (X de mapa del tesoro a pincel), `pilares_t6` (pilares con serpiente/ballena/águila que giran), pinos y choza de tinta; tabla completa de formas por toma en `atlas/formas_3d.md`.
## Lecciones de este video (solo lo no obvio)
- **Clip de salida vs pantalla final (9-dic):** con 4 elementos (2 videos + suscribirse + canal) los videos de Studio no se achican más y tapaban los letreros del clip de Tamriel → letreros bajados 76 px en `pantallas_finales/cronicas_tamriel.mp4` (aplica desde el siguiente video; este ya salió con los viejos). Acomodo en `docs/estilo_secuencia_yt.md` § CANAL HERMANO, paso 5.
- **Atlas entregado ≠ Atlas en el render (9-dic):** la sesión de tomas deja `atlas/_lista.json`; el hilo debe declararlas en `efectos.py` como FX `video` (bloque TOMAS). La cuota del chequeo salía OK igual; desde hoy `cuota.py` da ERROR si faltan. Mirar SIEMPRE un cuadro del MASTER dentro de una ventana Atlas.
- ...
