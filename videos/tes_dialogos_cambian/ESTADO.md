# Los 20 DIÁLOGOS de Skyrim que cambian por lo que HICISTE — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: cronicas_tamriel · meta: **dom 13-dic 12:00 CDMX (18:00Z)** (ciclo 3 d tras tesoros del jue 10-dic) · 17-19 min
- estilo: secuencia_yt de Tamriel (gameplay Skyrim por beat + MG `nucleo/mg_tes.py` + pegatinas) + KIT ATLAS 3D ≤ 30 % cargado al inicio (§R64; base `videos/_atlas_tamriel/` y las capas de `tes_tesoros_escondidos/atlas/`, sin reciclar formas §R58) + CLIPS REALES del NPC que habla (§R69) · voz SOLO el Profeta · OST oficial de Skyrim sin canto → docs: estilo_secuencia_yt.md § Tamriel + § REGLA DE ORO · estilo_atlas3d.md (ENTERO antes de tomas)
- etapa: voz 119/119 (idioma OK) · tiempo · 136 beats · 19:28 · bajando clips
- siguiente: terminar `bajar` (log `_bajar.log`) → `medios` y MIRAR hojas beat por beat (§R69: el NPC que habla) → rehacer los que no lo muestren → OST → efectos.py (tomas Atlas de la sesión atlas-dialogos) → pegatinas/MG (≥ 3 nuevas) → promesas → chequeo

## Sesiones (una sesión, directo al MASTER · «continúa el video tes_dialogos_cambian» retoma aquí)
- 11-dic: arranque. El usuario: «Video de Tamriel para el domingo 13 (no el de Expediente 141). Investiga los temas y hay que iniciar ese video.»
- alias: diálogos, el de los diálogos, Tamriel del 13-dic
- vista previa: UNA toma Atlas de prueba con su visto bueno antes de las demás (§R54)
- leer al empezar: este ESTADO · `investigacion.md` · `canales/formula/cronicas_tamriel.md` § Actualización 11-dic + FÓRMULA VIGENTE 8-dic · receta de pasos = `videos/tes_tesoros_escondidos/ESTADO.md`

## Decisiones del episodio (11-dic-2026)
- Tema = n.º 2 de la fórmula del 8-dic. Por qué: la hipótesis decía «si tesoros (DESCUBRIMIENTO) va a ×5, el siguiente prueba los diálogos»; tesoros lleva **4 421 vistas en ~20 h** (la IA tenía 4 014 a los 4 d) → va camino de ×5. Fuera: KriK ×7,5 / ×8,8 / ×3,3 · Skyrimloji ×3,5 · Vault Boy ×5,4 (todo Shorts: en largo y en español no existe).
- Título: «Los 20 DIÁLOGOS de Skyrim que cambian por lo que HICISTE» (55 car., R08). 20 puestos de ~50 s, cuenta regresiva.
- Filtro R46 en cada puesto: «¿lo vio el jugador normal?» → si sí, fuera. Cada diálogo SE OYE (clip con su audio o cita en pantalla con la frase EN la voz del juego; §R04.10) y se VE el NPC que lo dice (§R69).
- Evitar (R28): diálogos/reacciones ya usados en tes_secretos_40, tes_cosas_nunca, tes_haces_mal, tes_cosas_inutiles, tes_misiones_*, tes_tesoros_escondidos (grep en sus guion.py antes de cerrar la lista).
- Campaña de suscripción: 7 690 subs (11-dic) → 10 000; no repetir «13 de cada 100». Promo de canal propio AL FINAL (R06).
- Comentarios (≤ 10 días al publicar = desde el 3-dic; ninguno ✗; confirmar con `fab.py yt repetidos tes_dialogos_cambian`):
  agradecimientos (con remate): @kurayaxblack557 UgxLjP_VSjD3VWttSaR4AaABAg (volvió a Skyrim por el canal, se pierde en las secundarias) · @benjaminmolina1936 Ugw1aaGXTeHBshMOYCd4AaABAg (comiendo o caminando) · @soltecno1 UgwSEBE9IGFjNnfWR3F4AaABAg (de la lista de tesoros solo halló la espada de la cuchilla) · @Fer-Iglesias-00 Ugzh-fNv8-Vv0llH-Kd4AaABAg («lleno de videos con IA… en tu caso magistralmente. Me suscribo») · @spatandeacero UgyERxyDDHC0dq1dS_94AaABAg (mejoró la edición) · @DanielMeneses-ot9hy UgyDyF5RRSVox8fkfAF4AaABAg (lo sigue desde Face) · reserva: @CesarGarcia-pq9xy (casado con Rigel; DIÁLOGO DE ESPOSA = encaja), @javieraliagaperez110 (gallina en Cauce Boscoso: REACCIÓN de NPC = encaja si no se usó en tesoros)
  críticas con burla (blanco = su lógica, sin groserías): @oldmandan4244 UgyEO1Tq7nAwkR6AY3h4AaABAg (insulto en cadena sin argumento) · @elmagodragon UgxPcwqqUtqmTaMnUpt4AaABAg («te ardes rápido con los comentarios… tú también lo haces mal») · @Dovahkid14 UgzfEhNLVdRWUSSh-Yd4AaABAg («la 18 es falsa», dificultad: VERIFICAR en UESP antes de burlarse) · @rinakawaii4023 (3-dic, caduca 13-dic: solo si no se usó en tesoros)
  correcciones con dato (sin burla si tiene razón): @ApocrifoLeyendas UgxXSsIzLFk3Pj-XpDh4AaABAg (Diadema del Sabio en un tocón junto a la cabaña de Froki: VERIFICAR) · @Draken3558 (Roscrea/Atmora)
  pedidos (broma amable a su favor): @cesarurena189 (esposas de Skyrim) · @locodelcocoenrique.m.b170 (subir rápido de nivel) · @La0rdenXII (tuto de mods) · @Pokethor1 (top 20 roles)
  voz: @mrdakar911 y @Nigr0omante piden las otras voces → se reporta al usuario, no se cambia sola.

## En curso (checkpoint)
- 11-dic 14:20: clips 136/136 revisados 3 veces §R69 (~70 rehechos; tramos fijados a mano en `_rehacer1-4.log`; `FAB_MIN_ALTO=360` para clips del NPC correcto en 360-480p). Aceptados con matiz: 062 (marca TIMENG chica), 087/090/091 (Maven en La Abeja y el Aguijón, mismo vídeo), 112-113 Constance de lejos. OST bajando (`_bajar_ost.py`, 15 pistas nuevas) → `ost_canto` en turno · atlas-dialogos renderiza gancho (35 % = 409 s, último 30 % desde 818 s)

- 11-dic 16:45: p11_1 corregido SIN voz nueva (Muiri vive en Markarth, no en Ventalia: audio recortado, original en `voz/_v1/`); ElevenLabs cuentas 1-4 SIN créditos → nada de regrabar. seleccionar+idioma_voz+tiempo+beats OK (136 beats; 061-065 se movieron ±1 s: 064 re-bajado más largo). OST armado sin voces (`armar_musica_ost.py`). efectos.py escrito (118 FX, 31 SFX) + 1.ª hoja revisada (10 arreglos aplicados). Atlas 7 tomas 199 s (17 %) conectadas (`atlas/_lista.json`); at_gancho re-renderiza (globos). promesas_01-03 + pegatinas_check en revisión · youtube.json listo (ES+EN, 28 fuentes UESP comprobadas). Sigue: hoja 2 → chequeo → video → final → verificar → miniaturas Flow → subir.

- 12-dic 07:45: Atlas 5 tomas corregidas (personaje en su frase ±0,3 s) + gancho con globos separados · miniaturas Flow ES/en-US/pt-BR/ar en `salida/` (v1 Serana, originales en `salida/mini/`) · youtube.json con idiomas en-US/pt-BR/ar (candado §R70 OK) · promesas.md + promesas_01-03 revisadas (OK) · chequeo OK (027/083 franjas recortadas, 054/055 Heimskr de jWq9PZ_PB-0, parodia fuera).
- 12-dic 09:40: ✅ MASTER 19:48 (−14,3 LUFS, verificar OK, CER 0,46 %) · SUBIDO a7o0junj0rM, programado dom 13-dic 12:00 CDMX · miniaturas en-US/pt-BR/ar en Studio (comprobadas) · monetización Activada + mid-roll (comprobado) · publicados + BITACORA. Video CERRADO.

### Animaciones nuevas del hilo (R48) — en `nucleo/mg_tes.py`
dialogo (caja de diálogo con pastilla de CONDICIÓN, frase letra a letra y menú de respuestas con la elegida en oro: 11 usos) · selector (misma escena, distinta frase según raza/voz/momento: Vulwulf, desnudo, escolta, boda orca) · curriculum (la solicitud de Tsun palomeada, tachada, rajada y sellada RECHAZADO) · pasaporte (en el kit; no se usó porque at_p18 ya hace la cédula tachada).

## Atlas (sesión lateral de tomas, 11-dic-2026)
Visto bueno del usuario al gancho en el chat (§R54: «sigue así, tienes mi aprobación con lo de atlas»). Tiempos = `timeline.json` real.
**Total Atlas ≈ 199 s = 17 % de 1168,75 s · 100 % dentro del primer 35 % (< 409 s) · nada después del p15** (§R64).
`atlas/chequeo.py` 0 ERROR por toma (salvo el de efectos.py, abajo) · `repetidos.py` 0 reciclajes (quedan 8 AVISO de hueco 4-6 s).

| Toma | Segundos globales | Frases | ★ |
|---|---|---|---|
| at_gancho | 0,25-40,4 | intro_0 → intro_3 | ondas de rumor con globos y caras; Titus a gris; Ulfric y Galmar → Sovngarde |
| at_p20 | 45,4-81,0 | p20_1 → p20_3 | anillo de 10 razas alrededor de Helgen con Hadvar; flechas a las provincias |
| at_p19 | 109,5-131,1 | p19_1 → p19_2 | pila de monedas contra la raya de 500 (Brynjolf) |
| at_p18 | 180,3-191,5 | p18_3 (de 192,8 a 200 va el MG «pasaporte» del hilo) | cédula NÓRDICO perforada por colmillos → VAMPIRO |
| at_p17 | 204,6-234,0 | p17_1 → p17_3 | el Círculo en anillo de piedra: CURA ×3, zarpazos a Aela, ojos de lobo, lunas |
| at_p16 | 285,4-319,0 | p16_1 → p16_3 | cita de Isran escrita letra a letra; faroles y ruta a Falion en Morthal |
| at_p15 | 332,1-359,7 | p15_1 → p15_3 (hasta «lobo» + 5,6 s) | gota de sangre en Volkihar, cita de Harkon, huellas de lobo |

- mp4 en `atlas/render/<toma>.mp4`; `python videos/tes_dialogos_cambian/atlas/lista_efectos.py` escribe `atlas/_lista.json` ([{id, de, a, mp4}]).
- **efectos.py (hilo director):** copiar el bloque TOMAS de `videos/tes_tesoros_escondidos/efectos.py` (l. ~400-411: lee `atlas/_lista.json`,
  FX `video` abajo de todo, fundido .4 s) → sin eso `cuota.py`/`atlas3d/chequeo.py` dan ERROR y el render sale SIN Atlas.
- Si cambian tiempos de la voz: `python atlas/tomas.py` (lee timeline.json) + `bash atlas/render_lote.sh <tomas>` por turno.py.
- Clips: entre tomas van clips reales (≤ 20 s sin clip en los tramos Atlas largos: p20 35 s y p16 33 s → meter 1 clip corto a la mitad si el ritmo lo pide).

### Animaciones nuevas (R48) — sumadas al kit en `nucleo/atlas3d/atlas.js`
rumor_dlg (ondas de rumor que sueltan globos con cara) · retratos_dlg (medallón de pie que pasa a gris / tachado) · anillo_razas ·
monedas_dlg (pila 3D + umbral + contador) · pasaporte_dlg (cédula perforada + sello) · circulo_lobo (anillo de caras + CURA/zarpazo + lunas) ·
cara_cita (medallón con cita que se escribe letra a letra). chequeo.py cuenta sus momentos (items, marcas, figuras, mordida, tc, lunas, cuenta).

## Falta
- [ ] ~~investigación · guion · voz · seleccionar + idioma_voz · tiempo · búsquedas · clips · OST · SFX · tomas Atlas (≤ 30 %, inicio) · ≥ 3 animaciones nuevas~~ · promesas · citas audibles · chequeo · hoja · miniatura Flow (ES + en-US, pt-BR, ar §R70) · MASTER · verificar · subir y programar dom 13-dic 18:00Z

## Lecciones de este video (solo lo no obvio)
- ...
