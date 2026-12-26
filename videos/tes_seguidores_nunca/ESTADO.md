# 15 SEGUIDORES de Skyrim que NUNCA debes llevar contigo — ESTADO
- canal: cronicas_tamriel · meta: lun 28-dic-2026 12:04 CDMX (≥ 72 h desde tes_nivel_mal)
- estilo: secuencia_yt + Kit Atlas 20-30 % al inicio → doc: docs/estilo_secuencia_yt.md § Tamriel
- etapa: SUBIDO y PROGRAMADO · https://youtu.be/7gXW8RomKhc · sale lun 28-dic-2026 12:05 CDMX (18:05Z)
- siguiente: lun 28-dic después de las 12:05 → Studio, comprobar que la prueba A/B diga «En curso…»; mientras corra, ni cambiar la miniatura principal ni `yt aplicar`

## Sesiones
- alias: «continúa el video seguidores de Skyrim» / «seguidores nunca»
- vista previa: no; directo al MASTER (§R79)
- leer al empezar: guion.py (encabezado), investigacion.md, atlas/PLAN.md

## Decisiones sin el usuario (§R79)
- 25-dic · TEMA «15 SEGUIDORES… NUNCA»: la forma que acaba de repetir (parejas NUNCA: 31,8 mil en 4,8 d; misiones NUNCA ×17) y lo pidieron @rodro5986, @haroldjimmy5817 y @julisimoKnoledge. Descartados: edades de personajes, límites del juego, hechizos, voces por raza (quedan en la fila).
- 25-dic · ningún seguidor repetido de tes_parejas_nunca ni de los topes de tes_nivel_mal; N.º 1 Serana (la favorita = polémica en comentarios).
- 25-dic · cada seguidor lleva en pantalla su TOPE de nivel y en el cierre sale el tablero de los 15 (para captura).
- 25-dic · promo final Runa Caída (nivel_mal llevó Radio Yermo). Sin patrocinador.
- 25-dic · tomas Atlas con UN subagente Opus (Gavilán) y revisor aparte, en vez de sesión hija.
- 25-dic · comentarios: 7 gracias + 3 críticas con burla, ninguno repetido (`yt repetidos` OK). A @kereika (su gata murió) se le contesta con respeto, sin broma.

## Animaciones nuevas (R48; nucleo/mg_tes.py § tes_seguidores_nunca)
tope_seguidor (firma por puesto) · cartel (gancho) · grimorio (p14) · borrado (p3) · voz_muda (p6) · umbral (p5) · ordenes (p2) · opcion_borrada (p1) · salon (cierre)

## En curso
- ✔ sáb 26-dic 16:25 **TERMINADO.** MASTER 15:01 verificado (CER 0.014, −14.2 LUFS, −1.05 dBTP, candados OK) y subido con título/descripción/miniatura en es, en-US, pt-BR y ar + .srt. En Studio, comprobado tras recargar: anuncios «Activada» + mid-roll (Violencia 1.ª y Contenido desagradable 1.ª = «Adecuado para anuncios»), pantalla final desde 14:42 (mejor opción, último video, suscribirse, canal Runa Caída), 3 miniaturas por idioma, 0 reclamaciones, prueba A/B guardada con 3 miniaturas («No cumple los requisitos» hasta que sea público).
- ✔ 19:58 miniaturas ES/en-US/pt-BR/ar en `salida/` (Flow, Nano Banana 3, cuenta Edsonxn, proyecto 3c60d2e4; ingredientes sueltos en `miniatura_ing/subir/`; hoja `previews/_mini_idiomas.jpg`).
- ✔ `_youtube.py`, `_promesas.py` (66), `armar_musica_ost.py` adaptados · ✔ 16 retratos con cara (Gavilán) · ✔ 4 frases reescritas por sonar a otro idioma (p5_4, p7_5, p8_3, cierre_0) y regrabadas.
- ✔ 20:03 voz CERRADA (98/98, idioma limpio), `timeline.json` DEFINITIVO 881,25 s, 102 beats, `fx --seco` 90 limpio, música OST armada, 102/102 clips bajados.
- ✔ 21:20 clips 102/102 revisados (83 cambiados, `previews/_rev_clips.md`). 053: el clip traía la marca «www.fraps.com»; primero la recorté y luego, por aviso de «Buenos días», CAMBIÉ el clip por otro limpio (regla: marca ajena = otro clip, nunca borrarla ni recortarla). Ningún otro clip tuvo recortes. 052: gatos de Kereika con Flow (recreación). Ballesta de Durak en pantalla.
- ✔ 21:45 hoja fx sobre clips definitivos mirada (91). `beats.json` AJUSTADO A MANO (9/10, 13/14, 18/19, 28/29, 54/55: el corte cae en «Número N. Nombre»): NO volver a correr `beats` (copia vieja en `previews/_beats_antes.json`). Letreros movidos para no tapar caras. `ambiente` apagado a propósito como en nivel_mal; `sfx` hecho.
- ◐ Gavilán: at_gancho con ✔ del revisor y renderizando; las otras 11 en revisión. Al avisar cada una → `APROBADAS`, `_choques.py` → `_QUITA`, `_sonidos.py`. Después `_master.sh` (fuera de turno.py).
- ✔ 22:00 at_gancho APROBADA y dentro de `efectos.py` (con sus 14 sonidos). `_QUITA` ya trae qué letreros míos sobran en CADA toma: al llegar una, basta sumar su id a `APROBADAS`. Ritmo Atlas: ~5 min por toma; faltan 11 ≈ 45 min de GPU + fila.
- ◐ sáb 26-dic 08:45: 5 tomas dentro (gancho, p13a, p14, p11, p10); p8 renderizando, p13b y p6 en fila, p15/p9/p12/p7 en revisión. `atlas3d/chequeo.py`: 12 tomas, 0 ERROR. `youtube.json` listo. La PC estuvo suspendida 22:12-08:27.
- **Orden de Edson (26-dic, vía «Novela wow»): hoy novela_ermitano va antes que este video en la fila;** repone el turno en la tarde/noche. No quitar trabajos de la fila; `_cede.py` antes de formar cada uno.
- ✔ sáb 14:38 ARMADO BASE hecho (video_paralelo, 14 min, 9 tomas): visto entero en `previews/rev_01..08.jpg`, bien. Cambiados después 025 (Stenvar «hand me all the gold you want», wwKpfT2e8GE@147.2) y 043 (Illia lanza hielo de día, ga7R4n-kBXE@136.3).
- ✔ `promesas.md` + 6 hojas miradas (66 de 66). at_p15 APROBADA (10 de 12); at_p9 se está repitiendo (el mp4 viejo NO sirve); p7 en fila. Al llegar las dos: sumarlas a `APROBADAS` y `bash videos/tes_seguidores_nunca/_cierre.sh 50-67 208-215 291-313 361-366 419-430` en segundo plano.
- ✔ sáb 15:10 LAS 12 TOMAS ATLAS dentro (Gavilán terminó; cuota 21,0 % a la vista, 0 ERROR). ◐ `_cierre.sh` lanzado (log `previews/_cierre.log`): tramos → fx+mezcla → final+verificar. Después: `_nivel_fx.py`, mirar detectores, `_youtube.py`, subir.
- ✔ sáb 15:22 tramos rehechos (50-67, 208-215, 291-313, 361-366, 419-430) y mirados; primer MASTER hecho. `verificar` murió por memoria del sistema (3.9 GB libres), no por el video. ◐ 15:30 relanzado `_cierre.sh` sin rangos: remezcla con `_VOL` (flauta, hielo, huesos, ventisca y golpe de Sven quedaban a 4-6 dB de la voz) → final → verificar.
- **PRUEBA A/B de miniatura (Edson, 26-dic, RGC §R86), va DESPUÉS de subir:** compiten `salida/miniatura.jpg` + `miniatura_ing/atlas5/1_serana.jpg` + `2_perro.jpg` (✔ hechas). Studio → Experimentos → Prueba A/B → Solo miniatura; recargar y comprobar; fila en `docs/pruebas_ab_miniaturas.md`; el lunes 28, que diga «En curso…». Con la prueba armada, NO correr `yt aplicar` ni cambiar la principal: idiomas, monetización y pantalla final van ANTES.
- **META (sáb 26-dic, «Buenos días»): subido y programado el DOMINGO 27 antes de las 21:00** (la PC se suspende de ~21:00-00:00 a ~8:30). Tomas Atlas listas dom antes de las 13:00; hoy va primero cod_perturbadores.
- **Reparto de máquina (25-dic, sesión «Buenos días»):** prioridad hasta lun 28 12:04 CDMX, cediendo a `cod_perturbadores`; tomas Atlas de UNA en UNA; turnos ≤ 30 min (`_master.sh` va en 3); C: < 15 GB → parar y avisar; si peligra el lunes, avisar a local_77efdde5 con la hora.
- ✔ 20:50 `fx hoja` mirada (90): arreglados pico/ventisca/drenar (cuadro negro), ceniza real, Verulus. `_sonidos.py` + `efectos.py` meten solos los `_sfx.json` de las tomas APROBADAS. `_master.sh` y `_audio.sh` listos.
- ◐ 20:15 revisor Opus de clips (→ `previews/_rev_clips.md`) · ◐ `fx hoja` en turno (`_hoja.log`) · ◐ Gavilán: tomas Atlas (`atlas/PLAN.md`), ya con el timeline real. Después: `ambiente`, `_choques.py`, `chequeo`, `fx --sin-montaje`, `mezcla`, video, `final`, `verificar`.
- ◐ voz generada (98 frases, cuenta 4); seleccionar + idioma_voz en turno · ◐ Atlas: subagente Gavilán (atlas/PLAN.md)

## Hecho
- investigación, FÓRMULA VIGENTE 25-dic, guion (98 frases), voz, 9 MG probados en hoja (previews/_mg_nuevos*.jpg), pegatinas, 10 tarjetas com_, `_lista_busq.py`, efectos.py

## Cierre
- [x] clips revisados (medios) · [x] fx hoja · [x] promesas.md · [x] chequeo · [x] MASTER + verificar
- [x] miniaturas ES/EN/PT/AR · [x] subido y programado · [x] monetización + mid-roll · [x] pantalla final · [x] miniaturas por idioma en Studio
- [x] canales/cronicas_tamriel.json, BITACORA, lecciones

## Lecciones
- Clip por frase, no por personaje: el primer tramo elegido para Stenvar enseñaba el menú; el bueno es donde él dice lo mismo que la voz. Buscar el diálogo del juego antes que la cara.
- Los `_sfx.json` del Atlas entran a 4-6 dB de la voz: correr `_nivel_fx.py` tras la primera mezcla y bajar con `_VOL`, sin rehacer video.
- `verificar` muerto con 137 = memoria del sistema, no el video: esperar a que otra sesión suelte RAM y repetir.
- 72 h entre videos: el anterior salió a las 18:04:34Z y `yt subir` rechazó las 18:04:00Z; programar al minuto siguiente.
- Studio: el video tardó ~35 min en empezar a procesarse; anuncios e idiomas se pueden dejar antes, pantalla final y mid-roll no. «Importar de un vídeo» sale vacío si el perfil está en otro canal; a mano son 4 elementos: arrastrar a su letrero y escribir el inicio en la casilla de tiempo. El canal hermano pide mensaje obligatorio y se busca pegando su URL.
