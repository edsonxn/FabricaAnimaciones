# mpm_ferrero — «Así se FABRICA el Ferrero Rocher que regalas en NAVIDAD» (Mil por Minuto, 5.º video del canal) — ESTADO
<!-- Máx. 60 líneas. Las 4 primeras viñetas las lee `python fab.py estado`. -->
- canal: mil_por_minuto · ATRASADO (tocaba el 9-dic; ciclo 4 d tras Monster 5-dic) → meta FIJA (10-dic, pedida por el usuario): **VIERNES 11-dic 15:00 CDMX = 2026-12-11T21:00:00Z** (el «vie 12-dic» era sábado; prioridad en la fila de GPU en `nucleo/datos/maquina/prioridad.json` hasta esa hora; Navidad: nunca después del ~18-dic)
- estilo: SECUENCIA YT + `nucleo/mg_planta.py` (plano + contador) + `nucleo/mg_docu.py` + escenas 3D `nucleo/fabrica3d.py` → `canales/formula/mil_por_minuto.md` § FÓRMULA VIGENTE 10-dic · modelo `videos/mpm_monster/`
- etapa: ◐ PRODUCCIÓN (tiempo 934,4 s · 125 beats · música · mapas · kit) · siguiente = clips + 3D + efectos
- siguiente: `python fab.py mpm_ferrero tiempo` (libre, sin fila) → beats/búsquedas/bajar (metraje: investigacion.md §8, NO usar la lista de IA) ∥ 3D «bombón» + animaciones 38-41 → efectos → chequeo → render (GPU por `turno.py`) · ✔ precio de la caja de 32 en Costco: $389 (10-dic), cuadra con la voz (negocio_11)

## Sesiones
- alias: «el de Ferrero», «el siguiente de Mil por Minuto», «mpm_ferrero»
- vista previa: ninguna (regla 5-nov: una sesión, directo al MASTER)
- leer al empezar: este ESTADO, `investigacion.md`, `canales/formula/mil_por_minuto.md` § FÓRMULA VIGENTE (10-dic), `videos/mpm_monster/ESTADO.md` (lecciones de metraje)
- 10-dic (1): R45 (`yt metricas` 90 d + flujo investigar-video) → 3 temas; tele apagada y sin respuesta en el chat → Claude eligió Ferrero (§R66) · `fab.py nuevo mpm_ferrero --yt --titulo …` · investigación con fuentes (subagente Opus) · guion · voz · seleccionar (2 pasadas: umbrales por frase para «Rocher»→«Roche» de Whisper y la cola de la trivia) · idioma_voz OK. Se paró en la voz a propósito: los otros 2 videos en obra (er_midra_atrocidades, wow_raros_20_50) tienen la GPU. Para retomar: «continúa el video mpm_ferrero».

## Decisiones (Claude, 10-dic-2026)
- Tema: Ferrero Rocher, no Vicks (×2290 fuera, pero en un canal de 6 mil subs como el ×1647 que eligió Monster y dio 106 vistas; poco metraje real de planta y mitos médicos delicados). Ferrero: temporada (Mundo Fábricas ×98), golosina como Takis (×2,69, el mejor nuestro), metraje de planta abundante.
- Variable que se prueba (UNA): temporada navideña. Lo demás igual a Takis/Coca-Cola: título «Así se FABRICA…», 14-16 min, 15:00 CDMX. En `publicados`: `prueba: "temporada navideña"`.
- Cifra de producción SOLO con fuente y año (nunca los «40 millones» del competidor).
- Comentarios: solo 1 en 21 días (@argomcia6405, 3-dic, en Nescafé: «el problema real está en los contratos, no en la nota»). Va como tarjeta en la parte de la avellana; sin críticas reales → sin burla (§R18, 5-dic). Caduca el 13-dic: si el video sale después, se quita esa frase (es la ÚLTIMA de su escena para no mover índices).

## Animaciones nuevas (R48) — propuestas en el guion, se programan en `efectos` (detalle por frase en `promesas.md`)
- 38 `capas`: el Rocher en corte que se separa en sus 5 partes (gancho intro_0 y vuelve en mitos_1 contando 1-5) — GANCHO = la mejor animación
- 39 `calendario`: 12 meses; oct-dic se llenan hasta el 61 % y jun-ago se tachan con un termómetro que sube (intro_1-2, temporada)
- 40 `piramide`: pirámide de bombones que se apila con la producción del día (24 M) y el logo «Mil por Minuto ×17» (proceso_2_10-12)
- 41 `patente`: el dibujo de la patente se CONSTRUYE (placa con huecos → hoja de medias esferas → cierre) antes del 3D (proceso_7-8)
- 3D: `fabrica3d.py` producto nuevo «bombón» (hoja de barquillo → crema → avellana → cierre → baño), rótulo RECONSTRUCCIÓN

## En curso
- 20:25 ✅ SUBIDO https://youtu.be/JOooXb09wpE · privado, PROGRAMADO vie 11-dic 15:00 CDMX (2026-12-11T21:00Z) · título+descripción EN por API ✔ · miniatura ES ✔ · .srt ✔ · registrado en canales/mil_por_minuto.json y BITACORA · MASTER 811 MB (render 22 min + parche de 3 tramos: «ASC code» del anuncio en 023/125 recortado, Bloomington sin tapar el contador) · verificar: CER 0,1 %, sin negros/congelados/franjas, promesas y citas OK · ✔ miniatura EN subida el 11-dic (desde la sesión de asteroides_tocados): la celda de la tabla nunca ofrece «Añadir», hay que pulsar «Inglés» → Detalles > Miniatura > Añadir; misma imagen que `salida/miniatura_en.jpg` (sacada de su proyecto de Flow, 4 zonas idénticas), comprobada tras recargar (receta: `docs/publicacion.md` § idiomas) · No monetizado (canal sin YPP)
- 19:42 ▶ render del MASTER en la fila CON las 5 tomas Atlas ya corregidas (alba/gancho/turquia re-renderizadas 19:40; chequeo 0 ERROR, cuota 7 %) → no hace falta parchar tramos · luego final → verificar → citas → subir vie 11-dic 15:00
- 19:35 ✔ chequeo (solo faltaba la hoja de promesas → `_promesas.py` → previews/promesas_01-06, 69 cuadros mirados por subagente) · ✔ 3 pasadas de revisión de fx hoja: sin vitral/estampilla en pegatinas (cabeza), recortes de cara gianduja/luis_miguel, kinder_barra, logo 167 s, barras plantas, «CASI $1,000», 12.5 g sin encimarse · recorte_por scene-062 (franjas) · ✔ youtube.json con idiomas.en (título 52 car.) + `salida/miniatura_en.jpg` (Flow, «HOW IT'S MADE») · ◐ Atlas: re-render de alba/gancho/turquia (letreros cortados) → luego promesas otra vez + video/final
- 19:40 ✔ fx (SFX hechos; arreglado `calendario` de mg_planta con barras < 14 px) · ✔ mezcla −14.1 LUFS · revisión fx_01-09 (subagente): 15 arreglos aplicados (caras tapadas 108/167/602 s, Luis Miguel recorte de cara, vitral→polaroid en caras/termómetro, íconos nuevos camara/celular/libreta/patente/personas/planta en mg_planta, etiquetas 2019/2014 acortadas, Iturbide/mapa final rótulos cortos, pasos tostado fuera, «$12 por bombón» y «64 plantas» en pantalla) · ◐ Atlas: rótulos cortados (PIAMONTE/TURQUÍA/COSTA) → subagente re-renderiza · ◐ chequeo + fx hoja en la fila
- 18:45 ✔ 7 tomas 3D del bombón (previews/tres_d_hoja.jpg mirada: bien) · fx real en la fila (prioridad hasta vie 15:00) · ◐ Atlas: 5 mp4 en la fila (turno viejo, no adelantar)
- 10-dic: §R69 auditoría (sesión wow_raros) revisada contra los clips ACTUALES: 109-111, 085-087 y 029 ya estaban cambiados/tapados; 022/101/112 se ven bien → tabla en control_calidad.md, nada que rebajar
- 10-dic 16:35: ✔ 44 pedazos `_extra` (13 beats + 14b) revisados en hoja y cargados en efectos (placa Brantford por pedazo) · ✔ música rearmada 936,88 s · ✔ capítulos +2,5 s en youtube.json · ✔ miniatura Flow A2 → salida/miniatura.jpg · ◐ espera GPU: 3D (_tres_d.log) y Atlas (subagente) → luego fx (checkpoint)
- ✔ guion (2 280 palabras, 12 856 caracteres, 104 frases) · promesas.md por frase · `yt repetidos` OK
- ✔ voz: 104 tomas (Brian C, cuenta 4, 2 829 créditos; saldo ≈ 20 460)
- ✔ seleccionar + idioma_voz en `turno.py` (`_seleccionar.log`, `_seleccionar2.log`): 104/104, voz total 880,8 s → video ≈ 15,5-16 min; contador ≈ 245 mil al final (la voz dice «más de doscientos mil»)

- ✔ tiempo (934,4 s, 12 escenas) · beats (125) · `_beats.txt` para los agentes
- ✔ voz intro_3 rehecha «casi nunca deja entrar cámaras» (Ascani grabó la línea de Alba en 2026; vieja en voz/_v1) → seleccionar + idioma + tiempo (936,9 s; +2,5 s desde 67,5) · beats.json = MISMOS 125 cortes viejos con tiempos nuevos (respaldo en _v1_tiempo/; equivale a `reajustar`)
- ✔ busquedas.json (125, de `_metraje_a/b.json` con `_escribir_busquedas.py`) → bajar -j 4 + medios en curso → ✔ 125/125 (3, 64, 68, 69 = anuncios de archivo a 480p, bajados a mano y reescalados con `scratchpad/bajar480.py`; en fuentes.json) · hojas previews/medios_01-07 → revisión: 41 malos (`_revision_medios.json`); 4 tapados por 3D/Atlas/mapa (24, 44, 50, 113) → 37 a reemplazar: subagente Opus → `_arreglos_medios.json` + previews/arreglos_check.jpg → ✔ 20 aplicados (3, 9, 35, 54, 56, 64, 65, 71, 79, 85-88, 92, 95, 103, 104, 112, 118, 121; viejos en medios/_v1) · tapados por mí: 14 (3D dorado 1.ª mitad), 28-29 (plano horno largo + cuenta), 33 (patente) · ◐ 13 restantes en pedazos de 2-3 planos (subagente → medios/_extra/ + `_extra.json`, efectos.py ya los carga)
- ✔ pegatinas (32, hoja mirada; rocher_falso NO va: es otro caso; rspo fuera) · precio Costco $389 (10-dic) OK con la voz
- ◐ metraje: 2 subagentes Opus → `_metraje_a.json` (1-62) y `_metraje_b.json` (63-125), tramos comprobados con hojas
- ◐ pegatinas: subagente Opus → `pegatinas/` + `_creditos.md` + `previews/pegatinas_check.jpg` + precio Costco
- ✔ música (biblioteca, 9 tramos; t1 frio_extremo_6, t2 lego_carpintero_4, t3 mods_ia_fusion_1, t4 sextob_ciencias_1, t5 amaya_navidad_3, t6 duelo_cuerpo_2, t7 polilla_foco_1, t8 arana_techo_3, t9 primer_foton_2) → audio/musica.wav
- ✔ mapas (`_mapa_base.py`: italia, turquia, mundo + `mapas/xy.json`)
- ✔ kit: `mg_planta` íconos avellana/oblea/cierre/cortina/dorado + pieza «bombon» + animaciones 39 `calendario`, 40 `piramide`, 41 `patente` (hojas en previews/mg_*.jpg)
- ✔ efectos.py escrito (= `_efectos_cabeza.py` + `_efectos_cuerpo.py`; 0 anclas malas; lo que falte de pegatinas/3D no entra y se lista al cargar) · youtube.json (`_youtube.py`, capítulos) · `prompt_miniatura.md` (A corte / B línea)
- ◐ Kit Atlas diorama (pedido del usuario 10-dic): subagente Opus → `atlas/render/at_{gancho,alba,lourdes,planta,turquia}.mp4` + `atlas/tomas/_lista.json` (~67 s, 7 %, cargado al inicio). Al llegar: meterlas en efectos.py y quitar lo 2D que se encime (mapa italia, pegatinas pietro/avellana/gianduja, cofia/sellos, mapa turquía, cf 1 de cada 4, rekabet del gancho). (No se pudo abrir sesión vinculada: Remote Control + sesión hija.)
- ✔ prueba 3D: hoja `tres_d/_prueba/hoja.jpg` bien (arcilla). Arreglo: bombon3d.py usa rutas absolutas (Blender guardaba en C:\videos) → render final de 7 tomas en la fila (capas_g 7 s, capas 12,5, tostador 10, placa 14, cierre 11, bano 12, dorado 9) → `_tres_d.log`
- ◐ 3D nuevo `nucleo/bombon3d.py` (tomas capas, tostador, placa, cierre, bano, dorado; arcilla) → prueba en `tres_d/_prueba/hoja.jpg`

## Lecciones
- ElevenLabs 10-dic: cuentas 1-3 en 0 créditos; la 4 tenía 28 925.
- ✅ §R69 (10-dic): la auditoría de docs/auditoria_r69_10dic.md se hizo con clips viejos; 109-111, 085-087 y 029 ya estaban cambiados y 022/101/112 revisados cuadro por cuadro (tabla en control_calidad.md). Nada pendiente.
