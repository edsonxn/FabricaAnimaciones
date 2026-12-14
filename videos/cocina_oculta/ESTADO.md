# 10 cosas de tu COCINA y para qué sirven REALMENTE — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. Actualízalo al terminar cada sesión. -->
- canal: kuriox · publicar dom 13-dic-2026 14:00 CDMX (20:00Z), hueco del calendario; sin monetización (pronto)
- estilo: PLANO de la goma (`nucleo/mg_estuche.py`, mano rehecha 11-dic) + kit de cocina nuevo + clips reales (secuencia_yt sin sufijo) → docs/estilo_secuencia_yt.md · canales/formula/kuriox.md § FÓRMULA VIGENTE 11-dic
- etapa: voz
- siguiente: leer docs/voz.md → `python fab.py cocina_oculta voz` → `turno.py --yo cocina_oculta "fab.py cocina_oculta seleccionar"` → `nucleo/idioma_voz.py` → `tiempo`

## Sesiones
- alias: «el de la cocina», «cocina oculta», «la cocina de Kuriox»
- vista previa: ninguna (directo al MASTER, regla 5-nov)
- leer al empezar: este ESTADO + `canales/formula/kuriox.md` § 11-dic + `videos/_investigacion/kuriox_cocina_candidatos.md`

## Decisiones del episodio
- 11-dic: el usuario reactivó Kuriox como canal ACTIVO (pronto monetiza) y eligió «cocina oculta» entre 3 (investigar-video R45).
- 10 objetos (17 de 23 pasaron el filtro §R46; pizza fuera por no ser «de la cocina» → tijeras): mica del microondas (gancho) → tapón de la licuadora → chaira → cajón de verduras → (suscripción) → triángulo del táper → botón del frasco → agujerito del refri → tijeras → tapón de la olla exprés → termopar de la perilla (lo mejor al final).
- Guion 1629 palabras ≈ 10,8 min (fórmula 6-9; los de 7-10 rinden ×1,5): cada objeto cierra su revelación, respuesta del gancho a los ~45 s.
- Voz Marto (ojGau167OE7nUATM1xDa) como utiles_escolares; música Lyria (primero `biblioteca sugerir`).
- Comentarios: 5 agradecimientos (elimpostor, forkenskummeL, danielillo673, migueldossetti5928, RubenSerranoCHEK) + 3 burlas (mariogallo3614 en microondas, FernandoRamirez-sg9ll en chaira, alejandrovega7660 en triángulo; su «joder» tapado en pantalla). `yt repetidos` OK. ManuelJordan317 y jdas8513 guardados para «tinta borrable».
- Matiz de rigor: el termopar «en muchas cocinas», nunca «obligatorio».

## En curso (checkpoint)
- 11-dic 16:10: voz Marto HECHA (83/83 tomas; CER_MAX_POR_FRASE para 6 que Whisper escribe distinto), `tiempo` = 614,4 s. Beats 82 + `busquedas.json` + clips bajados y revisados en `previews/medios_0*.jpg`; rehechos 010 (mica quemada T9bR2pHtxm4@20), 012, 021 (chaira GoZfMIXDTP8@40), 040, 041 (códigos M3HmRVrCL5A@40), 053, 065, 067 (termopar k35zeK80UFo@2), 071 (leche Ypl75DRAb2I@10, lleva subtítulo «wooden spoon»: recorte o tapado), 074. `efectos.py` escrito (16 pantallas del kit ≈ 57 %, 8 tarjetas, 4 rótulos, 13 SFX). `promesas.md` hecho. Música: `audio/musica.wav` (lyria_1+2 encadenadas con fundido; Lyria da ~3 min). Miniaturas ES + en-US/pt-BR/ru/ar en `salida/` (Flow, proyecto «Dec 11 - 15:55»; `prompt_miniatura.md`); youtube.json con los 4 idiomas y capítulos. OCR hecho (solo marcas de producto a la vista; recorte_por 011/080). `fx hoja` revisado ×3: etiquetas subidas para que la cámara no las saque. ElevenLabs SIN créditos (cuenta 4 = 5; 1-3 = 0) → SFX: pop/sello/chispas/clic copiados de la biblioteca (tequisquiapan, mpm_nescafe, estres_cuerpo, jchn dengue) y silbido/vapor/gas/metal sintetizados con numpy (scratchpad sinte_sfx.py). fx + mezcla HECHOS; hoja de promesas (previews/promesas_01-04.jpg, script en scratchpad hoja_promesas.py) revisada: rehechos 010 (mica quemada, sin clip de chispas reales tras 5 fuentes), 047 (desagüe jki6tuf2u9A@17 + recorte), 041 (relleno ButLI9WGx28@40 + recorte). chequeo OK. MASTER 18:07 (388 MB, 10:14); verificar: congelado 241-243.7 = cuadro final de pantalla verduras (< 3 s, se queda); marca PartSelect en scene-033 → recorte_por 0.08 abajo. SFX citados medidos en audio/fx.wav (chispas 71.2, clic 316.4 y 341.2, silbido 433.1, vapor, gas) + previews/citas_audio.mp3. Tramo 243-247.5 rehecho (sin PartSelect), final + verificar OK. ✔ SUBIDO 11-dic 18:25: https://youtu.be/RVJOHxVJ3Vk privado, se publica dom 13-dic 14:00 CDMX; idiomas ar/en-US/pt-BR/ru con título, descripción y miniatura (Studio, `yt miniatura_idioma` = 0 pendientes).

## Lecciones (cocina_oculta)
- Miniaturas por idioma desde archivo local sin Flow: servidor http mínimo en 127.0.0.1 (puerto libre; 8765 está ocupado) que entrega una página que pone las 4 imágenes en `window.name`, y navegar la MISMA pestaña a Studio > Idiomas (fetch directo a localhost desde Studio lo bloquea la CSP; file:// no sirve en el navegador integrado).
- ElevenLabs sin créditos en las 4 cuentas: SFX de la biblioteca de otros videos + sintetizados con numpy (`sfx/<nombre>.mp3` existente = fx no llama a la API).
- Cámara que respira (+5 %) corta rótulos con y ≥ ~940: colocarlos en y ≤ 900 desde el principio.
- Revisar marcas de agua de tiendas (RepairClinic, PartSelect) en la hoja de detectores además del OCR.
- Sigue: recorte_por según OCR → `fx` (SFX) → `mezcla` → `FAB_FX_FINAL=1 fx hoja` → `chequeo` → `video`/`final` → `verificar` → citas con Whisper → `yt subir … --publicar 2026-12-13T20:00:00Z`.

## Animaciones nuevas (R48; todas en `nucleo/mg_cocina.py`, marcas m[i] en el docstring de cada una)
- esc_intro: microondas abierto, la mano señala «¿CARTÓN?», lo agarra, sello EL ERROR MÁS CARO, adelanto con tapón/chaira/frasco y la perilla con llama.
- esc_microondas (GANCHO): la mica se abre en láminas → corte en plano azul: magnetrón, guía de ondas y ondas que cruzan la mica; la salsa salpica y se pega; la mica sale volando → grasa al túnel → chispas; «¡NO LA QUITES!».
- esc_chaira: filo al microscopio que se dobla y la chaira lo endereza; gastado = no cambia y entra la piedra.
- esc_perilla: corte del quemador: chispero vs termopar, corriente al imán, válvula abierta, contador, la leche apaga la llama, el gas se corta solo (medidor de mV).
- esc_licuadora (vasito de 60 ml + vapor), esc_verduras (humedad + etileno + lechuga que se pudre), esc_triangulo (7 códigos + flechas → macizo 2013), esc_frasco (aire adentro/afuera + ¡CLIC!), esc_agujero (desagüe → bandeja del motor → evapora / charco), esc_tijeras (abre frascos, nuez, muesca, se desarman), esc_olla (espuma tapa la válvula, el tapón sale disparado).

## Falta
- [ ] voz → seleccionar → idioma_voz → tiempo
- [ ] beats → busquedas → bajar → medios (hojas) → texto_clips; cada objeto con SU clip (§R69)
- [ ] kit de cocina plano (≥ 3 animaciones nuevas) + efectos.py con tarjetas de comentarios + promesas.md
- [ ] música Lyria, SFX, mezcla; citas con Whisper
- [ ] miniatura Flow (+ en-US, pt-BR, ar si aplica §R70); chequeo; video/final; verificar; avisar
- [ ] yt subir … private --publicar 2026-12-13T20:00:00Z; panel/publicados/BITACORA; lecciones; commit

## Lecciones (solo lo no obvio)
- 11-dic: la `mano()` vieja de mg_estuche eran bloques; rehecha con siluetas Catmull-Rom (`_suave`), sombreado plano dentro del contorno (`_encoge`) y dedos con pliegue. La mano que señala con el índice CENTRADO se leía como seña grosera: el índice va en el borde (☝).

## Lección 14-dic-2026 (§R74)
- 5 de 8 tarjetas de comentarios salieron CRUZADAS en el video publicado (la voz dice «Mario nos preguntó» y sale la de Fernando; Fernando↔Mario, El Impostor→Miguel, Miguel→Rubén, Rubén→El Impostor). Los ids se pegaron en orden sin cotejar autor. Desde hoy lo frena `candados_entrega.comentarios` (chequeo/verificar/yt subir).
