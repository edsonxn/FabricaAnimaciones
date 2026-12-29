# Kit ATLAS 3D: ENTRADA ÚNICA (estilo «Azeroth Mapped Out»), revisado el 2-dic-2026

**0. Qué es.** El mapa ORIGINAL del juego, visto inclinado, de cerca y con profundidad de campo. Sobre él, la zona de la que habla la voz se levanta con glow, los modelos del juego viven como minis, y solo cuando el guion lo pide la zona sube a 3D y vuelve al mismo mapa. Es el calco de «Azeroth Mapped Out» (`https://youtu.be/7flHDUYyEo4`, «The Riverglades Explained»; análisis en `docs/referencia_azeroth_mapped_out.md`), **dirigido toma por toma por Claude**.
- **Motor:** `nucleo/atlas3d/` (3D, three.js) + `nucleo/mg_atlas.py` (capa 2D encima).
- **Canales:** primer destino, Crónicas de Warcraft. El método sirve para cualquier canal con mapas de juego; el material (§7.5) hoy es de WoW.
- **Ejemplos:** `videos/_kit_atlas3d/` (prueba del kit, MASTER v2 de 80 s: escritorio, mosaico, relieve de Crestagrana, mundo real) y `videos/wow_bandas_9dic/atlas/` (primer video con el estilo nuevo; la toma **K10_guarida** es el ejemplo del MÉTODO, no una composición para copiar, §5).
- **Ojo con los ejemplos de `_kit_atlas3d`:** son ANTERIORES a las reglas del 2-dic. `chequeo.py` les daba 12 ERROR y 13 AVISO, y con el chequeo de la noche del 2-dic (★ declarado obligatorio, huecos de más de 6 s = ERROR) 21 ERROR y 14 AVISO: ninguna toma lleva `desenfoque` ni ★, `A_intro` termina cenital (incl 89 durante 2,7 s), `B_crestagrana` pasa 27,6 s en mundo 3D, `E_bolvar` baja a incl 16, `D_corte` es la capa prohibida y `G_orco`/`G_orco2` piden un GLB que ya no existe. **De ellos se copia el ASPECTO, nunca los parámetros** (tiempos, cámaras, falta de desenfoque). Cada cita de abajo lo recuerda.
- **Historia:** el kit nació copiando `youtu.be/IA0yLY5hcW4` y `youtu.be/p1TG7lQpB7s` (de ahí sale el corte lateral del min 7:40, hoy prohibido como plantilla). Desde el 2-dic manda `7flHDUYyEo4`.

**Este archivo manda.** Se lee entero antes de diseñar una toma. Orden de lectura: reglas del usuario (§1, con la fusión con el kit de Warcraft en §1.5) → método por toma (§2) → modos y recetas (§3; diorama paso a paso en §3.3.1) → listas de control del video y de cada toma (§4.0-§4.2) → prohibido (§6). El detalle está en los sub-docs (§7.1); si uno choca con este archivo, gana este.

---

## 1. REGLAS DEL USUARIO

> ### LEER ANTES DE TOCAR UNA TOMA. Si una toma rompe UNA de estas reglas, no se renderiza.
>
> **U1 · Calcar la referencia; el 3D solo cuando hace falta (2-dic-2026).**
> «Úsalos como lo usan aquí [https://youtu.be/7flHDUYyEo4]. El 3D no debe ser siempre, solo cuando sea necesario… fusiónalo con nuestro kit actual. Documenta el kit bien. Necesitamos calcar ese estilo.»
> → El 90 % del tiempo **de las tomas Atlas** es el MAPA ORIGINAL inclinado, con losas, minis, rutas y rótulos (el «2D» de la referencia). **En el video entero el mapa es ≈ 60 %**: en la referencia, 61 % mapa, 14 % archivo, 10 % cinemáticas, 8 % arte y tarjetas, 5 % 3D y 2 % mesa y placas (`referencia_azeroth_mapped_out.md` §3). En SECUENCIA YT el mapa va intercalado con clips reales: como mucho ~20 s seguidos de animación sin clip (§R48). **No es permiso para un video 90 % mapa.** El **3D grande** (diorama o mundo real) ocupa ≈ 5 % del video (tope 8 %: `chequeo.py` avisa pasado el 6 % y da ERROR pasado el 8 %), en tramos de 2 a 14 s, y siempre vuelve al 2D. Solo entra si la voz (a) presenta un lugar NUEVO o dice cómo es, (b) narra un suceso físico o (c) remata algo que hay que VER. **Nunca sirve para ubicar.**
>
> **U2 · El fondo es el mapa ORIGINAL del juego, con sus letras gigantes (2-dic-2026).**
> Al ver la vista general de Kalimdor con todas las zonas en relieve y cada una de un color: «se ve feo… hay que manejar el mapa ORIGINAL de Kalimdor, el que es como amarillo, de mapa viejo. Y solo cuando hablemos de las zonas importantes pasas al mapa 3D: el mapa de zona con su textura original SOBRE el mapa original». Con un cuadro de la referencia: «mira, el mapa es el del juego original».
> → La vista general es el papel del continente, PLANO y algo apagado. **Las letras gigantes del continente NO se borran**, aunque salgan cortadas. El detalle y el 3D aparecen solo en la zona que se resalta.
> → **Qué aprobó de la toma A de `videos/_kit_atlas3d/`** («ahí sí se ve bien»): Elwynn y Crestagrana suben como losa con SU mapa de zona a color, con sus nombres, sobre el resto apagado. El cuadro que lo enseña es `videos/_kit_atlas3d/render/rev/a3d_A_intro_04.70.jpg` (está a 1080p: abrirlo reducido a ≤ 640 px). **Lo que NO se copia de esa toma:** la base (`mosaico_8k.jpg` es un mosaico de mapas de zona, no el papel del continente con sus letras), la falta de `desenfoque`, el final cenital (incl 89 durante 2,7 s = ERROR) y el `gris` .5 del resto (hoy .25-.3).
> → **Desvío conocido (2-dic):** `ZONA()` de `wow_bandas_9dic` pone en la cara de la losa el recorte de TESELAS (`mapas/<rect>.jpg`), y las teselas no tienen rótulos: al subir, la zona PIERDE sus nombres propios. En la referencia el mapa de zona los conserva («SUNNYGLADE», 103 s). El arreglo («losa con su mapa de zona con letras») está en §3.2. Mientras no exista, cada nombre propio de la zona levantada que la voz use se repone con un rótulo 2D anclado, y la lista de control lo revisa (§4.2).
>
> **U3 · Glow alrededor de la zona con foco (2-dic-2026).**
> Para qué, en sus palabras (anotadas en `capaLosa` de `atlas.js`): «que el espectador sepa a qué zona ver».
> → Resaltar es LEVANTAR y BRILLAR, no oscurecer el resto: `losa` con `brillo`. **Máximo 3 losas arriba a la vez.**
>
> **U4 · 2D → 3D → 2D: al alejarse vuelve al mapa 2D ORIGINAL con su textura original (2-dic-2026).**
> → Nunca hay corte. El diorama baja `relieve` a 0 y queda idéntico al mapa; en el mundo real, el papel recupera `op` 1.
>
> **U5 · Dos modos de 3D (2-dic-2026):** el **diorama** recreado del mapa pintado (como Riverglades) y el **mundo REAL** de wow.export (como el zoom a Villa del Lago del primer video del kit). Pedido de la v4: «exportar el mapa completo… fusionarlo con el kit». Nada más vale como 3D grande (§3). **El relieve del mapa entero (`mapa` con `altura` y `relieve` ≥ 3) ya no es un modo, ni siquiera en un close-up: se usa el diorama de esa zona (§3.2).** Pidió además, de vez en cuando y solo si el guion lo pide, un diorama con modelos del juego como cinemática (la fogata de Riverglades; pendiente en el motor, §8.12).
>
> ### REGLA DE ORO N.º 1 (la más importante del kit)
> **U19 · Cada frase, una animación NUEVA; ningún efecto se recicla en el video (8-dic-2026; RGC §R58).**
> «Siempre debes de proponer nuevas formas de presentar las animaciones durante los mapas 3D, que nunca se repita o recicle alguna animación o efecto, debe ser muy dinámica como en los videos de referencia» (`youtu.be/itdCdQPT9ug`) · «reciclaste efecto de suelo ese de runa y el candelabro, eso nunca debe pasar en el mismo video».
> → Un evento nuevo cada 3-5 s (nunca > 6 s quieto), escrito frase → ★ en el docstring de la toma; cada ★ de un TIPO distinto al de las frases vecinas.
> → Firma = tipo de capa + asset + color + papel: **una sola vez por video**. Exenta solo la gramática (losa, papel, letrero, ruta principal, medallón, placa de época, `polvo` chico, cámara). Un modelo vuelve solo si la voz vuelve a nombrar al MISMO ser u objeto; nunca como marcador genérico.
> → Primero ACTUAR la frase: minis del juego que hacen lo que dice la voz (Tirion y Eitrigg, cruzados que matan a Taelan), globo de diálogo, diario de misión o libro del juego, botín, barra de vida, texto de combate, la zona que cambia de color o crece, calderos que brotan, ventana dorada con el clip, corte a cinemática y vuelta. Sellos, novas y luces solo como acento y cada uno con otra forma.
> → **Enmienda 8-dic (el usuario, min 13 de wow_oro_60: «nomás cambiaste de mapa pero son las mismas animaciones, mismo movimiento de cámara, mismos efectos… lo mismo aplica a textos y tarjetas»):** en el mismo video NO se repite NADA: ni efecto, ni **recorrido de cámara** (la cámara ya no es gramática exenta), ni **forma de presentar textos y tarjetas** (entrada, marco, animación), ni **transición** entre tomas. Se repiten solo tipografía, paleta y el diseño de la interfaz fija (placa de época, rastreador). Todo dentro de cuadro (margen ≥ 5 %). Nombres del juego oficiales en español (Sastrería, Veraplata). RGC §R58 puntos 6-10.
> **U20 · Mapa en su ORIENTACIÓN original y sin espejo (8-dic-2026; RGC §R59).** «No pongas los mapas al revés, se puede confundir; siempre muestra los mapas en su orientación original; puedes rotar un poco pero no completo» · «el mapa se repite abajo… como un mapa reflejado». → `giro` de cámara ≤ ±35° (norte arriba; `_norte_arriba()` en tomas.py lo comprime y `chequeo.py` da ERROR > ±40°); nunca órbitas de 180-360°. Fuera del marco de la pintura el papel lleva MAR (papel.py `ESPEJO = False`, `_con_mar`), jamás el continente reflejado.
> → Prohibido: el mismo sello rúnico, nova, luz o candelabro marcando puntos en varias tomas; árboles procedurales; recortable 2D de algo que existe en 3D en la biblioteca.
> → `python nucleo/atlas3d/repetidos.py videos/<v>` (y `chequeo.py`): ERROR en cada firma repetida, AVISO en cada hueco > 6 s.
> **U21 · CALIDAD «PLAGUELANDS»: el reparto, el idioma y la vida de la referencia (8-dic-2026; RGC §R60).** «¿Qué propones meter a la regla para tener una calidad como esa?», tras el PDF con las fichas de los 5 primeros minutos de `youtu.be/itdCdQPT9ug` (`canales/arte/cronicas_warcraft/ref_plaguelands/`, estudio interno).
> *Candados (8-dic):* `chequeo.py` da ERROR con mini quieto > 3 s, toma 3D sin `ambientacion`/con `sombra: false`, giro > ±40° y huecos > 6 s; AVISO con el reparto fuera de rango; lo demás va en `videos/<v>/control_calidad.md` (RGC §R60).
> → **Reparto del tiempo de un bloque de mapa** (medido en la referencia): ≈ 60 % mapa 2D ORIGINAL con placas, tarjetas y ventanas encima · ≈ 20 % mapa + minis 3D ACTUANDO · ≤ 7 % mundo 3D completo (1-2 veces cada 5 min, solo en el lugar o suceso más icónico, con inmersión §3.6) · ≈ 5 % mesa 3D con el tablero · el resto, clip del juego en ventana. El reparto de cada bloque se anota en su docstring (segundos por modo).
> → **El mapa habla con colores:** cada video fija su leyenda (p. ej. oro = farmeo vigente, gris = lo que ya no paga, rojo = peligro/élites, verde = recolección) y las zonas CAMBIAN de color animado cuando cambia su estado (de un tono a otro, o desaturar = muerte/peste/nerfeo); la leyenda se respeta en todo el video.
> → **Fuentes del juego en pantalla, con resaltado al ritmo de la voz:** ventana del PNJ o de misión, libro del juego, página del manual o captura escaneada, tooltip, ventana de botín o de subasta; la frase que dice la voz se subraya o ilumina mientras se oye. Una cintilla discreta abajo a la izquierda dice de dónde sale el dato visual (no la voz: §R22).
> → **Personajes = medallones de REPARTO fijo:** el PNJ, jefe o criatura de la historia vive en una esquina mientras dura su tramo y CAMBIA DE ESTADO con la voz (a gris, tachado, calavera, aro de otro color, otra imagen); al terminar su tramo sale.
> → **Los minis ACTÚAN, nunca posan:** cada mini lleva un verbo de la frase (camina, corre por la ruta roja, cae, aparece, huye, se derrumba la torre); un mini quieto más de 3 s es un ERROR de dirección.
> → **Interfaz fija del video (una pieza que vive todo el video, no se recicla):** barra de capítulos arriba a la derecha que avanza, pestaña del capítulo arriba a la izquierda y la cintilla de fuente; cada actualización con una animación distinta (U19).
> → **Transiciones siempre suaves y cada una distinta:** desenfoque + alejamiento, papel que se quema y deja salir el 3D, revelado radial, relevo de losas…; nunca corte seco entre tomas de mapa.
> → **Densidad:** un elemento nuevo cada 2-3 s (cada 1-2 s en el primer minuto).
> → **Acabado 3D:** sombras de contacto + SSAO (`ajustarSol()`, como la demo del cráter de arcilla) en TODA toma con modelos; se mira en la hoja antes de renderizar. Desde el 19-dic la caja de sombra sigue la HUELLA de la cámara y no se corta al alejar (§8.21).
> → **Piezas que faltan en el kit (se construyen cuando la toma las pide y se suman a §8.13):** medallón que cambia de estado o de imagen · lista que se tacha · página escaneada con resaltado progresivo · documento que se minimiza a la esquina · zona que cambia de color · contorno de subzona · modelo que se derrumba · minis que corren siguiendo la ruta · puntos que se esparcen · portada u objeto-fuente de pie · cuadro 3D colgado en la escena · preguntas que se escriben una tras otra.
> → **Diferencia con la referencia (decisión nuestra):** ellos repiten formatos (ventana de PNJ 3 veces, placa de capítulo 3, medallones muchas) cambiando contenido; nosotros NO (U19): cada aparición cambia de forma. Cuesta más tiempo por video y se asume.
>
> ### REGLA DE ORO
> **U6 · Claude DIRIGE e improvisa cada escena (2-dic-2026; RGC §R51).**
> «Debes de proponer siempre nuevas animaciones según el guion lo pida… el kit o estilo es la base pero Claude toma dirección… ese tipo de improvisaciones [la bandera de Farholde Keep] las necesito de ti: improvisar cada escena y que tú dirijas y decidas qué quedaría mejor y cómo.» Antes lo dijo así: «debes seguir la referencia del kit pero no limitarte a solo esas animaciones… el kit o estilo es la base pero Claude toma dirección y propone nuevas y mejores formas de presentar cada escena».
> → **Al menos 1 elemento propio (★) por toma, sacado de la frase**, y al menos 3 animaciones nuevas por video (§R48). El kit es el piso, no el techo: si falta la pieza, se programa (`atlas3d_capas.md` §9).
> → El ejemplo que mandó (Farholde Keep, ref. 30-38 s): la subzona se tiñe, sube y brilla; una tarjeta con foto se une al lugar con una línea punteada; a un lado cuelga un ESTANDARTE de tela, porque la voz hablaba de estandartes.
>
> **U7 · Nunca reciclar la FORMA de una escena 3D (2-dic-2026).**
> Al ver el mismo corte lateral de montaña en 6 tomas: «me las has reciclado mucho, solo toma el estilo, no recicles escenarios, eso no encaja en el guion porque hablas de Illidan dentro de una montaña y no era así». Aclaración: «no reciclar la escena; modelos, PNJ y esas cosas sí, obvio, pero la forma de las escenas 3D no».
> → El escenario, el corte, la maqueta, la composición, el encuadre y el recorrido de cámara **no se repiten NUNCA**: ni dentro del video ni en ningún video anterior. No es «en los 2 últimos videos»: pasados dos videos tampoco se recicla. Los modelos del juego (PNJ, criaturas, utilería) SÍ se repiten. El estilo (materiales, luz, tipografía, paleta) se conserva. Un lugar real toma su forma de SU fuente, nunca de una plantilla.
> → **Qué se repite y qué no** (la referencia repite losa + tarjeta-foto + rótulo entre 25 y 40 veces; eso es su idioma, no una forma):
>
> | SE REPITE (el idioma del estilo) | NO SE REPITE (la forma de cada escena) |
> |---|---|
> | Losa con glow, rótulo nombre + dato, tarjeta-foto con línea punteada, ruta y flecha por bando, medallón con cara, minis del juego con su placa, etiquetas de época y fuente, `polvo` | El escenario 3D (qué lugar y cómo está armado), la `caja` y el recorte del diorama, un `corte`, la composición del ★ |
> | La GRAMÁTICA de la transición: sube lento, se queda ~3 s, baja rápido (≈ 1,2 s) y vuelve al mapa ORIGINAL; una órbita que desacelera | La dirección y la amplitud concretas de la órbita (alternar izquierda y derecha, entre 25 y 40°), el punto de llegada y el encuadre final |
> | Los modelos del juego (PNJ, criaturas, utilería, WMO) | Su pose, su sitio y su papel en la escena |
> | Materiales, luz, tipografía y paleta | El recorrido de cámara entero de otra toma (las mismas claves con otros u,v) |
>
> → `chequeo.py` da ERROR «misma FORMA» cuando dos tomas comparten tipo de 3D grande con ≥ 70 % de tipos de capa en común y ≥ 70 % de parecido de cámara, o cuando repiten escenario con ≥ 70 % de cámara. Dos dioramas con la misma gramática pasan si cambian lo de la columna derecha: otra dirección y amplitud de órbita, otro punto de llegada y otro ★ (otro tipo de capa). Si aun así sale el ERROR, la escena se parece de verdad: se cambia el encuadre final o el ★, nunca la gramática.
>
> **U8 · Caras y mapas (25-nov-2026; RGC §R44).** En una tarjeta de personaje **se le ve la CARA** (retrato recortado desde arriba, nunca el pecho). Los mapas de juego son **el ORIGINAL, con un ícono en cada punto** que se nombra. El motor no tiene capa de ícono: el marcador por defecto, de dónde sale y cuándo usar bandera o mini están en §7.4 («Ícono en cada punto»).
>
> **U9 · Lo que la voz nombra se ve en ese momento, y se ve FUNCIONANDO (10/19-nov; RGC §R34).** Si dice «nova de fuego», se ve la nova; si dice «huevos que se abren», se abren.
>
> **U10 · Personajes con su textura real (2-dic, sobre la v1).** Nada de `fantasma`, `silueta` ni `brillo` en personajes: «se ven transparentes / morados / con filtro amarillo».
>
> **U11 · Los detalles dan la diferencia (2-dic).** `polvo` cada vez que algo sale de la tierra: «esos efectos sencillos son los que dan la diferencia». La mesa lleva sombras y utilería real del juego, nada de «ni sombras ni nada, modelos muy básicos».
>
> **U12 · Voz del canal.** Crónicas de Warcraft = Remy Eleven (2-dic): el clon de Remy en ElevenLabs, porque Applio con Edge francés dice el español con acento.
>
> **U13 · CLIPS REALES del juego en todo video con el kit, en CUALQUIER canal (3-dic-2026; se dio primero para Radio Yermo el 2-dic).**
> Palabras del usuario, tras ver la demo de Skyrim: «también debes incluir videos reales del juego cuando se requiere, así como le di la instrucción al canal de yermo; también lo mismo aplica cuando queramos hacer video con este kit para cualquier otro canal».
> → Un video con el kit = tomas Atlas + escenas reales del juego (yt-dlp, del mismo juego, §R34/§R35). Dos formas, según la escena:
> - **intercaladas:** corte a pantalla completa cuando la voz cuenta un suceso, muestra a un personaje en acción o un lugar por dentro;
> - **integradas sobre el mapa:** el clip pegado en perspectiva sobre la losa, o en una pantalla de la interfaz del juego anclada al lugar.
>
> Pauta: mapa (dónde) → clip (la prueba) → mapa (consecuencia), y como mucho ~20 s de animación seguida sin clip (U1). Las demos `_atlas_tamriel` y `_atlas_yermo` NO llevan clips porque eran pruebas del kit: no son el modelo de un video del canal.

> **U14 · Plano lejano o medio = el MAPA DE LA TECLA M, nunca el terreno real (3-dic-2026).** Tras ver K1 de `wow_bandas_9dic` con Hyjal y Azshara en textura de terreno real con relieve: «estás usando el mapa real del juego, con relieve… para tomas así de alejadas es mejor usar el mapa de la zona, el mapa 2D plasmado en 3D, como lo hace el canal de referencia… el que ve cuando aprieta la tecla M en el juego… El 3D solo utilízalo cuando sea realmente necesario, cuando nos vamos a meter ya dentro del mapa de muy cerca».
> → Losas y zonas en plano lejano/medio llevan el mapa ORIGINAL de zona (el de la tecla M, con sus letras; `mapas/<zona>_4k.jpg`), plano o con relieve muy suave del propio dibujo, y su glow. PROHIBIDO en esos planos: textura de minimapa/terreno de wow.export, `*_3d_alt`, ADT o relieve real fuerte («se ve medio raro, se ve feo»; «ese mapa no ubica a nadie»). El terreno real (mundo de wow.export) o el diorama, solo cuando la cámara entra MUY cerca a un lugar (2-14 s, U1) y siempre de vuelta al mapa M.

> **U15 · FONDO = el mapa M del CONTINENTE tal cual; FOCO = el mapa M de la zona (3-dic-2026).** Sobre un cuadro de K1 (`wow_bandas_9dic`, losa de Hyjal sobre un fondo con textura): «esos mapas del fondo, no del foco… no los uses, son malos, no es el original. Quiero el original del juego cuando aprietas M y ves el mapa general de Kalimdor; para fondo usa ese y luego para foco ya el de la zona… fíjate cómo lo hace el video de referencia cuando muestra mapas alejados… es el mapa original, el bonito… el de texturas más planas y no esas feas que tú usas». Con un cuadro de la referencia («EASTERN KINGDOMS» sobre el pergamino plano).
> → El fondo de toda toma de continente o región es el MM: el pergamino del mapa M del continente del juego (Kalimdor / Reinos del Este, o los dos juntos), PLANO, con sus colores de zona, sus fronteras, el mar a rayas y TODAS sus letras («KALIMDOR», «REINOS DEL ESTE», «Mare Magnum», «Mar de la Bruma», «Mar Adusto»), en el idioma del canal. Sin mezclarle nada: ni teselas del mapa mundial de Wowhead, ni relieve, ni sepia, ni detalle «para que de cerca no sea un borrón» (de cerca se ve suave, como en la referencia). La zona que nombra la voz sube en losa con SU mapa M de zona (U14).
> → Fuentes (zamimg, 1024x683): Reinos del Este de Forever en español = `classicplus/maps/eses/original/-3.jpg`; Kalimdor de Forever solo existe en inglés (`classicplus/maps/enus/original/-6.jpg`): se arma con los rótulos del mismo arte en español (`tbc/maps/eses/original/-6.jpg`, que además trae las islas de TBC) → `videos/wow_bandas_9dic/atlas/papel/kalimdor_es.py`. Mundo entero = `classicplus/maps/eses/original/-1.jpg`. Reescalado ×4 con `nucleo/atlas3d/reescalar.py`.
> → Técnica (`atlas/papel/papel.py`): `<rect>_base.jpg` = la pintura alineada con el lienzo de Wowhead, tal cual; al juntar dos continentes, un solo rótulo por mar (el «Mare Magnum» del oeste de los Reinos del Este se quita porque es el mismo que el del este de Kalimdor). La textura de `PAPEL()` es `<rect>_base_orla.jpg` (el rect ampliado por lado) con `orlaReal: true` en la capa `mapa` (atlas.js): fuera del borde de la toma sigue el mapa de verdad, no el espejo (con el MM el espejo dejaba «ESTE» al revés).
> → **REGISTRO papel ↔ losas (4-dic-2026).** Sobre la primera escena de la demo de Poniente: «la posición de los mapas la pusiste mal… asegúrate que no vuelva a pasar». La `orla` de la capa tiene que ser la que TRAE la textura: `PAPEL()` la MIDE (`_base_orla` contra `_base`), nunca la da por hecha. Allí el papel «reinos» se generó con .15 y la capa decía .35: atlas.js estiró la pintura ×1,31 desde el centro, y Elwynn y Poniente subían una zona al norte de la suya, sobre «DEL ESTE». Una losa, bandera o punto que no cae sobre su zona pintada es un error de REGISTRO: se arregla la orla o el rect, **nunca bajando la losa ni moviendo la cámara** (el director bajó la losa «para no tapar DEL ESTE» y el error pasó). `chequeo.py` (12) lo da como ERROR, y en la hoja de cuadros se mira el primer cuadro en que la losa asoma (aún sin elevación): su contorno tiene que calzar con la frontera pintada.
> **U16 · La zona en foco se ENRIQUECE con elementos del juego: árboles, edificios, utilería (3-dic-2026).** Con dos cuadros (la toma B de Crestagrana de la primera demo, con pinos y los edificios reales de Villa del Lago, y la referencia sobre el Monte Hyjal, con Nordrassil gigante y un bosque de pinos encima de la losa): «para futuros videos quiero que los mapas tengan elementos del juego como hiciste en la primera demo de Crestagrana y como lo hacen en el canal referencia… solo algunos para enriquecer el mapa, como árboles, edificios, etc.; lo mismo para mapas de mazmorra».
> → Cada losa o zona en foco lleva ALGUNOS elementos del juego encima: grupos de árboles del bioma del lugar (pinos en Hyjal y Crestagrana, palmeras en Tanaris…), 1-3 edificios WMO del sitio que se nombra (pueblo, torre, fortaleza) y el hito que lo identifica a escala heroica (Nordrassil en Hyjal). «Algunos» = de 3 a 8 elementos por losa, cerca de lo que dice la voz. No es un bosque que tape la zona: el papel y sus letras siguen mandando (U2, U14, U15).
> → Suben con la losa y con `polvo` (U11) y se van con ella al bajar (U4). El fondo del continente sigue plano y limpio (U15): esto es solo para el foco.
> → **Mapas de mazmorra y banda (§3.5):** sobre el mapa de la guía, utilería del lugar en algunas salas (estandartes, braseros, jaulas, cofres, columnas, rocas o el WMO de la entrada), sin tapar las salas ni la ruta.
> → Cómo: capas `arboles` (`atlas3d_capas.md` §5.14: `poligono`, `huecos`, `crecer`) y `modelo` (§5.15); el ejemplo es la toma B de `videos/_kit_atlas3d/tomas.py` (`ARB_N`/`ARB_S` y los edificios de `EDIF`); los WMO ya exportados están en `atlas3d_flujo.md` (tabla de `world/wmo/`). Lo que falte se exporta con wow.export del lugar nombrado, nunca de otro sitio.
> → **8-dic-2026 (regla del usuario):** «los árboles y objetos que uses en las escenas 3D tienen que ser del mismo juego… una librería completa que funcione para futuros videos». Árboles, arbustos, rocas y utilería en 3D = GLB del juego de la biblioteca (`nucleo/atlas3d/biblioteca.py`, capa `arboles` con `modelos=`; `atlas3d_capas.md` §5.14 b). El bosque procedural de copas facetadas solo vive en el diorama de papel.
>
> **U17 · Las TRANSICIONES y formas de presentar de la segunda referencia: el VIAJE del mapa a la escena (3-dic-2026).**
> Sobre `https://www.youtube.com/watch?v=p1TG7lQpB7s` (tramos 0:10-0:20 y 1:05-1:25): «mira las transiciones que hacen y formas de presentar, especialmente cómo muestran el mapa y luego cómo viaja a la escena del cementerio… revisa todo el tramo de 0:10 al 0:20; quiero que repliques esas ideas y formas de presentar en el kit además de las que ya tenemos».
> → Se SUMA a todo lo anterior (U1-U16 siguen mandando). Medido cuadro a cuadro (`videos/_demo_atlas_poniente/referencia/`, hojas `f2_cementerio.jpg` y `f3_regreso.jpg`):
> - **VIAJE mapa → escena (~1 s, 14,27-15,3 s de la referencia):** (1) la tarjeta o el rótulo se funden en 0,2 s; (2) la cámara EMPUJA ACELERANDO hacia el destino (la zona crece ~4× en 0,5 s) y se va inclinando hacia rasante; (3) la capa 3D REAL del lugar, alineada con el mapa (copas, relieve, niebla), NACE con una máscara suave desde el destino y se extiende hacia fuera, mientras el rótulo impreso del mapa sigue a la vista fuera de la máscara; (4) ya es vista aérea del juego (~65°) que sigue bajando y pasa un árbol o un edificio en primer plano; (5) un BANCO DE NIEBLA casi blanco de 0,1 s tapa el corte al clip real del juego a ras de suelo (U13). Sin oscurecer antes, sin viñeta, sin zoom-blur.
> - **REGRESO escena → mapa (en espejo, ~1 s):** corte a una toma más abierta que sube y retrocede pasando un árbol; la capa 3D se DISUELVE empezando por el lado contrario hasta dejar el mapa limpio, frenando con ease-out; el rótulo de zona vuelve entrando con su primera palabra.
> - **RETROCESO QUE ENDEREZA (inicio de la referencia, 10,0-10,6 s):** de un plano 3D al mapa con un retroceso que pasa de ~55° a ~40° en 0,6 s con ease-out; las rutas doradas aguantan 0,2 s más que el resto.
> - **Formas de presentar:** tarjeta con VIDEO dentro (arriba a la izquierda, ~40 % del ancho, filo dorado, título en versalitas con serifa y subtítulo dorado; fundidos de 0,15-0,35 s); minis que entran ESCALONADOS (uno cada 0,1 s); losas de PERTENENCIA (el grupo «de dentro» tintado de un color contra «los de fuera», con PLACA DE VEREDICTO: caja oscura + texto en minúscula + franja roja); corte-fundido de 0,3 s entre cámaras en las pausas de la voz; MAPA DE ÉPOCA (la textura se regradúa en 0,25 s sin mover nada y cambia la etiqueta de época); COMPARADOR antes/después (entra deslizando 0,5 s, divisor en 85 % ~2 s, barre a 20 % en 1 s, sale deslizando 0,3 s); ícono de dato que crece (0,1 s) con su texto detrás; el rótulo se apaga solo a los ~3 s; una mini 3D puede tapar una letra del rótulo; etiqueta de época en PÍLDORA arriba a la izquierda y CINTILLA DE FUENTE abajo a la izquierda con miniatura; tilt-shift (franjas de arriba y abajo borrosas).
> → Piezas del kit (§7.3 y §7.4; parámetros en `atlas3d_capas.md` §5.20 y §11): `mg_atlas.destapa()` + `mg_atlas.niebla_corte()` + la receta de cámara `viaje` (dos pasadas de la misma toma: papel solo y papel + mundo/diorama; la máscara sale del ancla del destino), `tarjeta_video()`, `placa_veredicto()`, `pildora_epoca()`, `cintilla_fuente()`, `comparador()`, `regradua()`, `icono_dato()`. La primera demo que las usa es `videos/_demo_atlas_poniente/`.

>
> **U18 · PELEA DE FARMEO = modelos del juego con SUS animaciones sobre el mapa, y de vez en cuando el acercamiento EN RELIEVE (8-dic-2026).**
> Tras ver la prueba de `wow_oro_60` (orco contra devilsaurio en Un'Goro, `atlas/_prueba_pelea.py` + `_montaje_pelea.py`): «quedó perfecto… me gustó el estilo ese de que sean objetos 3D sobre mapa plano, pero de vez en cuando también quiero que sea mapa, si vas a acercar la batalla, que sea como el mapa ya bien… es en 3D el mapa, tiene profundidad, tiene montañas. A lo mejor no es el mapa tal cual… pero se asemeja por las texturas». Y: «cuando el orco lootea al dinosaurio, la animación entra en bucle… se agacha y se levanta… cuida esas cosillas».
> → Cuando la voz cuenta un farmeo (o una pelea contra un PNJ/animal), la toma puede acercarse al lugar y ESCENIFICARLO: el enemigo exportado de wow.export y un personaje del jugador (`npc_ok/grunt_pelea.glb`), cada uno con sus animaciones del juego (`anims`, `camina`, `golpes`), sobre la losa del mapa M plano con utilería del juego (U16, biblioteca), + la interfaz 2D del juego encima (placas, barras de vida, números de daño, barra de lanzamiento, botín que vuela; `_montaje_pelea.py`) y SFX del juego en cada golpe.
> → **Relieve de vez en cuando:** al ACERCAR la batalla, el diorama de esa zona (§3.3) sube desde la losa con la misma textura del mapa M (montañas, volcán, riscos del borde) y, antes de 14 s, baja y deja la losa plana sin corte. Truco: `zocalo` del diorama un poco mayor que el `elev` de la losa (1,7 contra 1,6) → el relieve sale DE la losa y los modelos (que pisan `suelo()` = el máximo de los dos) nunca saltan. No en todas las peleas: en una de cada dos o tres, la más importante.
> → **Animaciones sin bucles feos:** acciones de una vez (despellejar, abrir, morir, saltar) con `bucle=False` y secuencias de entrada-bucle-salida (`KneelStart` → `KneelLoop` → `KneelEnd`), nunca un clip corto en bucle (`Loot` dura 0,5 s y en bucle es el sube-baja). Revisar en `--cuadros` los segundos de cada acción.
> → El modelo del jugador se ADELGAZA a las animaciones que usa (`adelgazar.py`: 98 MB → 20 MB).

### 1.5 Fusión con el kit de Warcraft («fusiónalo con nuestro kit actual», 2-dic)
El «kit actual» del usuario es el de Crónicas de Warcraft: `mg_wow`, los 4 estilos de `nucleo/mg_wow_estilos.py` (original, pergamino, oro y madera; el holograma pasó a madera el 25-nov) y `E.mapa_e`, el mapa 2D ORIGINAL a todo color que rota original → oro → madera → variante 1 → variante 2, con ícono en cada punto (`docs/estilo_secuencia_yt.md` § «CAMBIOS DEL USUARIO AL KIT (25-nov-2026)»). El Atlas no lo sustituye: se reparten el trabajo. Reparto decidido el 2-dic por dirección; si el usuario lo corrige, manda lo suyo.

| Pieza | Cuándo | Cómo |
|---|---|---|
| **Toma Atlas** (FX `video` a cuadro entero, §7.5) | La voz UBICA o RESALTA zonas, recorre una ruta o presenta un lugar, y eso es el centro de la frase: ≥ 2 lugares, una ruta, o un lugar que importa al relato | Papel + losas + capa 2D anclada de `mg_atlas`; 3D grande solo con U1 |
| **`E.mapa_e`** (FX `pantalla`, 3-6 s) | Inserto rápido de UN punto dentro de un clip: dónde está un PNJ, dónde se consigue un objeto, dónde está la puerta | Mapa de zona original con su rotación de estilos; el 5.º campo del punto es el ícono (`ico:<Wowhead>`, cara o pegatina) |
| **Placas de `mg_wow` y `mg_wow_estilos`** (fichas, tarjetas de jefe, rótulos de puesto, tooltips de Wowhead) | Sobre clips o arte, FUERA del mapa | El oro y la madera van solo aquí; nunca encima de una toma Atlas a cuadro entero |
| **Rótulos y tarjetas DENTRO de la toma Atlas** | Siempre | Acabado de `mg_atlas`: caja casi negra con filo dorado y Cinzel; FRIZQT para los nombres del juego (placa verde, cuando exista, §7.4). Nada de oro ni madera encima del mapa: lleva UN solo idioma |

- Un mismo lugar no sale como toma Atlas y como `mapa_e` en el mismo minuto.
- Los íconos son los mismos en las dos piezas (U8, §7.4): `ico:<ícono de Wowhead>`, `caras/<slug>.png` o la pegatina del lugar.
- **Ejemplo de las dos piezas en un video:** `videos/wow_bandas_9dic/efectos.py`. Las tomas K1-K10 son Atlas (`TOMAS`, primero en `FX`). Los insertos «Campamento de Los Vigías / Nelanna y Thera», «Escudero Rowe» o «Kargath: Dientegore» van con su helper `mapa()`, que llama a `E.mapa_e`. Las fichas, tarjetas y rótulos de `mg_wow_estilos` (`ficha_e`, `tarjeta_e`, `rotulo_e`, `peg_e`) van sobre clips. Le falta lo de §7.4: la capa 2D anclada de sus tomas Atlas.

---

## 2. MÉTODO DE DIRECCIÓN (por toma, frase por frase)

La toma se escribe sobre las PALABRAS de la voz (`timeline.json`) y se dirige frase por frase. Para varias tomas a la vez está el skill `disenar-tomas-3d` (`.claude/workflows/disenar-tomas-3d.js`): un director por toma, un revisor y un crítico que busca composiciones repetidas. Sigue este método.

| # | Paso | Qué se decide | Detalle |
|---|---|---|---|
| 1 | **Frase de la voz** | Subrayar el sustantivo concreto y el verbo, y clasificar la frase: ubicación, conteo, tamaño, personaje, ruta, época, dilema, lugar dentro de un lugar, cambio, batalla, humor, corrección o prueba | `atlas3d_gramatica.md` §1 (receta y 2-4 variaciones por tipo) |
| 2 | **Qué debe VER el espectador** | Una sola cosa por segundo: un lugar, una ruta, una cantidad, un suceso (U9) | — |
| 3 | **Modo** | Papel (lo normal), diorama, mundo real o mapa del interior. Árbol en §3.1 | §3 |
| 4 | **Forma real desde su fuente** | Mapa del juego (zona, continente, mazmorra), wow.export o wiki. Contorno con `papel.py zonas()`, `preparar.py zona` o cv2. **Nunca a ojo, nunca una elipse, nunca un corte genérico** | `atlas3d_flujo.md` §2, §3 y §5.4 |
| 5 | **Improvisación ★** | UN elemento propio por toma, el que mejor cuente ESA frase, y por qué lo pide la voz. Si no existe en el kit, se programa | Principios abajo · `atlas3d_gramatica.md` §6 · `atlas3d_capas.md` §9 |
| 6 | **Cámara y profundidad de campo** | Inclinada (`incl` 45-70 = 20-45° desde la vertical), cerca, con deriva lenta, y `desenfoque` SIEMPRE (6-9; 8-10 en rasante). La zona protagonista ocupa del 50 al 70 % del ancho | §3 y `atlas3d_gramatica.md` §3 |
| 7 | **Ritmo** | Algo nuevo cada 2-4 s, cada cosa sobre SU palabra (`W(frase, "palabra")`), limpieza de 0,5-1 s entre ideas y cámara casi quieta mientras se lee | `atlas3d_gramatica.md` §4 |
| 8 | **Anclas para la capa 2D** | Un ancla `[u, v, dy]` por cada rótulo, medallón o tarjeta-foto que irá encima (nombre + dato, nunca solo el nombre) | `atlas3d_flujo.md` §7.2-7.3 |
| 9 | **Registrar** | En el `ESTADO.md` del video, § **«Formas 3D»**, una fila por toma: `toma · modo · escenario · encuadre/cámara · ★` (plantilla y ejemplo en §4.1). Lo construido nuevo va a § «Animaciones nuevas» (§R48) y a este archivo | §4.1 · `atlas3d_gramatica.md` §6.2 |

**Las preguntas que Claude se hace en cada toma:**
1. ¿Qué tiene que VER el espectador en esta frase, en este segundo?
2. ¿Esto pide 3D grande? Solo si es un lugar nuevo, un suceso físico o un remate visual. Si la frase solo dice DÓNDE, va papel + losa.
3. Si pide 3D, ¿diorama (zona contada en general) o mundo real (importa la forma verdadera)?
4. ¿De dónde sale la forma real del lugar? ¿Ya está bajado ese mapa? ¿Lo miré (a 640 px)?
5. ¿Cuál es mi ★ para esta frase? ¿Sale de un sustantivo, de un verbo o de una relación?
6. ¿Esta forma (escenario, corte, encuadre, recorrido de cámara) ya salió en este video o en CUALQUIER video anterior del canal? Si salió, se cambia (§ «Formas 3D» de sus `ESTADO.md` y `chequeo.py --canal <alias>`, §4.1).
7. ¿Cada cosa cae en su palabra? ¿Hay algún hueco de más de 4 s sin nada nuevo?
8. ¿La zona con foco tiene glow? ¿Hay como mucho 3 losas arriba?
9. ¿Se ven las letras del mapa original? ¿Cada punto nombrado tiene su ícono? ¿Cada medallón enseña la cara?
10. ¿La toma termina en el mapa 2D ORIGINAL?

**Los 8 principios para inventar el ★** (salen de las ≈ 22 técnicas que la referencia usa UNA sola vez):
1. **El sustantivo concreto se vuelve objeto:** estandarte, cabeza en caja, ojo, barco. Si existe en el juego, se usa el modelo o el ícono REAL.
2. **El verbo le pasa al mapa:** quemar, inundar, partir, cercar, helar, sembrar, cortar el camino.
3. **La relación abstracta se vuelve objeto de mesa:** balanza, tablón, lista, estatua, moneda.
4. **La interfaz del juego es la prueba o el remate:** misión, tooltip, libro, placa verde.
5. **Lo nuevo nace de lo viejo, en su sitio:** sin corte, con transformación.
6. **El estado cambia en su sitio:** placas que se reescriben, la estatua gris.
7. **Adelantarse al error del espectador:** tachón y corrección.
8. **La escala sale del cuadro cuando la historia sale del lugar:** alejarse, arco, regla.

**Chuleta: tipo de frase → receta base** (las variaciones están en `atlas3d_gramatica.md` §1):

| La voz dice… | Receta base |
|---|---|
| «está en / al sur de / entre» | Zona en losa con glow y rótulos de los vecinos con su dirección escrita («al oeste»). La referencia no usa brújula |
| «tiene tres… / más de 150…» | Numerales o íconos que entran uno por palabra, o un contador |
| «tan grande como» | Silueta de una zona conocida encima, o regla |
| «X, el líder de…» | Medallón con cara + mini del juego + placa; un jefe, con su ataque FUNCIONANDO |
| «marchó a / huyó por» | Flecha del color del bando que se dibuja en 1-2 s, o minis que caminan |
| «en la Primera Guerra / años después» | Etiqueta de época + placa de capítulo + el mapa de esa época |
| «¿hicieron bien?» | Siempre ★: un artefacto inventado (balanza, tablón, casillas) |
| «dentro de la zona, el castillo…» | Sublosa con glow + tarjeta-foto + línea punteada + ★ (Farholde) |
| «antes era… ahora…», «la quemaron» | Cortinilla, o el verbo le pasa al mapa |
| «atacaron / sitiaron» | Rutas enfrentadas + minis + cerco; el clímax en 3D, una vez |
| remate | La interfaz del juego seca, o un 3D corto del remate |
| «no, no es…» / «según el libro» / «nadie sabe» | Tachón · ventana de misión o cita con su fuente · tarjeta «?» |

---

## 3. DOS MODOS DE 3D y la transición 2D → 3D → 2D

**Qué cuenta como 3D grande:** un diorama con `relieve` > .5, el mundo real, un mapa entero en relieve ≥ 3, una losa con `elev` > 4 o un `corte` (los mismos criterios que `chequeo.py`). El mapa entero en relieve y el `corte` se siguen midiendo, pero ya no son recursos permitidos (U5, §3.2 y §6). El papel con losas bajas, minis y flechas NO cuenta: es el «2D» de la referencia y puede estar mucho rato en pantalla. El chequeo avisa pasado el 6 % del video y da ERROR pasado el 8 %, o con un tramo de más de 14 s. En canales SECUENCIA YT manda además §R48: como mucho ~20 s seguidos de animación sin un clip real.

### 3.1 Árbol de decisión
1. **¿La frase solo dice DÓNDE?** → papel + losa con glow (§3.2). Nada de 3D.
2. **¿Presenta un lugar NUEVO, cuenta un suceso físico o remata algo que hay que VER?** → 3D grande de 2 a 14 s. Si no, papel.
3. **¿Importa la forma VERDADERA** (una ciudad, un pueblo, la entrada de una mazmorra, un puente o una fortaleza reales)? → **mundo real** (§3.4). Hay que planearlo: ≈ 11 min y ≈ 115 MB por 12 casillas.
4. **¿Se cuenta la zona EN GENERAL** (valles, bosques, montañas), o es una zona sin terreno exportable? → **diorama** (§3.3; receta completa desde el papel en §3.3.1, y vuelta al mapa de zona en §3.3.2).
5. **¿Es un INTERIOR** (mazmorra, banda, cueva con mapa en la guía del juego)? → **el mapa original del interior**, inclinado y con `desenfoque`, contado con UNA de las variaciones de §3.5 elegida por la frase (K10 es solo una de ellas). Nunca el `corte` genérico.
6. **¿Es una escena con personajes** (fogata, reunión, duelo)? → primero un clip real (§R34). Si no hay clip: diorama con modelos en pose (pendiente en el motor, §8.12).

### 3.2 El papel (el 90 % del tiempo)
- **Vista general (continente o mundo):** `PAPEL(rect)` = `atlas/papel/<rect>_base.jpg`, PLANO (`relieve: 0`), `gris` .25-.3, `orla .35`. **Nunca** todas las zonas levantadas y coloreadas a la vez, **nunca** el recorte de teselas de zonas como base: las teselas no tienen rótulos.
- **Solo sube la zona que nombra la voz:** `ZONA(rect, zona, [(t_sube, t_baja), …], puntos=[…])` = losa con su contorno real, `tinteK .03`, canto oscuro, glow y `polvo` en el borde. Sube en la palabra y se hunde (`elev` → 0, `sale` → 0, `op` → 0) cuando la voz pasa a otra. Máximo 3 arriba (ERROR en el chequeo). En el mapa del mundo, losa más baja (`elev 1.3, grosor .8`).
- **La textura de la losa (desvío conocido, U2):** lo que el usuario pidió es «el mapa de zona con su textura original SOBRE el mapa original», con sus nombres. Hoy `ZONA()` usa `mapas/<rect>.jpg`, el recorte de TESELAS del mapa mundial (mismas u,v que el papel, pero SIN rótulos), así que la zona sube sin sus nombres. **Arreglo previsto** (no construido; va a `papel.py` o a `preparar.py`): registrar el mapa de zona de zamimg (`maps/eses/original/<id>.jpg` ×4, con sus letras) sobre el recorte de teselas del rect, con `cv2` y escala y desplazamiento buscados por correlación (score ≥ .7, como `papel.py` con la pintura del continente). Pegarlo con su máscara de zona (`mascara_zona()` de `mosaico.py`) en una copia de `<rect>_base.jpg` → `<rect>_zonas.jpg`, y usarlo como `textura` de la losa y del diorama (§3.3.2). Es lo que tenía la toma A del kit, cuya base era el mosaico de mapas de zona. Mientras no exista, los nombres se reponen con rótulos 2D (§4.2).
- **Lo que va encima sube con ella:** banderas, modelos, rutas, anclas y puntas de flecha usan `suelo()`, que cuenta las losas levantadas (`pisa: false` = la losa no cuenta). Un pin que cae en la frontera se mete en su zona con `adentro()`. `ZONA` avisa si un punto queda fuera.
- **Close-up de una zona (decidido el 2-dic):** el relieve del mapa (`altura` + `relieve` en una capa `mapa`) **queda PROHIBIDO como recurso**, también en una toma aparte. Era la antigua «toma aparte con el mapa de zona y su `altura`»: K3_hyjal y K4_marjal lo usaron y el chequeo las marca. Lo sustituyen los dos modos del usuario (U5): para enseñar cómo es la zona en general, el **diorama** de esa zona (§3.3, que sube desde el papel y vuelve); para su forma verdadera (ciudad, pueblo, fortaleza), el **mundo real** (§3.4). Una toma de close-up se hace sobre el mapa de zona PLANO (`relieve 0`), con losas, minis y rótulos. La toma B del kit ya no es relieve: es mundo real (`MUNDO = True`).
- **Escalas sin corte:** continente → región → zona con zoom continuo y fundido de textura. Las flechas y rótulos se quedan quietos encima (ref. 333-336 s). Cómo se hace en un video SECUENCIA YT (`efectos.py`), de mejor a peor:
  1. **Dentro de UNA toma** (lo normal): la cámara se acerca sobre el MISMO rect del papel. Si además cambia la textura (papel → mapa de zona o mosaico, en las mismas u,v), dos capas `mapa` fundidas con `op` (`atlas3d_capas.md` §5.1). Su límite es la nitidez: `<rect>_base.jpg` mide 4096 px de ancho, así que vale hasta una zona que ocupe ≈ 1/4 del rect. Más cerca, toma aparte.
  2. **Entre dos tomas** (empalme): las dos cámaras encuadran lo mismo durante el fundido. La regla del kit (§8.8): `u, v` de la zona dentro del rect, y `dist` dividida por el ancho u de la zona. Sirve con cualquier `incl` si los dos mapas están planos, así que **no hace falta el cenital**: con incl > 80 más de 2 s el chequeo da ERROR, y en el kit era incl 89. Empalme a incl ≤ 80, o cenital ≤ 1,5 s. En `efectos.py` el fundido sale del solape de las tomas: la nueva empieza 0,6 s antes de que acabe la anterior (su `g0` = `g1` de la anterior − .6), con `entra=.6` en la nueva y `sale=0` en la anterior. Con dos tomas seguidas sin solape y `entra`/`sale` de .4 en las dos, en el corte se asoma lo que haya debajo (clip o fondo), porque `_env` de `secuencia_fx.py` funde cada una por su lado.
  3. El «empalme» de 0,6 s y la «zambullida» (zoom-blur de 0,45 s) con esos nombres solo existen en `videos/_kit_atlas3d/montaje.py`, que es la demo. En SECUENCIA YT la zambullida no tiene equivalente y no hace falta.
- **Cómo se hace el papel** (copiar `videos/wow_bandas_9dic/atlas/papel/papel.py` + `PAPEL()`/`ZONA()`/`POLZ()`/`adentro()` de su `atlas/tomas.py`; detalle en `atlas3d_flujo.md` §3):
  1. La pintura del continente de Wowhead (`classicplus/maps/<idioma>/original/<id>.jpg`, mejor en español; -3 Reinos del Este, -6 Kalimdor solo en enus, -1 el mundo) → `reescalar.py` ×4.
  2. `papel.py` la alinea con el lienzo del mapa mundial de Wowhead (correlación de máscaras de tierra, score ≥ .7) y arma `<rect>_papel.jpg` en el MISMO rect que el recorte de teselas, para que sirvan los mismos pines y u,v. Entre continentes funde en mar abierto. **Borra solo los rótulos del MAR; las letras del continente SE QUEDAN** (`BORRAR_LETRAS = False`). `<rect>_base.jpg` = el color del papel más el detalle fino del mapa de zonas en la tierra; sin eso, de cerca es un borrón.
  3. Contorno de cada zona = relleno hasta las líneas de frontera de la pintura original (semilla = un pin de la zona; las letras del continente se cierran por su eje), suavizado ×4 → `zonas.json` en coordenadas del lienzo. Se revisa con `_ver.py`.

### 3.3 Modo 1: DIORAMA del mapa pintado (Riverglades)
**Cuándo:** una zona contada en general (sus valles, montañas y bosques), o una zona nueva sin terreno en el juego. En la referencia, los ríos y la costa coinciden 1:1 con el mapa pintado, el color del mapa se proyecta desde arriba, las paredes del borde son de estratos y el mar de papel **nunca sube**.

**Preparar:**
```
python nucleo/atlas3d/preparar.py diorama <mapa_original.jpg> u0,v0,u1,v1 <carpeta/base> [--lado 1024] [--montes 1] [--agua .6] [--detalle .35]
```
- Deja `_rec.jpg`, `_mont.png`, `_alt.png`, `_pin.png` y `_agua.png`. Los valores entre corchetes son los del código; `--lado 2048` desde el `_4k` da una pintura más nítida.
- **Revisar `_mont.png`:** en blanco tiene que quedar SOLO la montaña dibujada.
- **La `caja` del comando** tiene que ser la MISMA que la de la capa `diorama`, y sobre el MISMO mapa que la capa `mapa` de la toma. Así, con relieve 0, el diorama es idéntico al mapa. Con el PAPEL de fondo (lo normal desde el 2-dic) la caja sale del contorno de la zona: receta completa en §3.3.1.
- **Lo que ya existe es una PRUEBA TÉCNICA, no un ejemplo para copiar:** `videos/wow_bandas_9dic/atlas/diorama/prueba_hyjal.json` → `prueba_hyjal.mp4` demuestra que el diorama sube y baja. **No copiar sus tiempos ni su cámara**, porque rompe la regla. Medido el 2-dic con `chequeo.py … --todas` (las tomas «prueba*» se saltan si no): 4 ERROR (sin ★; `incl` 88 = cenital 2,5 s al principio y 2,6 s al final; 10,6 s sin nada nuevo que entre) y 2 AVISO (`desenfoque` 0 al principio y al final). Además, la caja cubre casi todo el mapa, el relieve baja en 2,0 s (la regla es 1,2-1,5) y no lleva `pinturaK`. El JSON de `atlas3d_flujo.md` §5.5 A tampoco es copiable tal cual: le faltan las claves de t = 1,2 y t = 12 que tiene la prueba. Para un diorama de verdad, la receta de §3.3.1.

**La transición, con tiempos** (medida en la ref. 18-31 s). `t0` = la palabra que presenta lo nuevo («apareció»), `tV` = la palabra del contenido («valle»), `t1` = el fin de la frase del lugar. **Sube lento, baja rápido.**

| Fase | Ref. (s) | Dura | Cámara | Capas |
|---|---|---|---|---|
| 0. Papel | 18-20 | — | Inclinada (`incl` 48-55; zona 60-70), deriva lenta | Mapa ORIGINAL con sus letras e íconos; `desenfoque` 5-8 |
| 1. Limpieza | 20,25-20,5 | 0,3 s | Casi quieta | Rótulos 2D, losas y flechas fuera, juntos. La `insignia` cambia en `t0` (0,25 s) |
| 2. Sube el bloque | 21-22,5 | ≈ 1,5 s, easeOut | Arranca una órbita de 25-40° que desacelera y `dist` × .7; la `incl` baja hacia 34-40 (no menos de 34: la pared tapa el valle) cuando el `relieve` pasa de .5, no antes | `relieve: [[t0, 0], [t0+.5, .35], [t0+1.5, .55], …]`; `zocalo .9` y `estratos 1.6` dan el bloque con paredes; `desenfoque` → 9; `polvo` con `area` |
| 3. Bloque → diorama | 22,5-26 | ≈ 3 s | Sigue la órbita | `relieve` → 1 en `tV + .5`. Al pasar .55 brotan los árboles; la textura se funde con la PINTURA (`pinturaK` la separa de la subida). El agua se mueve |
| 4. Diorama | 26-28,8 | ≈ 3 s | Empuje lentísimo (`dist` −5 a −10 %) | Rótulo de zona serif dorado flotando (2D anclado) y UN elemento del juego donde lo pide la voz (edificio, criatura, estandarte). Meterlo cuando `relieve` ya vale 1 (§8.4) |
| 5. Vuelta | 28,8-30 | **≈ 1,2 s** | Sube a casi cenital (`incl` 68-72) y deshace el giro | `relieve: [[t1+.3, 1], [t1+1.0, 0]]`: los árboles se encogen y la pintura vuelve al mapa ORIGINAL; `desenfoque` → 5; rótulo fuera en `t1 + 1.0` |
| 6. Papel otra vez | 30-31,6 | — | Deriva | Marcadores (I, II, III o pines) desde `t1 + .6`. Primer resaltado ≈ 0,8 s después (sublosa + tarjeta-foto + línea, como Farholde) |

- **Lo que no se negocia (la gramática):** una órbita de 25-40° que desacelera, el papel plano alrededor, la vuelta rápida hacia arriba y el final en el mapa ORIGINAL. **Lo que cambia en cada diorama (U7):** el sentido del giro, su amplitud dentro de ese rango, el punto de llegada, el encuadre final y el elemento ★. Dos dioramas con la misma cámara son la misma escena aunque cambie la zona.
- **Orden de cámara y relieve:** la `incl` se queda en 45 o más hasta que el `relieve` del diorama (o del mundo, §3.4) pasa de .5, y vuelve a 45 o más ANTES de que el relieve baje de .5. Con el mapa todavía plano, una cámara baja enseña un papel de canto: el chequeo solo deja bajar de `incl` 45 cuando ya hay 3D grande (diorama con `relieve` > .5) y avisa «cámara rasante sin 3D grande» si se baja antes durante 1 s o más.
- **Falta en el motor:** la referencia sube el bloque semitransparente (21,1-22,5 s). El `op` del diorama solo esconde, no funde (comprobado en `capaDiorama`). Por eso `op: [[t0, .4], …]`, que propone `atlas3d_gramatica.md` §2.2, no hace nada. Hasta que exista, el arranque se suaviza con `pinturaK` más lento que el `relieve`.
- Parámetros completos: `atlas3d_capas.md` §5.4. Recetas en JSON: `atlas3d_flujo.md` §5.5 A.

#### 3.3.1 Receta: PAPEL → ZONA → DIORAMA → PAPEL en UNA toma
**Receta SIN render de prueba (2-dic: ese día no se podía usar la GPU).** Antes de usarla en un video, renderiza `--cuadros` en t0, t0+1,5, tV+0,5, t1+0,6 y t1+1,2 y mira la hoja (§4.1). Es el paso que faltaba entre la regla (papel de fondo, zona en losa con glow, 3D solo cuando hace falta) y el diorama. Todo pasa dentro de UNA toma (escala 1 de §3.2): papel, losa y diorama comparten rect y u,v, así que no hay corte.

**1. Caja y preparación** (una vez por zona; ayudantes de `videos/wow_bandas_9dic/atlas/tomas.py`):
```python
rect, z = "norte_kalimdor", "hyjal"
POL = POLZ(rect, z)                                   # contorno de la zona (zonas.json) en u,v del rect
us, vs = [p[0] for p in POL], [p[1] for p in POL]
CAJA = [round(max(0, min(us) - .01), 4), round(max(0, min(vs) - .01), 4),
        round(min(1, max(us) + .01), 4), round(min(1, max(vs) + .01), 4)]
print(",".join(map(str, CAJA)))                       # Hyjal en norte_kalimdor → 0.052,0.343,0.494,1
```
```
python nucleo/atlas3d/preparar.py diorama videos/<v>/mapas/<rect>.jpg <CAJA> videos/<v>/atlas/diorama/<z> --lado 2048
```
- La pintura sale del recorte de teselas del MISMO rect (`mapas/<rect>.jpg`, o su `_4k` si existe): es el mapa de zona, el mismo que lleva la cara de la losa. `papel.py` deja papel, teselas y `_base` en el mismo rect, así que una caja sirve para los tres.
- Revisar `_mont.png` (arriba).
- **Si el contorno se sale del rect** (Hyjal llega a v 1,04 en `norte_kalimdor`), la caja se recorta en 1 y el bloque sale con una pared recta en ese borde. Dos salidas: que la cámara no mire ese lado, o armar con `papel.py` un rect que contenga la zona entera.

**2. La toma** (cada tiempo sobre SU palabra; `t0` = la palabra que presenta lo nuevo, `tV` = la del contenido, `t1` = el fin de la frase):
```python
FONDO = PAPEL(rect)["textura"]                 # la MISMA imagen que el papel de la toma: con relieve 0, diorama = papel
G = PAPEL(rect).get("gris", 0)
t0, tV, t1 = W("H3", "apareci"), W("H3", "valle"), E("H3")      # frase de ejemplo
g0, g1 = t0 - 3.0, t1 + 3.0                    # g0 ≤ t0 − 2,5: la losa sube 0,8 s, se ve ≥ 0,5 s y se hunde en 1,2 s
L = lambda t: round(t - g0, 3)                 # toma() no pasa pinturaK ni el desenfoque a tiempo local (§4.1)
cu, cv, D = .28, .66, 62                       # centro de la parte visible; dist con la zona al 50-70 % del ancho
s, G0 = 1, -6                                  # sentido y arranque del giro: cambian de un diorama a otro (U7)
capas = [PAPEL(rect, gris=[[g0, G], [t0 - .6, 0], [t1 + 1.3, 0], [t1 + 2.1, G]]),   # el diorama no hereda gris: sin
                                                                                        # gris 0 se ve la costura
         *ZONA(rect, z, [(g0 + .5, t0 - 1.2)]),   # foco con glow; se hunde y se va (op 0) justo en t0: limpieza
         dict(tipo="diorama", caja=CAJA, poligono=POL, textura=FONDO,
              altura=f"{R}/atlas/diorama/{z}_alt.png", pintura=f"{R}/atlas/diorama/{z}_pin.png",
              alto=7, zocalo=.9, estratos=1.6, arboles=dict(n=600, tam=.42, coniferas=.8),
              relieve=[[t0, 0], [t0 + .5, .35], [t0 + 1.5, .55], [tV + .5, 1], [t1 + .3, 1], [t1 + 1.0, 0]],
              pinturaK=[[L(t0), 0], [L(t0 + 1.5), .2], [L(tV + .5), 1], [L(t1 + .3), 1], [L(t1 + .9), 0]],
              op=[[t0 - .45, 0], [t0 - .4, 1], [t1 + 1.1, 1], [t1 + 1.15, 0]]),
         polvo(t0, 1.4, area=CAJA, areaPol=POL, n=90, trozos=30, tam=2.4, vel=2.0, sube=2.0, semilla=7),
         # ★ de la fase 4: lo que pide la voz (el diorama NO es el ★); si es una capa 3D, lleva "estrella": "…"
         # fase 6: marcadores desde t1 + .6 y el primer resaltado ≈ 0,8 s después (si no, hueco al final)
         ]
cam = [dict(t=g0,       u=cu, v=cv, dist=D,       incl=56, giro=G0),
       dict(t=t0,       u=cu, v=cv, dist=D * .97, incl=54, giro=G0 + s * 2),     # deriva lenta en el papel
       dict(t=t0 + 1.5, u=cu, v=cv, dist=D * .8,  incl=44, giro=G0 + s * 24),    # incl < 45 cuando relieve > .5
       dict(t=tV + .5,  u=cu, v=cv, dist=D * .7,  incl=37, giro=G0 + s * 33),    # la órbita desacelera
       dict(t=t1 + .3,  u=cu, v=cv, dist=D * .66, incl=36, giro=G0 + s * 36),    # empuje lentísimo
       dict(t=t1 + 1.0, u=cu, v=cv, dist=D * .85, incl=68, giro=G0 + s * 14),    # vuelta rápida, deshace el giro
       dict(t=g1,       u=cu, v=cv, dist=D,       incl=58, giro=G0 + s * 10)]
toma("H3_valle", g0, g1, capas, cam, sol=[-40, 70, 30],
     desenfoque=[[0, 6], [L(t0 + 1.5), 9], [L(t1 + .3), 9], [L(t1 + 1.0), 5], [L(g1), 6]],
     estrella="«<palabra>» → <objeto o acción> → principio n.º")
```
- **Por qué la losa se va ANTES de t0:** si el bloque sube a través de una losa que todavía está arriba, se cruzan dos texturas (teselas en la losa, papel en el bloque). Así la secuencia es la de la referencia: foco → limpieza (0,3-1,2 s) → sube el bloque.
- **Las cuentas que salen:** 3D grande (relieve > .5) de ≈ t0+1,25 a ≈ t1+0,65; con t1 − t0 ≈ 5 s son ≈ 4,4 s, dentro de los 14 s por tramo. La `incl` baja de 45 solo con relieve > .5 y vuelve a pasar de 45 hacia t1+0,5, con el relieve todavía en ≈ .8. La única clave donde se invierte el giro es t1+0,3 (Fritsch-Carlson frena ahí: es la meseta).
- **Qué mirar en `--cuadros`:** que el bloque salga limpio del papel en t0+0,5 (si se nota el cambio de textura, el `pinturaK` va más lento todavía), que no haya anillo en el contorno (gris 0) y que en t1+1,2 el cuadro sea idéntico al de t0−0,5 sin la losa.
- **Los números de cámara son de ejemplo:** cada diorama real cambia sentido, amplitud, punto de llegada y encuadre final (U7). El chequeo compara contra el video, el canal y `_kit_atlas3d/tomas`, no contra este archivo.

#### 3.3.2 Variante: vuelve al MAPA DE ZONA (depende de `<rect>_zonas.jpg`)
Cuando la historia sigue en la zona después del diorama, el bloque no baja al papel sino al mapa de zona, y la zona se queda arriba en losa con glow. Necesita `<rect>_zonas.jpg` (el papel con el mapa de zona de zamimg pegado en su contorno, §3.2), que **todavía no existe**: hasta entonces, la receta de §3.3.1.
- Diorama y losa usan la MISMA `textura`, `<rect>_zonas.jpg`. Con relieve 0 el diorama queda idéntico a la cara de la losa, así que la losa puede desaparecer encima de él sin que se note.
- El `_pin.png` sale de `preparar.py diorama` sobre esa misma imagen: `python nucleo/atlas3d/preparar.py diorama videos/<v>/atlas/papel/<rect>_zonas.jpg <CAJA> videos/<v>/atlas/diorama/<z>`.
- Cuando el relieve llega a 0, un segundo tramo de `ZONA` sube la losa y el diorama se esconde debajo (`op` → 0). Al final la losa se hunde y la toma termina en el papel (U4).

En tiempo local, con t0 = 4, tV = 6,5, t1 = 9 y una toma de 13 s (`ZONA(rect, z, [(.6, 2.8), (10.0, 11.6)])` con `textura` cambiada; `ZONA` añade solo el polvo de cada subida):
```json
{"de": 0, "a": 13, "sol": [-40, 70, 30], "desenfoque": [[0, 6], [5.5, 9], [9.3, 9], [10, 5], [13, 6]],
 "estrella": "«<palabra>» → <objeto o acción> → principio n.º",
 "capas": [
  {"tipo": "mapa", "textura": "/videos/<v>/atlas/papel/<rect>_base.jpg", "segs": 64, "relieve": 0, "orla": 0.35,
   "falda": "#0d0b08", "gris": [[0, 0.28], [2.2, 0.28], [2.9, 0], [10.8, 0], [11.6, 0.28]]},
  {"tipo": "losa", "poligono": "<POLZ(rect, z)>", "textura": "/videos/<v>/atlas/papel/<rect>_zonas.jpg",
   "tinteK": 0.03, "grosor": 1.2,
   "elev": [[0.6, 0], [1.4, 2], [2.8, 2], [3.5, 0], [10, 0], [10.8, 2], [11.6, 2], [12.3, 0]],
   "sale": [[0.5, 0], [0.95, 1], [3.3, 1], [3.9, 0], [9.9, 0], [10.35, 1], [12.1, 1], [12.7, 0]],
   "op":   [[0.5, 0], [0.6, 1], [3.8, 1], [4.0, 0], [9.9, 0], [10, 1], [12.6, 1], [12.8, 0]]},
  {"tipo": "diorama", "caja": "<CAJA>", "poligono": "<POLZ(rect, z)>",
   "textura": "/videos/<v>/atlas/papel/<rect>_zonas.jpg",
   "altura": "/videos/<v>/atlas/diorama/<z>_alt.png", "pintura": "/videos/<v>/atlas/diorama/<z>_pin.png",
   "alto": 7, "zocalo": 0.9, "estratos": 1.6, "arboles": {"n": 600, "tam": 0.42, "coniferas": 0.8},
   "relieve":  [[4, 0], [4.5, 0.35], [5.5, 0.55], [7, 1], [9.3, 1], [10, 0]],
   "pinturaK": [[4, 0], [5.5, 0.2], [7, 1], [9.3, 1], [9.9, 0]],
   "op": [[2.9, 0], [2.95, 1], [10.6, 1], [10.65, 0]]},
  {"tipo": "polvo", "t0": 4, "dur": 1.4, "area": "<CAJA>", "areaPol": "<POLZ(rect, z)>", "n": 90, "trozos": 30,
   "tam": 2.4, "vel": 2.0, "sube": 2.0, "semilla": 7}],
 "camara": [
  {"t": 0,   "u": 0.28, "v": 0.66, "dist": 62, "incl": 56, "giro": 8},
  {"t": 4,   "u": 0.28, "v": 0.66, "dist": 60, "incl": 54, "giro": 6},
  {"t": 5.5, "u": 0.28, "v": 0.66, "dist": 50, "incl": 44, "giro": -16},
  {"t": 7,   "u": 0.28, "v": 0.66, "dist": 43, "incl": 37, "giro": -25},
  {"t": 9.3, "u": 0.28, "v": 0.66, "dist": 41, "incl": 36, "giro": -28},
  {"t": 10,  "u": 0.28, "v": 0.66, "dist": 53, "incl": 68, "giro": -6},
  {"t": 13,  "u": 0.28, "v": 0.66, "dist": 62, "incl": 58, "giro": -2}]}
```
- Los `"<…>"` se sustituyen por las listas reales (el JSON lo escribe `toma()`, no se teclea a mano). Falta el ★ de la fase 4 y lo de la fase 6.
- El diorama aparece en 2,95 debajo de la losa todavía alzada y la losa desaparece en 3,8-4,0 ya a ras (elev 0 en 3,5): ese relevo es el que hay que mirar en `--cuadros`, igual que la subida de la segunda losa en 10,0-10,8. Aquí el giro va en el otro sentido que en §3.3.1, a propósito.
- La textura de la PAPEL (`_base.jpg` y `gris` .28) es la que usa hoy `PAPEL()`; si cambia, aquí se usa la que use `PAPEL()`.

### 3.4 Modo 2: MUNDO REAL de wow.export (el zoom a Villa del Lago)
**Cuándo:** importa la forma verdadera: una ciudad, un pueblo, una fortaleza en la costa, la entrada de una mazmorra, unas ruinas. Dura de 2 a 6 s y vuelve al papel. Nunca es el fondo de una vista general.

**Cómo** (copiar SOLO el MECANISMO de la toma B de `videos/_kit_atlas3d/tomas.py`, `MUNDO = True`; preparar con `mundo_glb.py`, `atlas3d_flujo.md` §2.9). **De B no se copian los tiempos ni la cámara:** pasa 27,6 s seguidos en el mundo (el tope es 14 s por tramo), no lleva `desenfoque`, baja a `incl` 26 (el mínimo con 3D grande es 30), abre cenital y tiene un hueco de 8 s (chequeo del 2-dic: 3 ERROR y 3 AVISO, más el ★ que falta). Lo copiable es el relevo `mapa` `op` ↔ `mundo` `relieve`/`op`, el `marco` y que todo use las mismas u,v:
- `mapa` del papel de la zona **sin `altura`**, con `op` 1 → 0 en ≈ 1,2 s, y de vuelta 0 → 1 al final.
- `mundo` con `marco` = WorldMapArea de la zona (Crestagrana `[-1570.83, -3741.67, -8575, -10022.92]`), `relieve` .002 → 1 en ≈ 2,5 s y `op` 0 → 1. Al volver, al revés en ≈ 1,2 s.
- Con `marco`, **las u,v del mundo son las del papel**: sirven los mismos pines, modelos y cámaras. Sin `marco` sale girado 180°.
- **Duración y profundidad:** el mundo arriba (relieve > .5) de 2 a 6 s por lo normal y nunca más de 14 s por tramo; `desenfoque` 6-9 todo el rato (8-10 en el plano bajo).
- **Cámara:** la `incl` baja de 45 solo cuando el `relieve` del mundo ya pasó de .5, y vuelve a 45 o más antes de que baje de .5 (igual que el diorama, §3.3). Para enseñar CÓMO es el lugar, plano bajo (`incl` 30-35; de 25 a 30 el chequeo avisa y por debajo de 25 da ERROR) con paneo leve, como la ref. 196-200 s. Para seguir a alguien, `incl` ≥ 65 (las crestas reales tapan). Con un personaje en una cima, `sobre .9`.
- Con el mundo real sobran las casas, el fuerte, los árboles y los faroles hechos a mano.

### 3.5 Interiores: el MAPA ORIGINAL del lugar (no es 3D grande)
Una mazmorra, banda o cueva con mapa en la guía del juego se cuenta sobre ESE mapa: zamimg `maps/eses/original/<id>-<piso>.jpg` ×4 (`atlas3d_flujo.md` §2.5).
- Va inclinado (`incl` 50-58), con `desenfoque` 8 y la ruta interna dibujada.
- La sala sube en losa con su contorno REAL (cv2) y glow.
- Las amenazas se ven funcionando.
- K10 (§5) es el ejemplo del MÉTODO (mapa real + una imagen por frase), no una composición para copiar: reemplazó al corte genérico de montaña. Si el siguiente interior repite su recorrido (portal → túnel → guardias → sala, con la cámara bajando por la ruta), es la misma escena con otro mapa (U7).
- **Otras formas de contar un interior** (cada una sale de lo que dice la voz; ninguna es plantilla):
  1. **Piso por piso:** cada piso del mapa de la guía (`<id>-1`, `<id>-2`…) en el mismo encuadre; al pasar de piso, un fundido entre los dos mapas (`op` de dos capas `mapa`, como las escalas de §3.2) y la ruta sigue por la escalera. Para «abajo está…» o «en el último nivel…».
  2. **La ruta del jugador con la cámara detrás:** la ruta punteada se dibuja y la cámara la sigue de cerca, más baja y con el `desenfoque` alto; las salas se iluminan al paso. Para «tienes que cruzar…» o «el camino pasa por…».
  3. **La sala vista desde la entrada:** la cámara se queda en la puerta mirando hacia dentro y las amenazas aparecen una por una, cada una en su palabra (minis, íconos o el ataque funcionando). Para «al entrar te esperan…».
  4. **Pisos comparados lado a lado:** dos o tres pisos en losas separadas sobre el escritorio, con la misma escala y una línea punteada que une la escalera de uno con la del otro. Para «es más grande que…» o «la versión vieja tenía…» (con la etiqueta de época).

---

### 3.6 Modo 3: INMERSIÓN, el mapa SE CONVIERTE en el lugar (ref. Plaguelands 0:12-0:20; 7-dic-2026)
Detalle cuadro por cuadro en `referencia_plaguelands_itdCdQPT9ug.md` §1. **No está construido.** Piezas P1-P5 de ese doc: `revelado` radial, brasa, fuego/chispas/humo, ambiente de noche y recorrido rasante.
- **Cuándo:** la voz cuenta un SUCESO en un lugar concreto (una ciudad que arde, una peste, una batalla) y hay que METER al espectador. Como mucho 1-2 por video, dentro del ≈ 5 % de 3D grande, y en tramos de 6-10 s.
- **Gramática:**
  1. Nace una brasa naranja en el punto del mapa, en la sílaba del lugar.
  2. Crece hasta un estallido.
  3. El mundo de wow.export se REVELA EN CÍRCULO desde ese punto, con borde de brasa, mientras se sigue viendo el pergamino alrededor.
  4. La cámara baja de cenital a ~35° en ≈ 3 s y vuela rasante (2-4 m) con ambiente de suceso: noche, cielo de color, humo, fuego y luz que parpadea.
  5. Cruza un umbral (puerta, arco, puente).
  6. Remata en contrapicado sobre lo que nombra la voz.
  7. Para volver, al revés en ≈ 1,2 s: sube recta, el círculo se cierra hacia el punto y queda una brasa que se apaga sobre el papel ORIGINAL (U4, sin corte).
- **Diferencia con §3.3 y §3.4:**
  - En el diorama sube un bloque y vuelve.
  - En el mundo real se entra con zoom o fundido.
  - En la inmersión el mapa se convierte en el lugar a partir de un punto, y la cámara entra en él.
- **Chequeo:** la `incl` rasante (< 20, también contrapicado) solo se admite con el revelado completo (radio ≥ el cuadro). El tramo cuenta como 3D grande.
- **U7:** se copia la gramática, nunca la escena. El umbral, el ambiente y el ★ salen de la frase; ni Andorhal ni el mismo recorrido dos veces.

## 4. LISTA DE CONTROL
- **(4-dic, RGC §R54) Antes de todo: UNA toma de prueba dirigida, renderizada y aprobada por el usuario; las demás, con ese estilo.**

### 4.0 El VIDEO entero (antes de diseñar las tomas)
Cada toma puede pasar el chequeo y el video seguir sin parecerse a la referencia. Esto se mira sobre el guion completo (`referencia_azeroth_mapped_out.md` §4, §5 y §7):
- [ ] **Mesa del cartógrafo al abrir y al cerrar** (capa `escritorio`, regla 20), con una composición distinta en cada una. Al cerrar, lacre rojo en el lugar y la lista de preguntas abiertas.
- [ ] **Etiquetas fijas (regla 9):** ÉPOCA arriba a la izquierda (punto naranja = pasado, cian = hoy; hoy existe `mg_atlas.insignia`, de un solo color) y FUENTE debajo (título · detalle); abajo a la izquierda, la procedencia del dato (lore nuevo, lore viejo, novela). La de FUENTE y la de procedencia todavía no están en `mg_atlas` (§7.4).
- [ ] **Capítulos (regla 17):** placa abajo a la izquierda (`mg_atlas.tarjeta_capitulo`) y rosario de sellos I-X arriba a la derecha que se va llenando (`mg_atlas.capitulos`).
- [ ] **Leyenda de colores** abajo a la derecha cuando hay 3 o más bandos en losas. **Citas** abajo al centro con su fuente (`mg_atlas.cita`; solo NPC, libros y Blizzard). **Tarjeta de archivo que crece** a pantalla completa cuando la prueba es un clip o un juego viejo.
- [ ] **Cadencia de cada capítulo:** mapa (dónde) → prueba (clip, archivo o interfaz del juego) → mapa (consecuencia) → artefacto (el dilema) → mapa. En SECUENCIA YT la prueba es el clip real (§R48).
- [ ] **3-4 artefactos de dilema** (balanza, tablón con fichas, lista que se marca, letras resaltadas), ninguno repetido del video anterior del canal (regla 13). Si son código nuevo, cuentan para las ≥ 3 animaciones nuevas de §R48.
- [ ] **Cuotas por minuto de toma Atlas** (la referencia mete unas 40 losas, 25 tarjetas-foto y 15 rutas en ≈ 14 min de mapa): ~3 losas, ~2 tarjetas-foto, ~1 ruta y ≥ 1 ★. En el video entero, ≈ 1 artefacto propio por minuto (22 técnicas que salen una sola vez en 23 min).
- [ ] **REQUISITO 2D:** el plan de la capa 2D (rótulos anclados «nombre + dato», tarjetas-foto con línea punteada, medallones con cara, íconos) está escrito toma por toma ANTES de renderizar. Sin capa 2D la toma Atlas es un mapa mudo, y hoy en `wow_bandas_9dic` no está integrada (§7.4).
- [ ] **Revisión con lentes:** con `efectos.py` listo, el skill `revisar-antes-de-render` (tiene una lente de tomas 3D).
- [ ] **CUOTA Y LUGAR DEL ATLAS (9-dic-2026, el usuario; RGC §R64):** ≤ 30 % del video (Expediente 141 ≤ 10 %), cargado al INICIO como gancho (una toma en el primer minuto, ≥ 60 % de su tiempo en el primer 35 %) y NADA en el último 30 %; la lista de tomas se elige así ANTES de dirigir. `nucleo/atlas3d/cuota.py` lo revisa solo (también dentro de `chequeo.py`, `fab.py <v> chequeo` y `mapa`). El reparto Plaguelands (§R60) vale DENTRO del tiempo de Atlas.
- [ ] **PEDIDO DE EXPORTS POR ZONA, DE UNA VEZ (9-dic-2026, el usuario; RGC §R63):** con la lista de tomas en mano y ANTES de dirigir la primera, `python nucleo/atlas3d/pedido_exports.py <zona> <zona> … --criaturas tiger,ogre,… --video <v>` dice qué tiene ya la biblioteca por zona (árboles, rocas, utilería, criaturas) y escribe `videos/<v>/atlas/pedido_exports.md` con lo que falta y su filtro exacto de wow.export. Se saca TODO de corrido, se indexa (`biblioteca.py indexar`/`convertir`) y queda guardado por zona para los videos siguientes. Nada de ir y volver a wow.export toma por toma (en `wow_oro_60` la primera toma tardó ~8 h, buena parte en ~1 300 acciones de exportar a clics).
- [ ] **Ritmo medido antes de prometer el %:** anotar en el `ESTADO.md` cuánto tarda cada toma (dirección + render) y los segundos de Atlas que salen por hora; el % de Atlas del video y la fecha de publicación se fijan con ese número, no a ojo (el 5-dic se calcularon «~21 h» para ≥ 50 % y Bandas había tardado 3 días con la mitad).

### 4.1 Antes de renderizar (cada toma)
- [ ] **Material mirado:** cada mapa bajado se miró a ≤ 640 px (los 4K, reducidos o recortados) y tiene su línea en `mapas/_fuentes.txt`. El dato del mapa (dónde está cada cosa) se comprobó en el mapa del juego antes de grabar la voz.
- [ ] **§ «Formas 3D»** del `ESTADO.md` lleno, una fila por toma, y comparado con las tomas del video y con TODOS los videos anteriores del canal que usaron el kit (U7). Si ninguno lo usó, se escribe «sin previos con el kit». Plantilla, con filas de ejemplo de lo que ya existe:
  ```
  ## Formas 3D
  | toma | modo | escenario | encuadre / cámara | ★ |
  |---|---|---|---|---|
  | K10_guarida | interior (mapa de la guía) | Guarida de Onyxia, zamimg 2159-1 ×4, plano | portal → túnel → guardas → sala; incl 50-58, dist 34-46, giro −14 → 12 → −10 | sombra de la dragona cruzando la sala |
  | A_intro (kit) | escritorio + papel + losas | mosaico de mapas de zona sobre la mesa, Elwynn y Crestagrana en losa | empuje de dist 150 a 20 hacia el este (u .52 → .75), de incl 30 a cenital 89 (ya no vale: §0) | sin ★ (el escritorio es del kit) |
  | B_crestagrana (kit) | mundo real | Crestagrana de wow.export con `marco` | de cenital a plano bajo (incl 26) en Villa del Lago, recorrido por 4 puntos subiendo y bajando, vuelta a cenital (ya no vale: §3.4) | sin ★ |
  ```
  La columna «encuadre / cámara» es la que se compara: sentido y amplitud del giro, punto de llegada y encuadre final (tabla de U7).
- [ ] **Generar:** `PYTHONUTF8=1 python videos/<v>/atlas/tomas.py`, sin `AVISO` de `ZONA` (puntos fuera de su losa).
- [ ] **`toma()` pasa a tiempo local TODO:** `t0`, `t1`, `t`, `abre`, `camina`, `crecer`, las claves de `relieve`, `elev`, `sale`, `op`, `gris`, `oscuro`, `tinteK`, `sat`, `focoK`, `brilloK`, `pinturaK`, `quema`, `dy`, `zoom`, `intensidad`, `papel`, `vineta`, `faroles_k`, y el `desenfoque` y la `noche` de la escena (`atlas3d_capas.md` §8). El `toma()` de `wow_bandas_9dic` todavía no pasa `abre`, `sat`, `focoK`, `brilloK`, `pinturaK`, `quema`, `papel`, `vineta`, `faroles_k` ni el `desenfoque` de la escena: completarlo al copiarlo.
- [ ] **Chequeo automático** (solo lee los JSON y `atlas.js`; no usa GPU):
  ```
  python nucleo/atlas3d/chequeo.py videos/<v>/atlas/tomas --canal <alias>
  ```
  `--canal` suma como previos las `atlas/tomas` de todos los videos del canal (línea `- canal: <alias>` de su `ESTADO.md`) y `videos/_kit_atlas3d/tomas`. `--previos <carpeta>` añade otras a mano.
  **0 ERROR** (código de salida 0). Desde el 2-dic también son ERROR: más de 3 losas arriba a la vez, huecos de más de 6 s y la toma sin ★ declarado (`toma(…, estrella="«palabra» → objeto o acción → principio n.º")`, y `"estrella"` también en la capa si el ★ es 3D). Lo que la capa 2D mete encima solo cuenta para los huecos si está en `atlas/tomas/_eventos2d.json`. Cada AVISO se lee y se arregla o se justifica. Revisa: profundidad de campo, ángulo de cámara, huecos de más de 4 s, presupuesto de 3D grande, `corte` y formas repetidas, archivos que no existen, parámetros que la capa no lee (typos), losas sin glow o más de 3 arriba, tomas sin ★ propio, tiempos fuera de la toma, claves de cámara incompletas y mapa original tapado. Con un `.json` suelto revisa solo esa toma.
- [ ] **Cuadros de prueba en las palabras clave**, no a intervalos ciegos (local = global − g0):
  `python nucleo/atlas3d/render.py <toma.json> <carpeta> --cuadros <t…>` deja un JPEG de 1920x1080 por tiempo. **Esos no se abren:** se arma con ellos la hoja de 2 columnas de 320x180 (≤ 640 px de ancho; código en `atlas3d_flujo.md` §8, punto 2) y se MIRA la hoja.
- [ ] **Plan 2D de la toma:** al menos un rótulo anclado «nombre + dato» por toma, y una tarjeta-foto con línea punteada por cada lugar que se resalta. Se comprueba en `FAB_FX_FINAL=1 python fab.py <v> fx hoja`, con la capa 2D encima.
- [ ] **Prueba del vacío** en vistas generales y cerca de los bordes: copia de la toma con `fondo` y `falda` magenta, guardada DENTRO del proyecto. Un cuadro con más de 0,3 % de píxeles magenta enseña el vacío.
- [ ] **Un render a la vez:** comprobar que no corre otro render, ni Whisper, ni Chatterbox, ni `reescalar.py`. Nunca matar procesos de otra sesión. Al terminar, `python fab.py avisar "…"`, sin vigilar el render.

### 4.2 Después del render (hoja de cuadros a ≤ 640 px)
- [ ] **Glow:** solo la zona de la que habla la voz está arriba (≤ 3), con su halo; las demás, hundidas y sin línea negra de bisel.
- [ ] **Letras del papel:** se ven las letras gigantes y la textura del mapa original. Ninguna zona coloreada a mano; nada teñido. La zona levantada conserva sus nombres originales: hoy, mientras la losa use teselas sin rótulos, se reponen con rótulos 2D anclados (§3.2).
- [ ] **Caras:** cada medallón o tarjeta de personaje enseña la cara.
- [ ] **Íconos:** cada lugar nombrado tiene su marcador, dentro de su losa y en su sitio real.
- [ ] **Modelos:** con su textura (nada transparente ni morado), del color correcto (el dragón negro no sale rojo), de frente o hacia donde avanzan, con la armadura puesta, y los dragones en `Fly`.
- [ ] **Terreno:** casas no enterradas, ciudades no derretidas, sin grumos; flechas con arco limpio que no cruzan la cámara.
- [ ] **Cámara:** nunca se ve el vacío café ni el cielo tras el borde; no tiembla; el foco del `desenfoque` cae en lo que importa.
- [ ] **Tiempos:** cada efecto cae en SU palabra y ningún evento queda fuera de la toma.
- [ ] **Nada repetido:** la forma de la toma no repite otra del video ni de ningún video anterior del canal (U7), y tiene su ★.
- [ ] **Vuelta:** la toma termina en el mapa 2D ORIGINAL.
- [ ] Al rehacer una toma, hoja **antes|después** en `render/_revision_<fecha>/<toma>_antes_despues.jpg`.

### 4.3 Ya dentro del video
- `python fab.py <v> fx --seco` (cada FX con su segundo) · `FAB_FX_FINAL=1 python fab.py <v> fx hoja` (cada animación en su cuadro final, R04-8) · `python videos/<v>/_promesas.py` · `python fab.py <v> chequeo`.
- **Ojo:** el chequeo de narración (`nucleo/chequeo_yt.py`, `clase()`) no ve lo que enseñan las tomas `video`. Lo dicho durante una toma 3D sale como «falta» aunque se vea: revisarlo con `_promesas.py` y a mano.
- En el MASTER, cada cita que la voz manda escuchar se oye (R04-10). Antes del render del MASTER está el skill `revisar-antes-de-render`, que tiene una lente de tomas 3D.

---

## 5. EJEMPLO DEL MÉTODO: `K10_guarida` (`videos/wow_bandas_9dic/atlas/tomas.py`, al final)

**Qué se copia y qué no.** Se copia el MÉTODO: el mapa real del lugar como base, una imagen por frase sobre su palabra, cada amenaza funcionando y el ★ sacado del guion. **No se copia la composición** (portal → túnel → guardas → sala con la cámara siguiendo la ruta, la sala en losa roja, la sombra que cruza): repetirla en otro interior es reciclar la forma (U7; otras formas en §3.5). Y todavía tiene fallas abiertas (al final de esta sección): `abre` en segundos globales, un hueco largo, sin ★ declarado y la capa 2D sin integrar.

**Antes:** la Guarida de Onyxia salía con el corte lateral genérico de montaña, el mismo de otras 5 tomas. El usuario lo rechazó (U7).
**Ahora:** la base es SU mapa, el de la Guía de mazmorras (zamimg `2159-1` ×4), inclinado, con el título «GUARIDA» pintado a la vista. Cada frase recibe su imagen. Dura 20,4 s (global 22:10,3-22:30,7). **No usa nada de 3D grande y lo cuenta todo.**

| Local (s) | La voz | Lo que se ve | Código (resumido) | Por qué |
|---|---|---|---|---|
| 0-1,5 | «Ya con el **amuleto**, la guarida.» | El mapa original de la mazmorra; en el portal se enciende un sello de runas rojo que gira | `mapa` `2159-1_4k.jpg`, `relieve 0`, `gris .05` · `sello` en `PORTAL`, `t0=tAm-.2`, `dur 1`, `gira 6`, `haz 7`, `#ff5a2a` | El amuleto es la llave: el ★ es el acceso que se abre. La forma sale de su fuente, no de una plantilla |
| 3,5-8 | «En el túnel de entrada hay **huevos** que se abren si te acercas» | Una ruta punteada baja por el túnel REAL del mapa; las nidadas se abren a su paso y salen 3 crías volando | `ruta` `TUNEL` (13 puntos sobre el pasillo dibujado), `t0=tHu-.6` · `huevos` `NIDOS`, `abre=tHu+.9`, `cada .35` · `crias(tHu+1.1+i*.7, …)` | El verbo le pasa al mapa: la ruta ES el que se acerca (principio 2) |
| 7,7-11,8 | «y antes de Onyxia, cuatro **guardas** onyxianos con nova de fuego» | Cuatro novas en el pasillo de la sala, escalonadas 0,3 s, que se repiten cada 1,5 s | `nova` ×4 en `GUARDAS`, `t0=tGu+.1+i*.3`, `t1=tOn+.6`, `cada 1.5`, `radio 3.4` | Lo nombrado se ve FUNCIONANDO (U9), no escrito |
| 10,9-12 | «Y Onyxia tiene **tres** fases.» | La sala sube con su contorno real, la textura del mismo mapa, glow rojo y polvo; el resto del mapa se apaga un poco; la sombra de la dragona cruza la sala por encima | `losa` `SALA_POL` (cv2, 28 vértices), `textura 2159-1_4k`, `tinteK .03`, `elev 0→1.6`, `sale 0→1`, `brillo #ff4a2a`, `brilloAncho 2.6` · `polvo` en `SALA_POL` · `mapa.gris .05→.22` · `modelo` dragón `soloSombra`, `camina` | Resaltar = levantar con glow (U3). No hay modelo de Onyxia en `wx/`: su sombra cuenta su presencia sin enseñar un modelo equivocado (★) |
| 12-17,7 | «En la primera, del cien al sesenta y cinco por ciento de vida, pelea en el suelo.» | **Nada nuevo: hueco de 5,9 s** (con el chequeo de la noche del 2-dic, 6,5 s de 11,2 a 17,7 = ERROR) | — | **Falta un ★.** Propuesta: barra de vida de Onyxia anclada a `sala` que baja de 100 a 65 % en «sesenta y cinco», o su medallón con la cara en «Onyxia» |
| 17,7-20,4 | «Su **aliento** de llamas quema todo lo que tenga enfrente» | El aliento barre la sala desde donde está ella | `aliento` `de=ONY`, `a=[.675, .52]`, `t0=tAl-.1`, `dur 2.6`, `barrido 28`, `ancho 26` | El ataque se ve funcionando, sobre su palabra |

```python
MAZ = f"{R}/mapas/mazmorras"
g0, g1 = F("o_fases_0") - .2, W("o_fases_2", "barrido") - .5          # ventana amarrada a la voz
tAm = W("o_fases_0", "amuleto") if any(...) else g0 + .6               # palabra que quizá no está (Whisper)
tHu, tGu, tOn, tAl = W("o_fases_0", "huevos"), W("o_fases_0", "guardas"), W("o_fases_1", "tres"), W("o_fases_2", "aliento")
SALA_POL = [[.6758, .2025], ...]                                       # contorno REAL de la sala (cv2), no ELIPSE()
capas = [dict(tipo="mapa", textura=f"{MAZ}/2159-1_4k.jpg", segs=64, relieve=0, orla=.3, gris=[[g0, .05], [tOn, .22]]),
         dict(tipo="sello", u=PORTAL[0], v=PORTAL[1], radio=2.6, color="#ff5a2a", t0=tAm - .2, dur=1.0, gira=6, haz=7),
         dict(tipo="ruta", ruta=TUNEL, t0=tHu - .6, dur=tGu - tHu + .8, color="#ffe1a0", ...),
         dict(tipo="huevos", puntos=NIDOS, tam=.75, abre=tHu + .9, cada=.35, semilla=4)]   # ¡`abre` no pasa a local!
# + una cría por cada 2 nidos (crias(), escalonadas .7 s) y una "nova" por guarda (t0 escalonado .3 s, cada=1.5)
capas += [dict(tipo="losa", poligono=SALA_POL, textura=f"{MAZ}/2159-1_4k.jpg", tinteK=.03, grosor=1.0,
               elev=[[tOn - .2, 0], [tOn + .7, 1.6]], sale=[[tOn - .3, 0], [tOn + .2, 1]], brillo="#ff4a2a", brilloAncho=2.6),
          polvo(tOn - .2, .9, poligono=SALA_POL, ...),
          dict(tipo="modelo", gltf=DRAGON, ..., soloSombra=True, camina=[...]),
          dict(tipo="aliento", de=ONY, a=[.675, .52], t0=tAl - .1, dur=2.6, barrido=28, ancho=26, dy=1.8)]
cam = [...]   # 7 claves: portal → túnel → guardas → sala; incl 50-58, dist 34-46, giro -14 → 12 → -10
toma("K10_guarida", g0, g1, capas, cam, sol=[-40, 70, 30], desenfoque=8, focoRango=.2,
     anclas=dict(portal=[*PORTAL, 2.0], tunel=[.44, .46, 1.0], guardas=[.676, .68, 1.0], sala=[*SALA, 3.0]))
```

**Cámara:** 7 claves, una por idea de la voz, que siguen el recorrido del jugador (portal → túnel → guardas → sala). `incl` 50-58 (32-40° desde la vertical), `desenfoque 8` y `focoRango .2`. **No es una deriva sin paradas:** la curva (Fritsch-Carlson) frena a 0 cada canal en la clave donde se invierte o se repite, y aquí hay varias: el `giro` y la `v` se invierten en 7,74; la `incl` en 6,28 y 11,17; la `dist` se repite de 0 a 4,08 y se invierte en 6,28, 7,74 y 11,17; la `u` se repite al final (17,79 → 20,37). Esas paradas caen en ideas nuevas de la voz (guardas, Onyxia), así que funcionan como pausas para leer. Para una deriva continua de verdad, cada canal tiene que ser monótono (siempre sube o siempre baja) entre la primera y la última clave. Las 4 anclas quedan listas para la capa 2D: «GUARDAS ONYXIANOS / nova de fuego» y el medallón de Onyxia (patrón en `atlas3d_flujo.md` §7.2; todavía sin integrar).

**Lo que todavía falla (chequeo del 2-dic; comprobado otra vez esa noche: 3 ERROR):**
1. **ERROR:** `huevos.abre = 1335.33` se quedó en segundos globales en una toma de 20,4 s: **los huevos nunca se abren.** Arreglo: que `toma()` pase `abre` (y los demás campos de §4.1) a local, y volver a renderizar.
2. **AVISO**, y ERROR con el chequeo de la noche del 2-dic: el hueco de 11,2 a 17,7 s, que se llena con el ★ propuesto en la tabla.
3. **ERROR (nuevo):** la toma no declara su ★ (`estrella=` en `toma()`, §4.1). El ★ de hoy (la sombra de la dragona) se escribiría, por ejemplo: «Onyxia» → su sombra cruza la sala sin enseñar un modelo equivocado → principio 1.
4. **La capa 2D no está integrada:** las 4 anclas están listas pero no hay rótulo «GUARDAS ONYXIANOS / nova de fuego» ni medallón encima (§7.4).
5. Los cuadros de prueba de `render/_K10/` (21:34) son de la versión anterior, con elipse: alrededor de la sala se nota la línea negra del bisel de la losa hundida. De ahí salen dos lecciones: el contorno real con cv2 y la losa que se oculta sola con `sale` ≈ 0 (§8.5).

---

## 6. PROHIBIDO

| Prohibido | Por qué | En su lugar |
|---|---|---|
| **Corte lateral genérico** (capa `corte` como plantilla; `corte_hyjal()`, `corte_rn()`, `orcos()`, `crias_corte()`) | U7: «hablas de Illidan dentro de una montaña y no era así» | El mapa original del lugar (§3.5) o su forma real. Un `corte` solo si el lugar es así DE VERDAD, una vez por video y con `"motivo"` en la capa |
| **Borrar o tapar las letras del mapa**; teñirlo, ponerle sepia u holograma; `gris`/`oscuro` > .5 | U2 y §R44 | El papel original con sus letras; resaltar con losa y glow |
| **3D todo el tiempo**, o usarlo para UBICAR | U1 | Papel + losa; 3D grande ≈ 5 %, de 2 a 14 s, siempre de vuelta al 2D |
| **Vista general con todas las zonas en relieve o cada una de su color**; subir el mapa entero en relieve en una vista general (K3 y K4) | U2: «se ve feo» | `PAPEL()` plano + solo la zona nombrada en `ZONA()` |
| **Relieve del mapa entero en un primer plano de zona** (`altura` + `relieve` ≥ 3 en la capa `mapa`, aunque la cámara esté cerca; decidido el 2-dic) | U5: el 3D sale de la zona, no del mapa entero; el chequeo lo cuenta como 3D grande | Diorama de la zona (§3.3, receta §3.3.1) o mundo real (§3.4) |
| **Plantillas repetidas:** la misma caja de diorama con el mismo encuadre, el mismo escritorio, la misma secuencia de cámara, el mismo contorno en varias tomas | U7 | Una forma por toma, registrada en «Formas 3D» y comprobada con `chequeo.py --canal <alias>` |
| **Mapas inventados** (elipses, rectángulos, contornos a ojo) cuando existe el original | U7, U8 | Mapa del juego + contorno con `zonas.json`, `preparar.py zona` o cv2 |
| **Losa o punto fuera de su zona pintada**, y «arreglarlo» bajando la losa o moviendo la cámara (4-dic: Elwynn sobre «DEL ESTE» por una `orla` .35 en un papel de .15) | U15: el papel es el mapa ORIGINAL; si la zona no calza, el espectador ve el mapa mal puesto | `orla` medida de la textura (`PAPEL()`), `chequeo.py` (12) sin ERROR y el primer cuadro de la losa mirado contra la frontera pintada |
| **Losas con tinte fuerte** (`tinteK` por defecto = .5 lava el mapa) | v2: no se veía el mapa | `tinteK .03`; el color de facción (.3-.5 con `tinte`) solo para territorios |
| **Fantasma, silueta o brillo en personajes** | U10 | El modelo con su textura |
| **Tarjeta de personaje sin cara** | U8 | Retrato recortado desde arriba |
| **Corte seco entre escalas de mapa** o del 3D al papel | U4 | Dentro de una toma, dos capas `mapa` con `op`; entre tomas, empalme con solape de 0,6 s en `efectos.py` (`entra=.6` / `sale=0`, §3.2) y la cámara en movimiento; del 3D, aplanado |
| **Regiones teñidas vistas de cerca**; `opMax` > .2 | De cerca son una sábana de color | `opMax` ≤ .2 y apagarlas antes de acercarse |
| **Más de 3 losas arriba**; losa que sube sin glow (`brillo: false`) | U3 | Hundir la anterior al pasar a otra |
| Rutas `C:\…` en el JSON; `Math.random` o relojes en una capa; varios renders a la vez; matar procesos de otra sesión | El motor es determinista y lo sirve `servidor.py` | URL `/videos/...`; `rnd(semilla)`; un render a la vez |

---

## 7. MAPA DE DOCUMENTOS Y PIEZAS DEL KIT

### 7.1 Qué abrir y para qué
| Documento | Ábrelo cuando… |
|---|---|
| **`docs/estilo_atlas3d.md`** (este) | Siempre, primero: reglas, método, modos, lista de control, ejemplo, prohibido y lecciones |
| `docs/atlas3d_gramatica.md` | Vas a dirigir una frase: receta por tipo de frase con variaciones (§1), la transición medida (§2), cámara (§3), ritmo (§4), acabado y paleta (§5), catálogo de ★ y método (§6), antipatrones (§7), piezas que faltan (§8) |
| `docs/atlas3d_capas.md` | Vas a escribir capas: cada uno de los 23 tipos con sus parámetros y valores por defecto comprobados contra `atlas.js`, `claves()`/`P()`/`suelo()`, cámara, qué capa para qué frase (§6), recetas de los dos modos (§7), tiempos locales (§8), cómo programar una capa nueva (§9) |
| `docs/atlas3d_flujo.md` | Vas a producir: material original (mapas, mazmorras, wow.export, mundo real), `papel.py`, `preparar.py`, `tomas.py` y sus helpers, contorno con cv2, `render.py`, integración en `efectos.py` (FX `video`, capa 2D anclada, tarjeta-foto), revisión, trampas y la propuesta de helpers para el kit (§10) |
| `docs/referencia_azeroth_mapped_out.md` | Quieres ver cómo lo hace la referencia: tabla escena por escena (0-1380 s), la transición cuadro a cuadro, cuándo usa 3D, sus 41 técnicas y sus 20 reglas de dirección |
| `nucleo/atlas3d/chequeo.py` | Antes de cada render (§4.1). Los umbrales son constantes al principio del archivo |
| RGC §R51 · §R44 · §R34 · §R48 | Las reglas globales de las que salen U6-U9 |
| `.claude/workflows/disenar-tomas-3d.js` (skill `disenar-tomas-3d`) | Dirigir varias tomas a la vez con director, revisor y crítico |

### 7.2 Archivos del kit
| Pieza | Qué es |
|---|---|
| `nucleo/atlas3d/atlas.js` + `atlas.html` | Motor three.js r160. `?escena=<json>` → `window.cuadro(t)` dibuja el instante t (determinista) y `window.anclas()` da `{id: [x, y, visible]}` en píxeles |
| `nucleo/atlas3d/render.py` | Edge sin ventana (Playwright, ANGLE d3d11), 15-23 cuadros/s a 1080p. El tamaño sale de `ancho`/`alto` de la toma (1920x1080 si no están). Usos:<br>`<toma.json> <salida.mp4> [--fps 30]` → mp4 (H.264 CRF 15) + `<salida>.anclas.json`<br>`<toma.json> <carpeta> --cuadros t1 t2 …` → `a3d_<toma>_<t:05.2f>.jpg` de 1920x1080, uno por tiempo (para la hoja de §4.1, no para abrirlos)<br>`… --cuadros t1 t2 … --png` → los mismos en PNG con alfa<br>`<toma.json> <salida.mp4> --png` (sin `--cuadros`) → `<base>_color.mp4` + `<base>_alfa.mp4` (CRF 14) + `<base>.anclas.json`, para componer encima de otra cosa<br>`<toma.json> --url` (sin carpeta) → imprime la dirección para verla en vivo y espera Enter: necesita una terminal interactiva |
| `nucleo/atlas3d/chequeo.py` | Chequeo de calidad de los JSON antes del render (§4.1) |
| `nucleo/atlas3d/servidor.py` | Sirve `C:\FabricaAnimaciones` al navegador (`/videos/...`, `/nucleo/...`) y hace de puente a wow.zamimg.com en `/zam/...` |
| `nucleo/atlas3d/preparar.py` | `alturas` (relieve desde el color) · `zona <mapa> u,v` (polígono hasta las líneas de frontera) · `diorama` (§3.3) · `foco` (máscara; usarla poco) |
| `nucleo/atlas3d/reescalar.py` | Real-ESRGAN x4plus por mosaicos de 256 en GPU (la red RRDBNet está escrita ahí porque basicsr no importa), mezcla 80/20 con Lanczos. Pesos en `E:\FabricaAnimaciones\modelos_ia\realesrgan\` |
| `nucleo/atlas3d/rotulos_mapa.py` | **Obligatorio tras `reescalar.py` (22-dic, RGC §R82):** letras del mapa nítidas. `leer <id_zona> <json>` → corregir textos → `pintar <id_zona> <json> <mapa_4k> <salida>`. Textos ya revisados en `videos/_kit_atlas3d/mapas/rotulos/` |
| `nucleo/atlas3d/mosaico.py` | Mosaico de mapas de zona en su sitio real (UiMapAssignment de wago.tools): `<config.json>` → `mosaico.jpg` + `.json` con `rect_uv` y `poligonos` (GrabCut). Al acercarse se ve el mapa de LA zona |
| `nucleo/atlas3d/adelgazar.py` | `<in.glb> <out.glb> [anims…]`: deja ~20 animaciones (100 MB → 5-22 MB). Sin esto el navegador se queda sin memoria |
| `nucleo/atlas3d/mundo_glb.py` | Mundo REAL: Blender sin ventana + el complemento de wow.export arman las casillas OBJ (terreno + WMO + M2 + agua) en UN GLB. `"C:/Program Files/Blender Foundation/Blender 4.2/blender.exe" -b -P nucleo/atlas3d/mundo_glb.py -- <carpeta maps/azeroth> <salida.glb> 35_48 36_48 … [--con-interiores]` (12 casillas de Crestagrana ≈ 115 MB, ~11 min). El complemento de wow.export se carga de la ruta fija `E:\Herramientas\wow.exportddon` (E: conectado). Quita interiores de WMO (`--con-interiores` los deja). Utilería suelta: `… -P nucleo/atlas3d/mundo_glb.py -- --doodads <carpeta_salida> <modelo1.obj> …` (`--doodads` va justo después de `--`; un GLB por modelo) |
| `nucleo/mg_atlas.py` | Capa 2D en PIL, todo `f(img, t, …)` (§7.4) |
| `nucleo/atlas3d/viaje.py` | U17: claves de cámara del VIAJE mapa → escena (`viaje`), del regreso (`regreso`), del retroceso que endereza (`endereza`) y minis escalonados (`escalonar`) |

### 7.3 Escena: los tipos de capa (detalle completo en `atlas3d_capas.md` §3-§5)
Claves de la escena: `de`, `a`, `sol`, `noche`, `luz`, `fondo`, `desenfoque` (claves; px a 1080p), `focoRango`, `curva`, `camara` (claves `{t, u, v, dist, incl, giro[, y, fov, sobre, lineal]}`; `lineal: true` en una clave hace recto el tramo que llega a ella, y solo funciona con `"curva": false` o con 1-2 claves, porque con más claves manda la curva de Fritsch-Carlson, §8.2), `anclas`, `anclasXYZ`, `capas`, `ancho`, `alto`. `u, v` = fracción del mapa (0, 0 arriba a la izquierda); el mapa mide 100 unidades de ancho; cualquier valor animable acepta `[[t, v], …]`.

| Capa | Qué hace |
|---|---|
| `mapa` | El mapa ORIGINAL (papel, zona o mazmorra); relieve opcional en UNIDADES; `suavizar`, `aplanar`, `orla`, `gris`, `foco`. Va primera |
| `losa` | Zona recortada que sube con canto, sombra y GLOW (`brillo`, `brilloAncho`, `brilloK`); es suelo |
| `region` | Zona teñida pegada al relieve, con borde que late (cerco, territorio sobre relieve) |
| `diorama` | Modo 1: la zona sube del papel como maqueta pintada y vuelve |
| `mundo` | Modo 2: el mundo real de wow.export alineado al papel con `marco` |
| `escritorio` + `vela` | Mesa del cartógrafo con utilería del juego, papel ondulado y quemado, vela con luz y sombras (abrir y cerrar; otra composición en cada video) |
| `flecha` | Cinta heráldica 3D en arco limpio, con filete de oro, punta de lanza, destello y sombra |
| `ruta` | Línea punteada que se dibuja (cabeza siempre roja: `punta: false` si no encaja) |
| `luces`, `bandera`, `polvo`, `niebla`, `arboles` | Faroles uno a uno · estandarte que sube y ondea · bocanadas y terrones · bruma · bosque procedural |
| `modelo` | Modelo del juego (PNJ, criatura, WMO): `entra`, `camina`, `vuela`, `adjuntos` (`hombroL`, `hombroR`, `manoR`, `manoL`, `cabeza`), `soloSombra`, `tono` |
| `sello`, `pozo`, `arbol_mundo`, `aliento`, `huevos`, `nova` | Piezas nacidas de un guion el 2-dic (K10 y otras). Son ejemplos de ★: se reutilizan como pieza, nunca con la misma composición |
| `huellas`, `mirada`, `ventisca` | Piezas del 2-dic para `videos/_atlas_tamriel`: pisadas de bota a paso constante por una `ruta` («siete mil pasos», con contador 2D) · rayo fino de un punto alto a otro con destello («desde su cumbre se ve…») · remolino de copos que en `abre` se aparta (pasar `abre` a local). Parámetros en su cabecera de `atlas.js` y en `atlas3d_capas.md` §5.19; adaptación completa en §10. Mismo trato: pieza reutilizable, composición nueva |
| `luz` | Luz puntual de color con halo |
| `corte` | Montaña genérica vista de lado. **PROHIBIDA como plantilla** (§6) |

### 7.4 Capa 2D (`mg_atlas.py`)
- **Fijas:** `insignia` (época arriba a la izquierda), `capitulos(n, activo, t_cambio)` (sellos de cera I-II-III), `banner`, `tarjeta_capitulo(numero, titulo, sub)`, `rastreador_capitulos(nombres, activo, t_cambio)`.
- **Ancladas a un punto 3D:**
  - `rotulo(xy, titulo, sub, lado=arriba|abajo|izq, color)`: siempre nombre + dato.
  - `rotulo_zona(xy, titulo, etiqueta)`: etiqueta que se estampa («NO AYUDARÁ», «TOMADO»).
  - `medallon(xy, retrato, nombre, sub, color)`: se ve la CARA.
  - `cartel_busca(xy, retrato, nombre, recompensa)`, `conector(a_xy, b_xy, texto)`, `vuela(a_xy, b_xy, icono)` (el ícono vuela en arco con estela).
- **Interfaz del juego:**
  - `mision(titulo, texto, retrato, resaltar=[(frase, t)], boton=("Aceptar", t), objetivo)`: el texto se escribe, un marcador barre la frase clave y el botón se pulsa.
  - `carta(icono, nombre, texto, resaltar)`, `dialogo`, `rastreador(objetivos=[(txt, t_entra, t_hecho)])`, `tooltip`.
- **Marcas:** `sello` (NEGADA, LO ERA…), `esquematico`, `cita`, `tablero(cartas=[(retrato, nombre, sub, t_entra, sello, t_sello)])`.
- **Acabado:** `tiltshift` + `gradacion`.
- **Fuentes:** Cinzel (OFL, en `nucleo/datos/fuentes_atlas/`); FRIZQT y MORPHEUS del juego, que se leen de `E:\FabricaAnimaciones\wowexport\fonts` y **no se versionan**.
- **Faltan** (`atlas3d_gramatica.md` §8): `tarjeta_foto` (boceto probado en `atlas3d_flujo.md` §7.3), la placa de nombre verde, el punto de época naranja o cian con la línea de FUENTE, el subtítulo del `rotulo` en oro, `regla`, `tachon`, `silueta`, `contador`, la leyenda de colores y `fx_anclas` en `nucleo`.
- **U17 (3-dic-2026), ya en `mg_atlas.py`:** `tarjeta_foto`, `placa_nombre` (verde del juego), `pildora_epoca`, `cintilla_fuente`, `tarjeta_video`, `placa_veredicto`, `icono_dato`, `comparador`, `Anclas` y, sobre cuadros, `destapa` (el VIAJE), `niebla_corte`, `funde`, `regradua`. Cámara del viaje, del regreso y del retroceso que endereza: `nucleo/atlas3d/viaje.py`. Parámetros en `atlas3d_capas.md` §5.20.
- **REQUISITO antes del siguiente video con el kit (2-dic-2026; `tarjeta_foto`, placa verde y época + FUENTE ya existen desde el 3-dic, falta `fx_anclas` en `nucleo`):** subir a `nucleo/mg_atlas.py` `fx_anclas` (el `capa_anclas()` de `atlas3d_flujo.md` §7.2), `tarjeta_foto` (§7.3 de ese doc), la placa de nombre verde y la etiqueta de época + FUENTE. Sin ellas la toma Atlas sale como un mapa mudo, que es lo que le pasa hoy a `wow_bandas_9dic`. Cada una cuenta como animación nueva para §R48 del video en que se construya. Mientras no existan, se copian a mano al `efectos.py` del video.
- **Ícono en cada punto del mapa (U8, R44):** no existe una capa de ícono en el 3D, así que por defecto el ícono es 2D anclado:
  - Se arma con `mg_wow._mini_icono("ico:<nombre de Wowhead>", lado)` (cuadrado, con fondo) y se pega con `MA.pegar(img, ico, *P(id), centro=True)` en la posición del ancla, dentro de una pieza de `capa_anclas()`. Hasta que exista `mg_atlas.icono()`, así.
  - **De dónde sale cada ícono:** los íconos del juego en zamimg, con `mg_wow.icono(nombre, tam)`, que los baja una vez a `nucleo/datos/iconos_wow/` (ya hay 255: `achievement_zone_elwynnforest`, `achievement_zone_durotar`, `achievement_boss_onyxia`…); para un personaje, su cara de `caras/` (recorte desde arriba, R44); para una cosa, su pegatina de `pegatinas/`. `_mini_icono("ficha:<ruta>")` recorta una foto desde arriba.
  - **Qué marcador va en cada caso:** `bandera` solo para estandartes o para decir quién controla el lugar; la mini del juego (`modelo`) cuando alguien o algo ESTÁ ahí y se mueve; el ícono para todo lo demás. Los íconos pintados en el mapa original cuentan si se ven en el cuadro.

### 7.5 Flujo de producción en 7 pasos (detalle en `atlas3d_flujo.md`)
1. **Voz:** con la VOZ DEL CANAL (Crónicas de Warcraft: `MOTOR="remy_eleven"`, `eleven_v4_turbo`) → `timeline.json` con las palabras de Whisper. Cada efecto cae en su palabra con `W(frase, "palabra")`.
2. **Material ORIGINAL:**
   - mapas de zona y de mazmorra de zamimg, pinturas del continente y recortes de teselas del mapa mundial de Wowhead (todo en UN lienzo, con `_pins.json`);
   - `reescalar.py` ×4 en todo mapa al que la cámara se acerca; `mosaico.py` para la escala de región;
   - modelos de wow.export (build Forever, GLB con animaciones, en `videos/_kit_atlas3d/wx/`, compartido y sin versionar), pasados por `adelgazar.py`;
   - mundo real con `mundo_glb.py`.
3. **Papel:** `atlas/papel/papel.py` → `<rect>_base.jpg` + `zonas.json`, con las letras intactas.
4. **Preparar:** `preparar.py alturas | zona | diorama | foco`.
5. **Tomas:** `atlas/tomas.py`, con todo en segundos GLOBALES amarrados a la voz → `tomas/<toma>.json` + `_lista.json` (`toma()` pasa a local). Después `chequeo.py` y `--cuadros`.
6. **Render:** `render.py`, una toma a la vez (`atlas/_render_todas.sh` las pone en fila).
7. **Integrar:**
   - En SECUENCIA YT: la toma a cuadro entero como FX `video` (primero en `FX`, con `_LUGARES` en el `nombre`) + capa 2D anclada (`capa_anclas`). El paso sin corte entre dos tomas seguidas es el solape de 0,6 s con `entra=.6` / `sale=0` de §3.2 (escala 2).
   - En una demo: `videos/_kit_atlas3d/montaje.py` (`TRAMOS`, «empalme» = fundido de 0,6 s cuando las cámaras coinciden, «zambullida» = zoom-blur de 0,45 s; nuestra, 1-2 por video como mucho). **Esos dos nombres solo existen en la demo:** en `efectos.py` no hay función «empalme» ni «zambullida».
   - Audio: voz + OST oficial con *ducking* + SFX de la biblioteca.
- **Retratos:** el mismo modelo en una toma sin mapa, de frente (`giro` de cámara 90 con el modelo en 0), `--cuadros t --png`, recorte desde arriba → `retratos/`. El frente de los modelos es +X: para mirar a una cámara con `giro` g, el modelo va en g − 90 (± 30 para 3/4).

---

## 8. LECCIONES Y TRAMPAS (cada una costó una vuelta)

### 8.1 Estado medido de `wow_bandas_9dic` (chequeo del 2-dic; los JSON pueden haber cambiado después)
- **32 ERROR y 56 AVISO en 13 tomas.** Con el chequeo de la noche del 2-dic (★ declarado obligatorio, huecos > 6 s = ERROR, más de 3 losas = ERROR): **55 ERROR y 34 AVISO**; con `--canal cronicas_warcraft`, 57 y 36 (los 2 ERROR de más: K6b y K6c repiten la forma de `D_corte` del kit). De los 55: 13 tomas sin ★, 12 sin `desenfoque`, 5 `corte`, 4 formas repetidas, 18 huecos de más de 6 s (el peor, 34,5 s), 2 tramos de 3D grande de más de 14 s y el `abre` de K10. Ningún caso de más de 3 losas arriba.
- K10: `abre` en tiempo global (§5).
- 12 de 13 tomas sin `desenfoque` (solo K10 lo tiene).
- 5 tomas con `corte`: K2, K2b, K6a, K6b, K6c. K6a, K6b y K6c usan el mismo contorno de montaña; K6a repite la forma de K2, y K6b y K6c la de `D_corte` del kit. Son el antiejemplo y se están rediseñando.
- K3_hyjal y K4_marjal suben el mapa ENTERO en relieve (7 y 5) durante 20,0 y 16,5 s, y terminan en 3D. Además, K4 repite la forma de K3.
- 3D grande: 132,6 s = 7,6 % de un video de 28:57,5. El objetivo es ~5 %.
- Brasaliza sale ROJA en K8 y K9 (`dragonskin1black`; `render/_revision_2dic/K8_antes_despues.jpg`).

### 8.2 Motor, JSON y tiempos
- **Un `tipo` mal escrito se ignora EN SILENCIO**: la capa no sale y no da error. `chequeo.py` detecta los parámetros que la capa no lee.
- **`toma()` tiene que pasar a local TODOS los tiempos** (§4.1). El fallo real: los huevos de K10 nunca se abren.
- **`claves()` frena en CADA clave** (smoothstep por tramo): para un movimiento continuo, pocas claves. Dos claves con la misma `t` = salto.
- **La cámara usa otra curva** (Fritsch-Carlson, `curvaMono` de `atlas.js`) cuando hay más de 2 claves y la escena no dice `"curva": false`. Cada canal (`u`, `v`, `dist`, `incl`, `giro`, `fov`) pasa por sus claves sin pasarse de largo, y **frena a velocidad 0 en la primera y la última clave y en cada clave donde ese canal se invierte (sube y luego baja) o se repite**. En las demás claves pasa sin frenar. Para una deriva continua, cada canal tiene que ser monótono; una inversión a propósito es una parada (sirve para leer, como en K10, §5). Con `"curva": false` o con 1-2 claves: smoothstep por tramo (frena en cada clave), o recto si la clave de llegada lleva `"lineal": true`. Cada clave necesita `u`, `v`, `dist` e `incl`: si falta una, NaN y el cuadro sale negro.
- **Sin relieve, `sueloSuave` vale 0** y la cámara mira al papel aunque la losa esté arriba: usar `y` o `sobre`.
- **Las anclas no tienen prueba de oclusión:** un ancla detrás de un cerro sale «visible» y el rótulo se pinta encima. Mirarlo en el cuadro. Para ponerlo, comprobar también `0 ≤ x < 1920` y `0 ≤ y < 1080`.
- **Valores que no funcionan:** `luz` 0 en la escena (usar .05); `alto` 0 en `niebla`; el `op` de `polvo` es un NÚMERO (con una lista da NaN); el `op` de `niebla` vale .6 por defecto; el `op` del `diorama` solo esconde.
- **Campos que el código menciona y no existen:** `luzK` en `mundo` y `luz` en la utilería del `escritorio` (para una vela encendida, la capa `vela`).
- **Rutas del JSON:** URL `/videos/...`, nunca `C:\`. La toma JSON vive DENTRO de `C:\FabricaAnimaciones` (`render.py` arma la URL con `relpath`).
- **`PYTHONUTF8=1`** para `tomas.py` y `render.py`: sin eso, la consola cp1252 revienta con «→» y «·», sobre todo si la salida va a un `.log`. En PowerShell: `$env:PYTHONUTF8 = '1'`.
- **`W()` compara por prefijo:** `W(k, "Lo")` también agarra «Lord». Usar palabras largas o `n=`. Si Whisper quizá la escribió distinto, el patrón de `tAm` en K10. El `w()` del kit (`montaje.py`) busca primero la palabra exacta y cuenta `n` desde 1.
- **`explanada()` va ANTES del primer `MAPA()` de ese mapa.** `MAPA()` no copia la lista: guarda una referencia a `EXPLANADAS[mapa]`, y solo si en ese momento ya tenía algo. La lista se lee cuando `toma()` escribe el JSON. Así que lo que `explanada()` añade después de `MAPA()` sí entra si se llamó antes de ese `toma()` y la lista no estaba vacía; si estaba vacía, esa toma se queda sin `aplanar`. Para no depender de eso, todas las `explanada()` de un mapa van antes del primer `MAPA()`.

### 8.3 Mapas, papel y material
- **El dato del mapa se comprueba en el mapa del juego antes de la voz:** en la prueba del kit, «por el sur» y «gnolls al oeste» estaban mal.
- **Las pinturas de Wowhead y las teselas NO comparten coordenadas:** se alinean por máscaras de tierra (score ≥ .7) y se comprueba la superposición. El ajuste queda en caché (`_ajuste.json`): si cambia la pintura, se borra.
- **Para tapar un rótulo del mar, un parche de mar limpio.** Un `np.roll` de la imagen entera copió «THE VEILED SEA» encima de «KALIMDOR».
- **Las teselas no tienen rótulos:** por eso no son la base de las vistas generales.
- **Ids que engañan:** el Hyjal de zamimg (616) es un borrador (se usa `File:WorldMap-Hyjal-forever.jpg` de warcraft.wiki.gg); los ids positivos 3 y 4 son ZONAS, no continentes; Kalimdor (-6) no existe en eses.
- **Capitales:** el rect del lienzo no es el marco del mapa de la ciudad; ahí solo vale el tooltip del PNJ.
- **Mazmorras:** el orden de los pisos no siempre es el del recorrido. Mirar cada piso en una hoja antes de usarlo.
- **Mapas 4K a 640 px para mirarlos:** reducir o recortar antes de abrirlos (hojas de 2 × 320x180). Cada mapa bajado se mira: hay ids que engañan.
- **Contornos reales con cv2** cuando el lugar tiene un color propio (receta en `atlas3d_flujo.md` §5.4, que reproduce `SALA_POL`: rango HSV, cierre, apertura, componente de la semilla, `findContours`, `approxPolyDP` de 2-4 px). Si el lugar tiene borde oscuro, `preparar.py zona`. Siempre se dibuja el contorno encima del mapa y se mira antes de pegarlo.
- **Las losas van con contornos reales**, nunca a ojo.

### 8.4 Relieve y diorama
- **Altura del diorama por distancia al valle:** `_alt.png` sube con la distancia al valle, más las crestas del trazo y una ondulación suave, con el agua hundida. Así las paredes salen de las orillas. La altura sacada solo del color (`alturas`) deja la nieve y los montes verdes PLANOS y hace burbujas: se corrige por video (`videos/wow_bandas_9dic/_relieve.py`: domo de Nordrassil, nieve de Cuna del Invierno, Marjal ×.55, PNG de 16 bits).
- **Un alfa 0 en el PNG borra el color en el navegador:** por eso `_pin.png` es opaca a propósito y el agua va aparte, en `_agua.png` (la capa la lee sola si se llama igual que `_pin`).
- **Desfase durante la subida:** la malla sube con `suave(relieve)` y `suelo()` con `relieve` lineal. A medio camino, lo de encima flota o se hunde hasta ~10 % del alto. Coinciden en 0 y en 1: meter los modelos y banderas cuando el relieve ya vale 1.
- **Costura del diorama:** no hereda `gris`, `oscuro`, `sat` ni `quema` del mapa. Con el mapa base apagado, la zona del diorama se ve más viva aunque esté en 0. En la toma del diorama: mapa sin `gris`, o asumirlo como foco.
- **Grumos, burbujas y ciudades «derretidas»** (Ventormenta): `suavizar` 3-6 en el mapa + `aplanar` en CADA ciudad o asentamiento que se nombra (radio ~2.5; ciudades grandes 6-9).
- **Casas enterradas en la ladera (v3):** `aplanar` [[u, v, radio]], una explanada por edificio (a la altura media del disco, fundida hasta 1,6·radio). El fuerte va DONDE LO DIBUJA EL MAPA DEL JUEGO (Petravista arriba del cerro), aunque haya que aplanar la cima.
- **El `relieve` del `mapa` va en UNIDADES** (Crestagrana: 6,5). El de `diorama` y `mundo` va de 0 a 1.

### 8.5 Losas, regiones, flechas y rutas
- **Bisel de losa hundida = línea negra:** con `sale` 0 la cara todavía queda .12·grosor sobre el papel, y el bisel asomaba como una línea negra alrededor de la zona. Ahora la losa se oculta sola con `sale` ≤ .002 u `op` ≤ .01. Al hundirla, bajar también `op` a 0: mientras `op` > .01 sigue contando como suelo.
- **El glow es ∝ `elev`:** con `elev` 0 no hay glow. El halo se dibuja a y = 0,9 fija: está hecho para papel plano y en un mapa con relieve queda enterrado o flotando.
- **`tinteK` de la losa vale .5 por defecto** y lava el mapa: poner siempre `.03` (salvo territorios de facción).
- **Con relieve, una losa plana se entierra:** usar `region` o una toma aparte.
- **Regiones:** `opMax` ≤ .2 y apagarlas antes de un acercamiento (de cerca son una sábana de color y sus bordes cruzan la cámara).
- **Flechas que subían y bajaban con cada bache:** el arco ya no sigue al suelo (recta entre los dos suelos + `dy` + un arco que libra el relieve con `holgura`; `sigue: true` = el modo viejo).
- **Flechas planas (2-dic):** `capaFlecha` v2 = degradado, bisel, filete de oro, canto con volumen, sombra real, punta de lanza y destello. Al aclarar, en HSL; hacia el blanco en lineal salía pálida.
- **La cabeza luminosa de `ruta` siempre es ROJA**: en rutas azules o doradas, `punta: false`.
- **`polvo`:** en el borde de cada losa que sube (`ZONA` ya lo pone), en el área de un relieve que crece y en un anillo donde alguien brota o aterriza. En anillos chicos, `trozos: 0`: los terrones grandes tapan la cámara.
- **Bandera enterrada (v2):** `dy` que la saca de la tierra. Banderas de 2,6 se pierden en vistas generales: alto 4,5-6, con el ancla del rótulo en `dy` 5,3-6,8.
- **`corte` (si algún día se justifica):** los huecos (`camaras`) no se pueden tocar, superponer ni salir del contorno, porque la triangulación se rompe. Un túnel → sala → nido va como UN solo polígono.

### 8.6 Modelos y wow.export
- **Personajes transparentes, morados o amarillos (v1):** eran `fantasma`/`brillo`. Se usan los modelos reales con su textura.
- **El frente es +X:** los orcos caminaban de lado y `camina` ahora resta 90° (`frente` −90). Los dragones van en el aire con `Fly`, nunca `Stand`.
- **Armadura a los pies (Bolvar, orcos):** wow.export 0.2.21 exporta hombreras y armas como mallas SIN piel colgadas de la raíz. `colgarAdjuntos` las cuelga de ShoulderL/R, HandR/L y Head. El punto es estimado: si una pieza queda mal, `adjuntos: {hombroL, hombroR, manoR, manoL, cabeza}` en la capa (no `mano`/`manoI`, que no existen).
- **Modelos que engañan:** `dragonskin1black` sale ROJO (para negro, `dragonwhelp/dragonwhelpskinblack.glb` u otro que sí salga negro); `big_keep` sale sin textura (`tono`); los ojos de los humanos HD salen blancos.
- **Alfa de las texturas:** en WoW es máscara de brillo, no transparencia. Si salen agujeros, `opaco: true`.
- **wow.export (app):** `request_access` solo con la ruta completa `E:\Herramientas\wow.export\wow.export.exe`. Ctrl/Shift no multiselecciona. En Characters cada exportación PISA `character/<raza>/male/<raza>male_hd.glb`: renombrarlo al momento a `wx/npc/` y luego `adelgazar.py` → `wx/npc_ok/`.
- **Edificios:** `world/wmo/azeroth/buildings/…` (Villa del Lago = redridge_*; Ventormenta entera = `stormwind/stormwind.glb`, 170 MB, carga bien). `ancho` = lado mayor de la planta; `entra="crece"`; `hunde`.
- **Mesa simple** (el usuario: «ni sombras ni nada, modelos muy básicos»): utilería real del juego (doodads M2 → `mundo_glb.py --doodads`, en `videos/_kit_atlas3d/wx/utileria/`), la vela del juego con luz que proyecta sombras, sombras de contacto, madera con relieve, papel ondulado con borde quemado, viñeta y polvo. No había tintero ni pluma exportados: son procedurales. Para cambiarlos, exportar el M2 (Models → OBJ) y pasarlo por `--doodads`. El `escritorio` necesita la capa `mapa` con `falda: false`; la `vela` sin escritorio queda enterrada (usar `xyz`).

### 8.7 Mundo real
- **v4** («exportar el mapa completo… fusionarlo con el kit»): Crestagrana REAL en las tomas B y F del kit.
  - El complemento de wow.export cuelga TODOS los modelos del nodo `adt_*`: la caja del terreno sale de su geometría sola, sin hijos.
  - Lanzar rayos contra 70 mil triángulos sin BVH tardaba más de 5 min: la altura sale de los vértices puestos en una rejilla de 512.
- **Sin `marco` sale girado 180°** respecto al papel.
- **Las crestas reales tapan a lo que camina:** cámara alta (`incl` ≥ 65) que lo siga, o claros reales (cenital con rejilla u,v: `videos/_kit_atlas3d/render/_W/grid*.jpg`).
- **Interior de los edificios** (columna negra, casa sin techo): el exportador glTF de Blender 4.2 ya no saca MASK de `blend_method="CLIP"`. Todo salía BLEND y three.js lo dibujaba sin escribir profundidad.
  - `mundo_glb.py` pone un nodo Math ROUND al alfa (= MASK) en los modos 1-2 y deja opaco el 0 (su alfa es máscara de brillo).
  - Usa FrontSide, salvo follaje, rejas recortadas y agua. Nada de DoubleSide, por el espejo del marco.
  - Quita los grupos interiores emparejando por el nombre de grupo MÁS LARGO («towerexterior020» es de «towerexterior02»; con el prefijo corto, la torre de magos desaparecía).
- Carga en ~7 s; el modo de mezcla del juego viaja en el nombre del material (`_B<n>`). Sobran las casas, árboles y faroles hechos a mano.

### 8.8 Cámara y vistas generales
- **Cámara que temblaba con las montañas (v2):** objetivo promediado (`sueloSuave`) + curva monótona.
- **Vacío café al salir del mapa:** `orla .35` en todos los mapas, cámaras generales más cerca (`dist` ≤ 90) y más cenitales (`incl` 60-70; hasta 74 si la prueba magenta lo exige, y el chequeo avisa por encima de 70). Antes del render final, prueba magenta.
- **Cerca del borde, `incl` ≥ 44:** con 24-34 se veía el cielo.
- **Rangos del chequeo:** `incl` 45-70 normal; hasta 30 solo con 3D grande; por debajo de 25 = ERROR (casi horizontal); más de 80 durante ≥ 2 s = ERROR (plano cenital, «página web»). Toma sin `desenfoque` = ERROR; con menos de 4 px, AVISO.
- **Cambio de mapa brusco al entrar a la zona (v2):** mosaico + empalme. Cenital sobre el centro del rect de la zona a distancia d (y = la cara de la losa) = cenital de la toma de la zona en (.5, .5) a distancia d / ancho_uv. Fundido de 0,6 s. Al volver, el relieve se aplana y la cámara sube a la misma cenital. **Revisión del 2-dic:** la regla del empalme sirve con cualquier `incl` mientras los dos mapas estén planos, así que no hace falta el cenital: empalme con `incl` ≤ 80, o cenital ≤ 1,5 s (con más de 80 durante 2 s el chequeo da ERROR). Cómo se hace en `efectos.py`: §3.2, escala 2.

### 8.9 Composición 2D
- **Dos rótulos o sellos juntos:** separados ≥ 300 px. Los rótulos cerca del rastreador van con `lado="izq"`.
- **Cada amenaza o idea con SU pieza de interfaz**, nunca la misma dos veces seguidas (v2).
- **Encima de una toma a cuadro entero** solo van piezas chicas o la capa 2D anclada; nunca mapas ni pantallas que la tapen.
- **Toda foto va anclada:** tarjeta con marco, un poco girada, con su pie y una línea punteada al punto.
- **Etiquetas de época y fuente** arriba a la izquierda (punto naranja = pasado, cian = hoy); de dónde sale el dato, abajo a la izquierda. Lo inseguro se dice en pantalla («esquema», tachón, «broma, no lore»).

### 8.10 Máquina
- **Un render a la vez.** `reescalar.py` y Whisper también usan GPU.
- **Whisper con `mkl_malloc`** = memoria comprometida llena: cerrar wow.export y usar `int8_float16`.
- **`render.py --url`** espera un Enter: solo sirve en una terminal del usuario.
- **No se versionan:** `wx/`, `render/`, las fuentes del juego y los GLB. **Sí se versionan** (son código): `tomas.py` y `papel.py`.
- **Tiempos medidos el 2-dic:** K10, 611 cuadros en 27 s; las 13 tomas de `wow_bandas_9dic` (404 s de 3D), ~12 min.

### 8.11 Propuestas para el kit (no hechas)
Hoy cada video copia las líneas 1-210 de su `tomas.py` y su `papel.py`. Lo que debe subir a `nucleo/atlas3d/` está en `atlas3d_flujo.md` §10:
- `toma()` con paso a local automático y aviso de tiempos fuera;
- `Voz(timeline)` con `F`/`E`/`W` unificados;
- `PAPEL`/`ZONA` con el tope de 3 losas;
- `preparar.py contorno`, `papel.py` y `teselas.py` con config por video;
- `mg_atlas.fx_anclas` y `tarjeta_foto` (desde el 2-dic ya no es propuesta: es REQUISITO antes del siguiente video con el kit, §7.4);
- `render.py --todas` y `--magenta`;
- `chequeo_yt.clase()` que vea las tomas 3D.

**No suben** `corte_hyjal`, `corte_rn`, `orcos`, `crias_corte` ni `ELIPSE`: son plantillas de escena, prohibidas por U7.

### 8.12 Pendiente para el estilo propio
- **SFX reales del juego** (pestaña de audio de wow.export).
- **Paleta y tipografía propias** (hoy, las de la referencia: `atlas3d_gramatica.md` §5).
- **Más emblemas de bandera:** hoy `leon` es un círculo dorado. Para una facción real, el estandarte del juego como `modelo`.
- **Retratos con iluminación de estudio.**
- **Dioramas con modelos del juego** (pedido del usuario, 2-dic): de vez en cuando, y solo cuando el guion lo pida, una escena con modelos del juego como cinemática. Referencia: Riverglades, min 14:17: fogata de noche con lluvia, PNJ sentados, ruinas de piedra sobre terreno real y un personaje de espaldas en primer plano. Se mueve poco: fuego, chispas, lluvia y PNJ en pose. Faltan en el motor las partículas de fuego y chispas, la lluvia, la luz que parpadea y la fogata M2.
- **Mapa 3D completo con cámara libre:** HECHO en la v4 (capa `mundo` + `mundo_glb.py`). Falta textura del terreno más nítida («High 8K» si hay disco), agua animada, luces de los faroles reales de noche y otras zonas (cada una con su `marco` de WorldMapArea).
- **Piezas de la referencia que el motor no tiene** (cada una cuenta como animación nueva al construirla, §R48): conos de montaña de tinta, losa que se quema (y que se inunda, se hiela o se corrompe), estatuas de mármol (material `marmol`), cortinilla antes/después, regla de distancia, fundido de opacidad del diorama, cintas de papel y sellos de tinta en 3D, y las piezas 2D de §7.4.
- **[medir]** cuando haya herramientas de video (NexLev se renueva el 7-dic, o el método del navegador integrado): entrada y vaivén del estandarte de Farholde (≈ 32-38 s), si el glow de la sublosa late, la salida de las tarjetas-foto y la inclinación exacta del diorama a los 26-28 s.

### 8.13 Piezas nuevas de la referencia Plaguelands (7-dic-2026; por construir)
Lista completa, con el cómo, en `referencia_plaguelands_itdCdQPT9ug.md` §2-§3 (P1-P19).
**Ampliación 8-dic (minutos 0-5, U21 · §R60):** medallón que cambia de estado o de imagen · lista que se tacha · página escaneada con resaltado progresivo · documento que se minimiza a la esquina · zona que cambia de color animado · contorno de subzona · modelo que se derrumba · minis que corren siguiendo la ruta · puntos que se esparcen · portada u objeto-fuente de pie · cuadro 3D colgado · preguntas que se escriben una tras otra · barra de capítulos fija que avanza.

**3D (`atlas.js` y `viaje.py`):**
- Inmersión con revelado radial y brasa (§3.6).
- Fuego, chispas y humo.
- Cielo en degradado, niebla de color y luz que parpadea.
- Recorrido rasante.
- **Niebla de color baja sobre el papel** (verde en la peste, por ejemplo).
- **Zona del tema desaturada** frente al resto a color, y tinte de suceso que la invade en círculo.
- **Mesa de madera y utilería desenfocada en primer plano**: nunca tapa las letras de la zona.
- **Cuadros enmarcados de pie sobre el tablero**, con sombra.
- Minis integradas: sombra de contacto, la niebla alrededor y su propia luz puntual.

**2D (`mg_atlas.py` y `efectos.py`):**
- **`ventana_clip`:** el clip a ~62 % con marco dorado y leyenda, y el mapa desenfocado alrededor. Para clips de ≤ 6 s es la alternativa a `VENTANAS` de pantalla completa.
- **`clip_archivo`:** bordes fundidos a un halo, con la placa «PERSONAJE · JUEGO» y el logo.
- `insignia` con punto de color (cian = hoy, naranja = pasado) y fundido al cambiar de época.
- **`linea_tiempo`** con un punto que se desliza.
- **`mision_aceptada`** con su SFX.
- **`titulo_preguntas`.**
- `rotulo_rio`, que sigue la curva del río.
- `rotulo_vecina`, una placa negra pequeña.
- Medallones enlazados con `conector` y etiqueta «ROL · NOMBRE».
- Transición por desenfoque y alejamiento.

**Densidad en el gancho:** un elemento nuevo cada 1-2 s durante el primer minuto.

### 8.14 Lecciones de `wow_oro_60` v1 (8/9-dic-2026; RGC §R61) — lo que el usuario encontró viendo el video
- **Silithus con fondo de Vallefresno:** el letrero, la losa y el mapa M de fondo deben ser del MISMO lugar; mirarlo en la hoja de cada toma.
- **Cuna del Invierno al revés** (Frondavil «del norte», la cueva mal puesta): cada punto con sus x,y de Wowhead anotadas en `tomas.py`, comprobadas contra el mapa M en la hoja; nada de memoria.
- **Escorpiones:** los puntos de farmeo llevan el MODELO del bicho (de pie o actuando) sobre el punto rojo, no solo el punto.
- **Devilsaurio en foto 2D** teniendo el modelo en la biblioteca: modelo 3D siempre que exista (R61-8).
- **El volcán** de Un'Goro: el hito del lugar va como modelo/relieve del juego (U16), no un árbol genérico encima.
- **Feralas:** la cámara giró al lado contrario al presentar la zona; al nombrar un lugar la cámara LLEGA a él (`ch_encuadre`).
- **Tarjeta fuera de cámara:** `ch_fuera_de_cuadro` (ERROR) desde el 8-dic.
- **Minuto 13, «reciclaste todo, nomás cambiaste de mapa»:** mismas animaciones, mismo movimiento de cámara y mismos efectos en tomas distintas = reciclaje (R58); `repetidos.py` antes de renderizar cada toma.
- **Mapa reflejado debajo / Tuercespina repetida:** espejo prohibido (R59/U20).
- **Iconos apilados que parpadean:** pila de cartas con `ESCALON_LAMINA` (atlas.js `capaLamina`).
- **Saqueo en bucle:** Start → Loop → End con `bucle=False` (R57).
- **3D sin sombras ni ambientación:** `ambientacion=True` + sombras de contacto + SSAO; `chequeo.py` da ERROR sin ellas (U21).
- **Gancho:** el video abre con la MEJOR toma del kit (pelea de farmeo con relieve o inmersión), luego mezcla (R61-7).
- **≥ 50 % Atlas** cuando el usuario lo pida: se mide sumando segundos de tomas contra la duración tras `tiempo`; el 60 % de mapa 2D con placas cuenta.

### 8.15 Estudio «al milímetro» de IA6dEQpchy8 (13-dic-2026) — `videos/_ref_forsaken/`
Los primeros 25 s de «How the Forsaken Built a Kingdom» (Azeroth Mapped Out) recreados con el kit; comparación en
`videos/_ref_forsaken/atlas/render/lado_a_lado.mp4`. Lo aprendido:
- **El «mundo 3D» de la referencia es el MISMO mapa M levantado en diorama** (en el relieve se lee «Fenris Isle»), a cuadro
  completo, con cámara CASI RASANTE (incl ≈ 9-12°, mirada a la altura de la meseta: `y` en la cámara), cielo nublado
  (`ambiente.cielo`), bruma ligera (`niebla.densidad` ≈ .011; con .022 todo se vuelve leche) y bosque denso de pinos DEL
  JUEGO (`arboles` con `modelos`, n ≈ 1100). La ciudad va sobre una MESETA pintada a mano en el `_alt.png` (disco plano más
  alto que los cerros que la rodean; con los cerros más altos que la meseta, tapan la ciudad).
- **Escala animable ya existe:** `zoom` (claves) en la capa `modelo` = la necrópolis grande que vuelve al mapa en mini
  (`zoom` 1 → .6 + `dy` que baja). No hace falta capa nueva.
- **`op` del modelo NO desvanece un WMO grande** (la ciudad seguía entera con op 0): cortar con `t1` bajo el polvo/rayo.
- Tiempos medidos (4 c/s): mesa 0-1,25 · zoom con desenfoque 1,25-2,75 · mapa con título 3,0 · brota el 3D 3,9 (mundo
  lleno 4,9) · rayo 5,25 · tarjeta-clip 6,2 · estallido 9,4 · vuelta al mapa 10,2-10,9 · medallón 10,5 / placa 12,2 ·
  fila de retratos 17,0 / tachado 18,7 · tarjeta de personaje 20,0 · cita 21,0 · salida 24,5. **Medir a 4 c/s, no a 2:**
  la primera tabla a 2 c/s salió ~2 s tarde.
- Piezas 2D nuevas en `nucleo/mg_atlas_ref.py`: `titulo_zona`, `tarjeta_clip` (clip con punteada a un ancla 3D),
  `medallon_lugar` (aro que gira + placa), `fila_retratos` (+ hueco punteado tachado en rojo), `cita_placa`.
- Retratos de PNJ para medallones: toma `retratos` (modelo `giro -90` de frente, cámara `incl 4`, `y` = altura de la cara,
  `dist 1`) → recorte cuadrado → `caras/`.
- **El mapa de los 2 continentes de la mesa (13-dic) NO es un archivo:** es el mundo de Classic (Vorágine, barco,
  dragones) con los mapas M de Kalimdor y los Reinos del Este pegados encima (zonas de color y fronteras). Ya está en el kit:
  `videos/_kit_atlas3d/mapas/mundo/azeroth_mundo_4k.jpg` (lo arma `armar_mundo.py`, §2.2 de `atlas3d_flujo.md`); Tirisfal
  ≈ (.70, .258). Para la mesa: `gris .15`, `tinte #e0b070`, `tinteK .22` (sepia de la ref.) y desenfoque de PANTALLA
  completa en el zoom al continente (montaje2d, σ 0→12→0 entre 1,25 y 3,05 s), no solo el de profundidad.
- **La subida al 3D (13-dic, comparada cuadro a cuadro):** solo se levanta la ZONA (máscara del polígono dilatada hasta caer
  en el agua → la orilla del lago queda en acantilado) como meseta baja (`alto 4,5`, colinas a 0,55); el lago y lo de fuera
  se quedan planos con sus letras; miles de arbolitos chicos (copas n 2600 + pinos 500, alto ≤ 1) y no pocos grandes; la
  ciudad en el letrero de la zona, AL FILO del acantilado; `pinturaK .6` para que el acantilado sea roca y no mapa; cámara
  que baja de `incl 40` a `4` con el lago delante y termina con la necrópolis entera en el tercio de arriba (`y 3`,
  `dist 16-19`: más cerca se corta); cielo y niebla verde gris oscuro (`#1f2724`/`#5d6a5e`, niebla `#5f6b60`).
- **Ciudad que FLOTA (13-dic, 3.ª ronda): `lordaeron_ligera.glb` trae Entrañas debajo** (y −148…−60): el motor la apoyaba en
  su sótano y la ciudad quedaba ~2 u sobre el suelo. Motor nuevo: `modelo.sinSotano` (quita las mallas enteras bajo esa y),
  `nivel` (la y del modelo que va al ras) y `estiraY` (WMO chato → ×2 como en la ref.). La ciudad va en una meseta de su
  planta (`diorama/hacer_alt2.py` busca la orilla y la corre al N hasta que su frente caiga en el lago) y el diorama tiene
  `paredK` (las paredes empinadas = roca café aunque el resto siga siendo mapa). `mirada.chispa` (false o colores) quita el
  destello blanco del rayo; el humo verde de la base es una `niebla` local. Cámara del rayo: a la altura de la meseta
  mirando ARRIBA (`incl −2…−5`, `y` ≈ meseta + 3,5, `dist` 21-26, fov 35): necrópolis entera arriba, lago en franja abajo.
- **Rayo con partículas (13-dic, 4.ª ronda):** `mirada` acepta `nucleo` (hilo caliente del centro), `particulas`
  ({n, radio, vel, tam}: chispas que bajan girando pegadas al rayo; radio ≈ 2,6 × ancho para que salgan del halo, tam 1,5:
  más grandes se vuelven nube con el desenfoque) y `anillos` (ondas que bajan). `luz` acepta `u, v, dy` (pegada al mapa):
  bajo la necrópolis (dist 6) le enciende la panza verde; sobre la ciudad dist ≤ 4,5 (con 9 tiñó de verde los cerros y el
  lago). Ceniza = `nieve` gris de tam ≥ .24 (a .13 no se ve con el desenfoque).
- Lo que NO pudimos igualar: el continente en 3D sigue siendo un mosaico de mapas M de zona clásicos (la ref. usa el de
  Retail, en inglés). La necrópolis es `g_necropolis` (en Forever no existe el WMO de Naxxramas).

### 8.16 PISO DE CALIDAD DEL KIT = la receta de `_ref_forsaken` (13-dic-2026, TODOS los canales con Atlas; RGC §R73)
El usuario, tras la 4.ª ronda: «ahora sí me gustó… documéntalo para que lo agregues al kit. Para futuros videos, ya hacer esa
calidad con esos efectos y todo… se aplica para los otros canales también». Esa escena es el PISO: ninguna toma 3D sale con
menos capas que ella. Se copia la RECETA (qué ingredientes lleva una toma), nunca la escena (§R58: cada frase su animación).
Código de referencia: `videos/_ref_forsaken/atlas/tomas.py` (toma B) + `montaje2d.py`; resultado `render/lado_a_lado.mp4`.

| # | Ingrediente | Cómo (kit) | Warcraft | Fallout (Pip-Boy, §9) | Skyrim (pergamino, §10) |
|---|---|---|---|---|---|
| 1 | Entrada desde el mundo | mesa con velas + mapa del mundo en papel, zoom con desenfoque de PANTALLA (σ 0→12→0) | `azeroth_mundo_4k.jpg` sepia | terminal / Pip-Boy con el mapa del Yermo | pergamino de Skyrim sobre la mesa |
| 2 | Título de la zona | `mg_atlas_ref.titulo_zona` en la letra del juego, mayúsc. y minúsc. | FRIZQT | Monofonto | Futura Condensed / Sovngarde |
| 3 | Brota SOLO la zona | diorama con máscara dilatada a la orilla, meseta baja, `paredK 1` (acantilado de roca), lo de fuera plano con sus letras | sí | mapa verde levantado, paredes en roca oscura | pergamino levantado, roca gris/nieve |
| 4 | Vegetación densa | miles de árboles chicos del juego (`arboles` con `modelos`, n 2500-3500, alto ≤ 1) | pinos/copas | árboles secos, matorral | pinos nevados |
| 5 | Edificio real APOYADO | `modelo` con `sinSotano` / `nivel` / `estiraY`, al filo del terreno; nunca flotando (comprobar en cuadro de prueba) | WMO de wow.export | modelo extraído del juego (§8.17) | modelo extraído del juego (§8.17) |
| 6 | Cámara | baja de `incl 40` a ras y mira ARRIBA (`incl −2…−5`, `y` = meseta + 3,5, fov 35); lo importante entero en el tercio de arriba | | | |
| 7 | Atmósfera | `ambiente` cielo + niebla del tono de la zona, `niebla` local, ceniza (`nieve` gris tam ≥ .24) | verde gris | verde fósforo / polvo | nieve real |
| 8 | Efecto con CAPAS (nunca una sola) | `mirada` con `nucleo` + `particulas` + `anillos` + `chispa` de color; humo local; `nova` + `polvo` en el golpe | rayo vil | radiación / láser | grito / magia |
| 9 | Luz que toca el terreno | `luz` con `u, v, dy` (dist ≤ 6 bajo el objeto, ≤ 4,5 sobre la ciudad; más = tiñe cerros y agua) | | | |
| 10 | 2D encima, en español | `tarjeta_clip` (clip real con punteada al ancla 3D), `medallon_lugar`, `fila_retratos`, `cita_placa` (§R72: se leen) | | | |
| 11 | Vuelta al mapa SIN corte | el modelo se encoge a mini (`zoom`) sobre el medallón del lugar | | | |
| 12 | Revisión | cuadros de prueba antes del render; hoja a 4 c/s; lado a lado si hay referencia | | | |

> 15-dic-2026: `chequeo.py` deja el rasante del ingrediente 6 en AVISO («rasante §R73») si ese tramo lleva 3D grande y la toma tiene `ambiente` con cielo o niebla; sin eso sigue siendo ERROR. Comprobar en `--cuadros` que no se ve el borde ni el vacío.

### 8.17 Modelos 3D de Fallout y Skyrim (13-dic-2026; el usuario: «para Yermo y Tamriel… conseguir modelos 3D del juego»)
Los juegos de Bethesda guardan los modelos como `.nif` dentro de archivos `.bsa`/`.ba2` en `Data/`. Instalados en esta PC:
**Skyrim SE** (`D:/SteamLibrary/steamapps/common/Skyrim Special Edition/Data`, `Skyrim - Meshes0/1.bsa`, `Textures0-7.bsa`) y
**Fallout New Vegas** (`C:/Program Files (x86)/Steam/steamapps/common/Fallout New Vegas/Data`, `Fallout - Meshes.bsa`,
`Textures/Textures2.bsa` + DLC). **Fallout 4 NO está instalado** (haría falta para videos de la Commonwealth).
Ruta (equivalente a wow.export): (1) sacar `.nif` + `.dds` del `.bsa` (BSA Browser / B.A.E., o un extractor propio en
Python: BSA v104 de NV = zlib; v105 de Skyrim SE = LZ4) → (2) Blender 4.2 (ya instalado) + add-on **PyNifly** (Skyrim SE,
FO4, FO76 y NV/FO3; con Blender 4.2 la v19.4 o anterior; NV menos fiable) en modo sin ventana (`blender -b --python`) →
(3) exportar `.glb` a `videos/_kit_atlas3d/modelos_tes|fo/` con texturas PNG (DDS BC7 de Skyrim SE → `texconv`). Terreno
real (opcional): alturas de la worldspace con xEdit/xLODGen en vez de pintar el `_alt.png` a mano.

**Estado (13-dic-2026, noche): MONTADO y probado en dos demos de 30 s** — `videos/_atlas_tes_modelos/` (Carrera Blanca + dragón)
y `videos/_atlas_fo_modelos/` (el Strip + láseres del Lucky 38). Resultado: `atlas/render/atlas_tes_modelos.mp4` y
`atlas/render/atlas_fo_modelos.mp4` (30 s, 1080p, audio oficial). Todo propio, en `nucleo/atlas3d/bethesda/`:
| Pieza | Qué hace |
|---|---|
| `bsa.py` | extractor BSA v104 (NV, zlib) y v105 (Skyrim SE, LZ4 frame); bandera 0x100 = nombre embebido; `lista/busca/saca` |
| `esm.py` | lee el `.esm`: `mundos`, `marcadores` y `saca <juego> <Mundo> salida.json --caja …` = refs (modelo, pos, giro, escala) + LAND (alturas VHGT y color VCLR de cada celda) |
| `terreno.py` | diorama con el RELIEVE REAL del juego: `_alt/_pin/_agua.png` + polígono + `.json` con `escala/estiraY/nivel_centro` para que ciudad y terreno casen |
| `ciudad.py` (+ `ciudad_blender.py`) | arma una ciudad ENTERA en su sitio real: cada `.nif` una vez y copias enlazadas por ref; texturas a 512 (sin eso, 144 MB) |
| `modelo.py` (+ `nif_a_glb_blender.py`) | piezas sueltas (árboles, rocas, utilería, dragón) → `.glb`; `NIF_OPACO=1` para lo que no lleva recorte alfa |
| `nif.py` | lector propio del NIF 20.2.0.7 (FO3/NV): **PyNifly 19.4 importa la malla de NV pero NO sus texturas**; esto le pone la difusa a cada forma |
Herramientas: PyNifly 19.4 en `C:/Herramientas/pynifly_v19.4/` (se carga sin instalar: `sys.path` + `register()`).
**texconv NO hizo falta**: Pillow 12 decodifica DDS BC1-BC7 a PNG. Modelos, renders y `bethesda_crudo/` fuera de git (son del juego).
Uso de la ciudad en el motor: `u,v` = uv del centro, `escala` = k del terreno, `estiraY` = exag, `nivel` = `nivel_centro`.
Trampas medidas:
- **Relieve y ciudad ×1,3 como máximo**: con ×2,5 los edificios también se estiran y Carrera Blanca se vuelve una aguja.
- Lo que cae fuera del polígono del diorama FLOTA sobre el papel: la caja de la ciudad/afueras ≤ radio − ~2 500 u.
- Los mundos interiores (`TheStripWorldNew`) tienen coordenadas LOCALES y otra escala (el Strip del Yermo mide 0,41 del
  detallado): para cuadrar con el terreno se usa la versión del mundo grande (`lucky38_wl`, `nv_thetops-wl`…).
- Los `.esm` instalados están en ESPAÑOL: los nombres de marcadores de NV salen en español (calibración del mapa por
  nombres, `afin_mojave.json`); los de Skyrim son cadenas localizadas (ids): los nombres se toman de la versión española.
- NV: algunos registros comprimidos fallan la suma zlib → respaldo «inflate» crudo. `python -I` ignora `PYTHONUTF8`: `-X utf8`.
- Un `.nif` suelto puede ser solo una parte (`dragonsreach.nif` = techos; `lucky38.nif` del Strip = la base de 872 u): para
  el medallón se recorta la propia toma; la torre entera es `lucky38_wl` (9 772 u).
- Material WindowGlow / glow / fx sin difusa → fuera (MALO). Audio oficial: los `.xwm` de Skyrim los lee ffmpeg tal cual.
- NV: el Strip del Yermo trae cúpulas de «contaminación lumínica», cilindros de brillo del Lucky 38 e «imposters» (carteles
  planos para lejos): son mallas translúcidas GIGANTES que blanquean todo → `--quita …,lightpollution,lightswl,lightsclose,imposter,decal,glows`.
- Alfa: con el enlace directo textura→Alpha, el exportador glTF de Blender 4.2 saca BLEND (translúcido y mal ordenado) →
  nodos «menor que .5» + «1 − x» = MASK. Y PyNifly marca como alfa casi todo material de NV (319 de 330), cuando en NV el
  alfa de la difusa suele ser el brillo: la verdad es la `NiAlphaProperty` de cada forma (`nif.ALFA`, → `_alfa_nif`).
- **Criaturas que vuelan ALETEAN, nunca planean tiesas** (13-dic, corrección del usuario a la demo de Skyrim). Las animaciones
  del juego (`Skyrim - Animations.bsa` → `meshes/actors/dragon/animations/mtidle_hover.hkx`) son Havok 2010 de **64 bits**
  (SE) y el `hkxcmd.exe` que trae PyNifly solo lee las de 32 (LE): `EXPORTKF` no saca nada → aleteo por código con el
  esqueleto REAL: `NIF_ANIMAR=nucleo/atlas3d/bethesda/aleteo_dragon.py NIF_OPACO=1 python -I -X utf8
  nucleo/atlas3d/bethesda/modelo.py tes dragon_aleteo "meshes/actors/dragon/character assets/dragon.nif"` → `.glb` con piel
  y clip «aleteo» (1,2 s exactos, se repite sin salto). PyNifly trae los huesos de la piel SIN jerarquía: la cadena se arma
  con cinemática directa (hombro → codo → muñeca → dedos, cada uno con retraso de fase: el ala ondula), el cuerpo sube en el
  golpe hacia abajo, la cola y el cuello se mecen. El `.nif` descansa con las alas en V: centro +2°, hombro ±28°, codo 12,
  muñeca 8 (con ±40/24/18 tocaba el suelo). En la toma: `vel` 1 en estático y 1,35 al irse; `vuela` solo deriva lento
  (el sube y baja ya va en el clip). Para Fallout u otra criatura de Skyrim: otro script como `aleteo_dragon.py`.

**Lecciones del primer video completo con modelos del juego: `fo_lugares_perturbadores` (15-dic-2026, Radio Yermo, 11 tomas,
399 s = 22 %).** Código: `videos/fo_lugares_perturbadores/atlas/` (`tomas.py`, `pueblos.py`, `hud.py`, `estilo_comun.json`).
- **Pueblos ENTEROS del `.esm` en su sitio** (`atlas/pueblos.py refs → terreno → ciudad`): cada lugar = relieve real (LAND) +
  ciudad armada con sus refs. En la toma, un modelo del juego se apoya con **`nivel=0`** (el 0 del modelo = el suelo del juego,
  no su punto más bajo: sin esto las cruces, astas y tumbas se hunden o flotan) y `escala` = la `escala` del diorama × el factor.
- **DLC con su propio mundo y su propio mapa del Pip-Boy:** las coordenadas NO se cuadran con el afín del Mojave. Afín propio
  por mínimos cuadrados con marcadores del `.esm` del DLC contra el mapa del Pip-Boy: `dlc/afin_sierra_madre.json` (5 pares,
  residuo ≤ 5 px/1024) y `dlc/afin_divisoria.json` (7 pares). Ojo: Hopeville está en `NVDLC04Road01World`, NO en el mundo de
  la Divisoria (el lugar que se nombra puede vivir en otro mundo del mismo DLC).
- **Las cosas «que todos ven» salen de las REFS, no a ojo:** las cruces de Nipton = las refs `architecture/thefort/nv_crucifix*.nif`
  de `bethesda_crudo/fo/nipton_wl.json` (10 en el pueblo; la de −35 184 queda fuera de cuadro) con su posición y giro (`giro = -grados(rz) % 360`). Con `nivel=0` y sus coordenadas
  reales caen exactamente donde las trae el pueblo después: el relevo cruces → pueblo no salta.
- **`oculta` (regex) en `modelo`:** las banderas y la tela de Bethesda traen los huesos como cajas sin textura (`Bip01`,
  `*Tail*`, `RootBone`): `oculta` es un regex de nombres de malla que se quitan en el motor; en la bandera de la RNC se usó al revés,
  dejando solo la tela: `oculta="^(?!NV_NCRFlag)"`.
- **`sobre` en la clave de cámara** (`dict(cam(...), sobre=.05)`): altura de la cámara = suelo del diorama en (u, v) + `sobre`.
  Es la cámara a ras (§8.16) sin adivinar la `y`: así se ven las 12 tumbas o la bandera a la altura de una persona.
- **Chequeo con utilería a escala REAL:** un `modelo` con `escala` y sin `alto` medía «3 u» y daba FUERA de cuadro con la
  cámara a 1 u → `chequeo.py` ahora mide el alto del `.glb` (`_alto_glb`, de los accesores POSITION) × escala × estiraY.
  También revisa el primer tiempo de `camina` (un modelo que camina antes de g0 = clave en hora global).
- **Hora local en `toma()`:** toda lista de tiempos nueva de una capa hay que sumarla a `loc` (lo que faltó: `tenso` de
  `hilo_rojo_t8`, `manchas[].t` de `charcos_sangre_er1`). Y cada capa usa SU nombre: **`exodo_cw` usa `t0`, no `t`** → con `t=`
  la fila de obreros de T8 salía en el segundo 0 de la toma y en su frase no había nada. Ante una capa «invisible», mirar
  primero el nombre de su clave de tiempo.
- **Colores que el renderizador no apaga:** el ayuntamiento de Nipton salía amarillo neón; no era la luz, era la difusa →
  copia `nipton_pueblo_mate.glb` con el `baseColorFactor` de sus 7 materiales ×~0,6 (los modelos no tienen saturación en
  atlas.js; si se regenera el `.glb`, rehacer la copia).
- **Partículas legibles:** `polvo` con `trozos=0` (los trozos eran rocas gigantes junto a modelos chicos); `exodo_cw` con
  `tam` .8 (con 1,8 la fila de obreros se fundía en una mancha); `charcos_sangre_er1` cada ráfaga = la masacre «en movimiento».
- **Arranque de la toma = algo de la frase en ≤ 1 s** (director, 15-dic, §R58): 2-4 s de mapa vacío con la voz hablando
  no pasa. La zona brota a g0 + .7-.95 con el desenfoque encima, o lo que nombra la frase entra antes (el camión del convoy,
  las cruces). Promesa con hora: el objeto ya está EN PIE cuando la voz dice su nombre (medir en el MP4 final, no en la hoja).
- **HUD (`atlas/hud.py`):** capa `tachon` (dato falso tachado → el real) y **`estilo_comun.json`** = paleta, cámara
  (`dist_k`, `incl_suma`, `giro_k`, `ritmo`), HUD (`escala_texto`, `placa`, `mayusculas`) y `rotulos` para cambiar las 11 tomas
  de un golpe cuando el usuario conteste la toma de prueba (permite hacer T2-T11 sin esperar el visto bueno de T1).
- **Fila:** `hud.py` imprime «→» y en la consola cp1252 truena (`UnicodeEncodeError`) y tumba la fila de `turno.py` →
  todo comando de la fila con `python -X utf8`. Ritmo medido: render ~1 min de GPU por toma de 40 s + HUD ~3-4 min.
- **Actores de Bethesda (15-dic, ronda de promesas 2 de `fo_lugares_perturbadores`):** miran a −Z y vienen en pose de bind
  (brazos abiertos) → `camina` con `frente=180`; campo nuevo **`tumba`** en `atlas.js` (cabeceo en grados con claves: 90 = de
  bruces, −90 = de espaldas, ±62 = a rastras, 14 = embestida). Actor COMPUESTO en `sacar_modelos.py` = traje + cabeza (+ casco):
  `headhuman.nif` y el casco de la Legión YA traen su altura (con `@0,0,113` salían al doble); solo `trooperhelm` (RNC) va
  `@0,0,113,0`. `greatkhan_v1` no importa («Import of nif failed») → `greatkhan_v3` (`khan_2`). Figura humana ≈ 130 u →
  escala del diorama **×13-14** (≈ un peón); a ×6 eran motas. Actor quieto > 3 s = ERROR de chequeo → que se funda al acabar.
- **Marcador FANTASMA (15-dic, 20 en una sola tanda):** el ancla con la altura de `alto_dio(...) + x` se calcula para la losa
  vista de lejos; con la cámara a ras (dist 1-4) queda ENCIMA del cuadro y `hud.py` no dibuja nada, sin error. Lo que se
  pone a `nivel=0` está en el terreno real → el ancla va baja (0,03-0,65). Medir, no adivinar: `atlas/_alturas.py <T…>`
  (prueba alturas 0-4 con las cámaras de la toma, dentro de `turno.py`) y rehacer solo `render/<T>.anclas.json` con
  `atlas/_anclas.py <T…>` (usa `window.soloAnclas(t)` de `atlas.js`: escena + cámara SIN pintar, ~4 s por toma) → `hud.py`;
  el 3D no se re-renderiza. Si ningún punto entra en cuadro durante el marcador (columna que sale, destino que la cámara no
  visita) → `aviso` fijo arriba. Comprobar SIEMPRE en el MP4 final que cada marcador aparece (anclas con bandera 1 y dentro
  de 0-1920 × 0-1080 durante ≥ 70 % de su tramo).

- **Enemigos de Skyrim ANIMADOS con sus movimientos reales (29-dic, `tes_enemigos_mal`, 21 `a_*.glb` en `modelos_tes/`):**
  `bethesda/hkx.py` lee esqueleto y clips del juego, `actor.py` (`hacer(...)`) los une a la malla en un .glb con `anims` y
  `frente=180`, y `celda.py` saca una sala real (piso y paredes de su celda). Lo que costó horas: (1) nunca `op` en estos
  actores: en el render quedan translúcidos aunque el cuadro suelto se vea bien → aparecer/irse con `zoom`; (2) `realceTex`
  ignora el tinte del modelo → hornearlo en la textura (motas blancas en la spriggan); (3) pies a .07 y tinta del piso a .05, o
  la mancha tapa los pies; (4) las ramas contaban como piso y el rastro trepaba al pino (`pisos.py`); (5) sus golpes llegan al
  nivel de la voz: volumen × .45 y medir con un `_nivel_fx.py`; (6) no regenerar sin rehacer su retoque: `a_draugr`,
  `a_spriggan`, `a_atronach`, `s_frostflow`, `s_gato`.

### 8.18 REVISIÓN PRE-RENDER de cada toma (16-dic-2026; RGC §R78)
Fallos que salieron hasta el MASTER subido de `fo_lugares_perturbadores` y que ningún candado ve: cámara mirando demasiado abajo
(sujeto cortado arriba o bajo la barra EST/INV/DATOS/MAPA/RADIO), camión de reversa, cuerpos en pose T cayendo de cabeza,
bandera despegada del mástil, nightkin visto a plomo (sin cabeza ni manos a la vista). Antes de cada render:
`python nucleo/atlas3d/render.py <toma.json> <carpeta> --cuadros 0 2 4 … <anclas>` → hoja → lista de §R78 (encuadre con margen
de HUD, orientación de lo que se mueve, poses, ángulo 3/4 a ras para personajes, uniones de utilería, malla). Reglas prácticas:
el punto al que mira la cámara = centro del SUJETO (no el suelo bajo él); un modelo que avanza se orienta por su vector de
velocidad, no por un yaw fijo (wow.export mira a +X, Bethesda a +Y: comprobar el frente en el primer cuadro); cadáveres = pose
de muerto del juego o tendidos (rot X 90°) sobre el suelo, nunca el modelo de reposo; utilería colgante comparte el punto de anclaje
de su soporte.

### 8.19 VEHÍCULOS Y AVIONES (18-dic-2026; el usuario en `fo_24_horas`: «vehículos y aviones MAL en cada escena»)
El MASTER ya estaba subido y hubo que re-renderizar 5 tomas y subir otro video (YouTube no deja cambiar el archivo). Nada de esto
lo veía `chequeo.py`; solo la hoja. Antes de poner un vehículo o avión en CUALQUIER toma:
1. **Medir el frente del .glb, nunca suponerlo.** `capaModelo`: `rotation.y = atan2(du·MAPA, dv·D) + frente`; frente +Z → 0,
   −Z → 180, −X → 90, +X → −90. Medidos (Bethesda, `videos/_kit_atlas3d/modelos_fo/`): `camion_randall` y `auto_ancianos` −X → 90;
   `caza` (dlc04fighterjet, el de Point Lookout) −Z → 180; `bombardero` (b29_damagestatic) +Z → 0; `avion_comercial`
   (nv_mccomplane01) −Z → 180; `avioneta` (nvsmallpropplane01) +Z → 0; `vertibird_navarro` (ENTERO y sano) +Z → 0;
   `vertibird_suelo` +Z; `vertibird_vuelo` sale chico y de lado (no usar). Uno nuevo: escena de prueba de 1 cuadro con el modelo
   rodando hacia el este (`atlas/_prueba/veh/`) antes de meterlo en la toma. Con `frente` mal, los aviones vuelan DE LADO.
2. **`tumba` depende de hacia dónde mira la nariz:** nariz en −Z → tumba > 0 = nariz ABAJO; nariz en +Z → tumba > 0 = ARRIBA.
3. **No poner `nivel=0` a vehículos.** El `nivel` por defecto (`caja.min.y`) los apoya; `nivel=0` entierra los que traen el
   origen en el centro (car02 va de y −59 a 52 → medio auto bajo el mapa = «mancha oscura»). Siempre `mancha` (≈ 1,6-1,9) para la
   sombra de contacto: con sol rasante sin ella parecen flotar.
4. **Sobre la carretera DIBUJADA, no en la coordenada del .esm.** Las del juego caían ~1,2 u al sur del trazo del Pip-Boy:
   medir la carretera en la textura del mapa (lista de puntos, `carr(u, lado)`) y poner cada vehículo en su carril.
5. **Separación real:** dos vehículos juntos ≥ su ancho + margen y nunca a menos de su LARGO en la misma línea (el auto quedó
   DENTRO del camión: 0,6 u de separación para un camión de 1,7 u). Mirar que no se tapen desde la cámara de esa toma.
6. **Lo que vuela se mueve por `camina` + `dy` (ayudante `vuelo()` de `fo_24_horas/atlas/tomas.py`)** y su nariz sigue el
   rumbo sola; al despegar, `dy` POR ENCIMA de la losa (la losa sube a .6: un avión a .55 iba enterrado). Estela = `estela_ast`
   clara (es aditiva: un color oscuro no se ve). Desde el 18-dic la estela se dibuja por TIEMPO (`aT` en atlas.js): antes, con
   un avión que rueda lento y luego acelera, la estela salía POR DELANTE del avión.
7. **Nada de láminas ni puntos de luz en lugar del vehículo:** si la voz nombra un avión/vertibird, se ve el MODELO entero
   (el «vertibird» era una foto y el «avión» de T6 era la cabeza de luz de la ruta). Rutas que acompañan a un modelo: finas
   (`ancho .05`) y `punta=False` (la punta se leía como un globo o una «barrita»).
8. **Que se vea:** a dist 70 un avión de escala .0014 no existe; los que caen nacen DENTRO del encuadre (h 8, no 15) y la
   cámara a ≤ 30. `chequeo.py` avisa «FUERA de cuadro» (R58-9): no ignorarlo.
9. **Vehículo parado o estrellado que la voz necesita quieto** (motor muerto, chatarra, vertibird caído): `posa="motivo"`; un
   vehículo que rueda frena con curva (`rodar()`: velocidad constante y frenada suave), nunca se planta en seco.
10. **Modelos distintos entre tomas** (`repetidos.py`: firma = asset): el mismo avión en dos tomas es reciclaje salvo `vuelve`
    (el MISMO objeto). Buscar variantes en el .bsa: `python nucleo/atlas3d/bethesda/modelo.py fo busca "meshes/vehicles/*"`.
Hoja §8.18 de cada toma con vehículos: de frente o 3/4, apoyado, dentro de cuadro, nariz al rumbo, sin otro vehículo encima.
11. **Sombra que lo pega al suelo (19-dic; Tlacuache: «una sombra a varios metros se lee igual que flotando»):** con sol bajo la
    sombra del motor cae lejos del vehículo. Lo que VUELA lleva `sombraSuelo` (altura del suelo; en `vuelo()` = `sombra=(suelo, tamaño)`):
    la `mancha` se queda en el suelo bajo el avión, chica y tenue arriba y oscura al bajar, y así se lee que cae o aterriza y DÓNDE.
    Lo que está PARADO o estrellado lleva `mancha` grande (≥ su ancho) pegada debajo; si la toma es de choques, subir el sol
    (`sol=[20,75,-45]` en T5 de fo_24_horas) para que las sombras sean cortas.
    Opciones de `capaModelo` (19-dic; TODAS opcionales: un modelo que no las pide se dibuja idéntico a antes, el motor lo comparten
    otros videos): `sombraSol:false` = el modelo no proyecta sombra del sol (sobre una losa elevada caía en el mapa de abajo, lejos);
    `manchaNegra:true` = mancha de contacto casi negra y dibujada DESPUÉS del mapa y la losa (`renderOrder 6`: con el orden de siempre
    el mapa transparente la tapaba y no se veía); `manchaForma:[x, z]` = mancha alargada en los ejes del .glb que gira con el
    vehículo; `sombraSuelo` = mancha en el suelo bajo lo que vuela (se apaga a más de ~4,5 u de altura). En fo_24_horas `toma()` pone
    `sombraSol:false` + `manchaNegra:true` por defecto en todo modelo.
12. **Personas de Bethesda SIEMPRE con `adjuntos="tal cual"`** (cabeza y manos son nifs aparte; sin eso salió Randall SIN cabeza y la
    cabeza del anciano en el cofre del auto). Tamaño de persona junto a un auto ≈ la mitad de su largo (`.006` con autos a `.0028`).
    Esqueletos y cadáveres del .bsa vienen en pose T: posar ropa + cabeza + manos con `pose_kf.py` (`deathpose1.kf` = sentado contra la
    pared; `floorsleepdynamicidle.kf` = tendido; `deathpose2.kf` NO sirve).
13. **Comentario `# …` a mitad de una llamada se traga el resto de la línea** (pasó 4 veces en fo_24_horas: colchón, radio, barril y
    ventisca salieron TODA la toma porque su `t0`/`t1` quedó dentro del comentario). El comentario va en su propia línea.

### 8.20 Objetos PLANOS y piezas nuevas de `tes_builds_trampa` (19-dic-2026; Gavilán)
1. **Armas, libros, engranajes, flechas y guanteletes se miden con `ancho` (lado mayor), NUNCA con `alto`**: `alto` normaliza la
   altura Y, que en un objeto acostado es su GROSOR → salían 5-25 veces más grandes (arco ligado de 55 u = «cortina morada» que tapaba
   media toma; hacha de 26 u, guantelete de 7 u). Antes de poner un modelo nuevo, mirar su caja (Y contra planta). `oculta` va ANTES de
   medir: quitar carcaj (`Quiver|Arrow1`), sangre (`Blood|^Scb`), llamas del arco ligado (`Refraction|Flames`) y rayos de las piedras.
2. Modelos de Skyrim que NO sirven tal cual (rejilla `tes_builds_trampa/atlas/rev/hoja_prueba_objetos3/4.jpg`): `dlc02/.../dlc2blackbook01`
   = caja gris sin textura (usar el de `clutter/books/book02/`); `archerytarget` del trípode = sin disco (usar `archerytarget01.nif`);
   `chatarra_enana` parece piedra; hacha de batalla orca = palo (la de una mano `orcishhandaxe` sí se lee de pie).
3. Lo que la voz nombra y NO tiene modelo verificable (Armadura de Ahzidal) → ventana de clip real (U13) en vez de letrero sobre papel vacío.
4. Opciones NUEVAS de capas (solo actúan si la pieza las pide; sin ellas todo se ve igual que antes): `grito_onda` → `viaje` (fracción del
   camino que recorre cada palabra, def. 1), `alzaPal` (cuánto sube sobre la onda, def. 1), `relevo` (cada palabra se apaga al salir la
   siguiente); `barra_aguante` → `muerde=0` (sin tramo rojo: «no gasta aguante» no puede verse como gasto).

### 8.21 SOMBRAS QUE NO SE CORTAN AL ALEJAR: caja de sombra por HUELLA (19-dic-2026; el usuario: «cuando alejamos la cámara desaparecen»)
- **Causa:** `ajustarSol()` (8-dic) ponía un CUADRADO de ±0,95 × dist (14-115 u) centrado donde el rayo del centro del cuadro toca
  el suelo. En plano bajo o inclinado, lo que se ve al fondo cae fuera del cuadrado y ahí la sombra se corta en seco (las terrazas
  de la colina del fondo, a pleno sol). Sin `ambientacion` quedaba la caja fija ±70 del arranque.
- **Ahora (`ajustarSolHuella`, atlas.js, TODA toma):** cada cuadro, 17 rayos por el borde del cuadro + centro contra el suelo
  (`y = 0`), con tope `lejos` = máx(80, 6 × dist) para los que miran al horizonte → HUELLA; se pasa al espacio del sol (marco fijo
  al mundo, sol a 2000 u mirando al origen) y se RECORTA a las cajas de lo que proyecta sombra (mallas visibles con `castShadow`,
  caja local cacheada; las InstancedMesh se recalculan si cambian sus instancias) → en planos lejanos cubre el mapa entero sin gastar
  texeles en el vacío. near/far = lo que proyecta + el suelo bajo la caja (un receptor más allá de `far` three lo pinta iluminado).
  Bordes a una rejilla del mundo (sin temblor con la cámara casi quieta). `shadow.bias` se reescala al rango near-far para que en el
  mundo valga lo mismo que antes (sin sombras despegadas).
- **Medido (19-dic):** `mc_herobrine` T7 a 9 s (dist 21, cámara baja mirando la colina): antes el fondo sin sombras, después con
  ellas (`previews/atlas_sombra_huella_antes_despues.jpg`, arriba antes, abajo después); a 13,6 s (dist 3,7) y en las vistas de mapa
  los cuadros son idénticos píxel a píxel; `tes_builds_trampa` at_p8 (Skyrim, dist 13-89) sin cambio visible. Hoja:
  `previews/atlas_sombra_huella_hoja_mc.jpg`.
- **Opciones:** `"sombra": "fija"` = la luz de antes del 19-dic, para RE-RENDERIZAR TRAMOS de tomas ya renderizadas sin que cambie
  la luz a mitad del video · `"sombra": {"min": 6, "lejos": 120, "suelo": 0}` = media caja mínima, tope de lejanía, altura del suelo
  (mundos voxel muy altos: `suelo` a la altura media del terreno) · `false` = sin ajuste (chequeo da ERROR en 3D).
- **Revisar:** `render.py --cuadros` imprime `sombra=[ancho, alto, profundidad, dist]` de la caja en cada cuadro.

## 9. ADAPTACIÓN A OTRO JUEGO: FALLOUT (PIP-BOY) — demo `videos/_atlas_yermo/` (2-dic-2026)
Demo de 2:15 para Radio Yermo, NO subida: «Fallout 3 nació de un mapa». La receta del kit se queda igual:
- papel el 90 % del tiempo;
- losa con glow y DOF;
- papel → diorama → papel;
- ★ por toma.

Lo que cambia es la PIEL del canal y de dónde salen el papel y el diorama. Archivos:
- `mapas/pipboy.py`, `atlas/tomas.py`, `montaje.py`;
- formas 3D y animaciones nuevas en su `ESTADO.md`.

### 9.1 Lo que funcionó
- **Papel = mapa ORIGINAL del juego teñido de fósforo.** Se parte del mapa local de FO3 (Yermo Capital, gris, 1634²), se lleva a 4K con ESRGAN y se pasa por la rampa negro → `FONDO` (6,28,10) → `VERDE` (40,255,70) de `mg_fo`. Así es la pestaña MAPA del Pip-Boy sin repintar nada: sigue siendo el original (U1).
- **`orla: 0` y `falda` verde-negra (#020a04).** Con un mapa gris, la orla espejo sale gris-blanca y rompe la pantalla. El mapa flota sobre la pantalla apagada del Pip-Boy.
- **Colores de facción DENTRO del fósforo.** Todo lo demás es verde; una losa cian sobre el verde se lee al instante.

  | Color | Hex | Uso |
  |---|---|---|
  | CIAN | #58d6ff | agua limpia |
  | ácido | #9dff3a | radiación |
  | ACERO | #9fd0ff | Hermandad |
  | ROJO | #c0302a | Enclave |
  | NARANJA | #ffb347 | bombas |
  | ÁMBAR | #ffc04a | chapas / venta |

- **Diorama = maqueta de terminal.** Manzanas de ciudad extruidas desde las calles del mismo mapa, agua oscura #0b3a16 y la columna de luz del purificador (`sello` + `nova`). Sube del papel y vuelve al papel en la misma toma (`diorama_pureza`).
- **Interfaz del juego anclada, en el montaje:**
  - marco fijo del Pip-Boy: pestañas EST · INV · DATOS · MAPA · RADIO, con la elegida en escuadra;
  - zona y año abajo; el año rueda de 2277 a 2287;
  - banda oscura degradada detrás (sobre el mapa claro no se leía);
  - marcadores del mapa del Pip-Boy (escuadras que se cierran, rombo, línea y rótulo con caja) anclados a las `anclas` del render;
  - piezas de `mg_fo`: radio, terminal, ficha, aviso, botín, años, contador y pegatina.
- **Acabado CRT en el montaje, no en el 3D:**
  - brillo de fósforo (bloom de brillos) y viñeta;
  - barrido cada 3 filas y parpadeo leve;
  - encendido y apagado de pantalla;
  - interferencia en 2 cortes.
- **Sonido:**
  - OST oficial de FO3 en tres tramos: Wandering the Wastes → Behemoth en Liberty Prime → Main Title al cierre;
  - SFX del Pip-Boy: pestaña, terminal, ubicación descubierta, Geiger, V.A.T.S., misión completada;
  - SFX que pide la voz: grúa y cadena, pasos del robot, bomba nuclear, agua, sello.

### 9.2 Trampas (cada una costó una vuelta)
- **`preparar.py` no hace el diorama de mapas grises:** busca colores de pintura. Se usa un script propio con el MISMO contrato de archivos (`dio/dc_alt|pin|agua|rec` y `formas.json`).
  - Manzanas = huecos entre líneas de calle (apertura con líneas + cierre).
  - La cuenca se traza a mano sobre un recorte 4K con rejilla: el umbral automático daba 28×49 px.
- **El mapa de FO3 no trae letras.** Los nombres son marcadores 2D anclados; no se inventan letras sobre el papel.
- **Las líneas rectas brillantes del mapa son costuras de teselas** (rejilla de ~96 px), no calles ni puentes. Si el puente no se ve en el mapa, la ruta va como ESQUEMA.
- **Sin wow.export.** Fallout no tiene «mundo real», así que el 3D grande es solo el diorama del mapa (modo 1). Las figuras (Liberty Prime, la mininuke) son pegatinas 2D ancladas a puntos de la ruta (`r0…r20`).
- **Fandom responde 402 a la página.** Hay que usar la API (`fallout.fandom.com/api.php`, `prop=pageimages`) con UA de navegador. Las imágenes de `static.wikia` bajan bien.
- **La cabeza de la ruta era roja fija en `capaRuta`.** Nueva opción ADITIVA `puntaColor` / `puntaColor2`; el valor por defecto no cambia.
- **Un marcador anclado a un punto que la cámara deja atrás se sale de cuadro.** Hay que anclarlo a un punto que siga en cuadro todo el tramo: RÍO POTOMAC va al charco del cauce, no al nacimiento. Revisar `vis` en el `.anclas.json`.
- **Bahnschrift no trae ▲ ni ▶:** se dibujan como polígono.
- **Los avisos del HUD no traen caja** (`mg_fo.aviso`). Sobre el mapa claro necesitan una sombra verde oscura difusa detrás.

### 9.3 Improvisaciones (★) nacidas de la frase (ninguna es plantilla)
- «visto desde arriba» → cenital + mira de VISTA CENITAL con brújula.
- «cauce seco» → polvo a lo largo del cauce.
- «colgado de una grúa» → Liberty Prime baja colgado de un cable con gancho sobre la Ciudadela.
- «aplastando al Enclave» → huellas de polvo cada 0,45 s y la barra de vida del Enclave que cae con cada bomba.
- «como quien tira piedras» → la mininuke vuela en arco desde Prime y revienta en nova naranja con destello.
- «reverdecieron» → arbustos que crecen en la orilla.
- «gratis… vendiéndola» → flechas cian y sello GRATIS; luego flechas ámbar encima y sello SE VENDE.
- «diez años después, en Boston» → flecha que sale del mapa al NE y el año del marco rueda.
- «bebe de la cuenca, no del río» → marcadores finales BEBE DE AQUÍ / DE AQUÍ NO.

### 9.4 Para el siguiente juego con mapa sin color
- Teñir el original con la paleta de la interfaz del canal.
- `orla: 0`.
- Diorama con `pipboy.py` como modelo (mismo contrato de archivos).
- Marcadores anclados en lugar de letras.
- El acabado de pantalla del juego, en el montaje.

Tiempos medidos: las 7 tomas (135 s de 3D) en ~4,5 min; el montaje (interfaz 2D + acabado CRT + mezcla) en ~15 min, solo CPU.

### 9.5 Primer video largo con el kit: `videos/fo_mojave_despues/` (3-dic-2026, 11 tomas, 189 s de 3D)
- **Toma de > 20 s o con salto de cámara → ventana de clip real DENTRO de la toma** (U13), no rehacer la cámara: `atlas/tomas/_ventanas.json` + `desde` en `efectos.py` retoma la toma donde iba. T7 tapó así un salto de ~33 u en 3 s con 2,3 s de combate real en la presa, sin re-render.
- **Si la voz dice que algo NO se ve claro en la serie** (el cartel borroso de T2E5), no se presenta una imagen del juego como si fuera de la serie: foto del juego rotulada «EN EL JUEGO» + aviso de texto «EN LA SERIE: …».
- **Nada de blancos rotulados sin fuente** (T11: Nellis y Camp Golf fuera; las 77 ojivas caen hacia Las Vegas sin nombre). Lo canon (23-oct-2077) sí, con su fuente en `_investigacion.md`.
- **Sitio FUERA del mapa (Área 51): maqueta-esquema en una isla de papel** a su rumbo real desde el borde (`FUERA` en `tomas.py`, medido), con plano LATERAL desde el oeste para que el borde del mapa se lea como frontera.
- **Sello y foto en la misma esquina se pisan:** mira cada cuadro del HUD final aunque el chequeo dé 0 ERROR (T8: la foto del episodio 4 tapaba «GUERRA CIVIL»; arreglo = mover la foto y rehacer SOLO `hud.py`, sin GPU).
- **Dos lotes de 5-6 tomas** (flujo `disenar-tomas-3d` + un subagente que integra, prepara, renderiza por turno y aplica `efectos_cambios`) cupieron en una tarde; la crítica cambió 3 tomas antes del render, y eso ahorró re-renders.


## 10. ADAPTACIÓN A OTRO JUEGO: SKYRIM (PERGAMINO NÓRDICO) — demo `videos/_atlas_tamriel/` (2-dic-2026)
Demo de 1:56 para Crónicas de Tamriel, NO subida: «La Garganta del Mundo». Voz del Profeta (8 de 10).

La receta del kit no cambia:
- papel casi todo el tiempo;
- losa con glow y DOF;
- papel → diorama → papel en la toma E;
- ★ por toma.

Archivos:
- `atlas/tomas.py` (las 7 tomas y su ★ en la cabecera);
- `atlas/preparar_sepia.py`;
- `montaje.py`;
- `mapas/_coords.json` y `mapas/_fuentes.txt`.

### 10.1 Lo que funcionó
- **Papel = el mapa de papel ORIGINAL del juego.**
  - Fuente: UESP `File:SR-map-Skyrim.jpg` (2048×1536, el de la caja de coleccionista), llevado a 8K con `reescalar.py`.
  - Ya es sepia: no se tiñe, y sus letras en inglés (Whiterun, Throat of the World) se quedan (U1).
  - Los nombres en español van como rótulos 2D anclados.
- **Coordenadas: `gamemap.uesp.net` con una afín LOCAL.**
  - Se calibra con 4 íconos dibujados cerca de la zona (`_coords.json` → `_local`).
  - El mapa de papel es artístico, no una proyección: la afín global de todo el mapa erraba 1-2 % justo en el macizo.
  - Hay que revisar `_coords_check.jpg` antes de diseñar.
- **Diorama de un mapa de TINTA.**
  - `preparar.py diorama` busca pintura de color y en el papel sepia marcó 80 % de montaña.
  - `preparar_sepia.py` deja el MISMO contrato de archivos (`_rec|_alt|_pin|_agua|_mont` y `_pol.json`):
    - montaña = densidad de tinta (black-hat → cierre y apertura), así ríos y caminos sueltos no cuentan;
    - domo en la cumbre de UESP;
    - pintura del canal: valles verde pino, laderas sepia y nieve hueso.
  - En `diorama`: `alto` 6 y `exagera` 1.0 (con menos sale un cono).
- **Sin mundo real.** Skyrim no tiene wow.export, así que el 3D grande es solo el diorama (modo 1). Las figuras (Barbas Grises, Paarthurnax, Alduin, el troll) van como medallones o fotos 2D con su CARA (R44).
- **Piel del canal en el 2D:**
  - `mg_tes` (Bahnschrift Condensed, `separador`, `_humo`, `_sello`) más las utilidades de `mg_atlas`;
  - paleta: papel sepia, tinta, HUESO, azul HIELO solo para la Voz y rojo sangre en tachones y sellos;
  - créditos del mapa en la insignia («Mapa original y datos: UESP»).
- **Sonido:**
  - OST oficial: Distant Horizons para el viaje, y Peace of Akatosh desde que sube el diorama;
  - SFX de lo que nombra la voz: pasos, retumbo de los Barbas Grises, ventisca, grito y sello.
- **Tres capas nuevas en `atlas.js`, ADITIVAS:**
  - `huellas`: pisadas a paso constante, para que un contador 2D vaya con ellas;
  - `mirada`: rayo de la cumbre a lo que «se ve» desde ella;
  - `ventisca`: remolino que se abre en `abre`.

  Detalle en `atlas3d_capas.md` §5.19.

### 10.2 Trampas (cada una costó una vuelta)
- **`luces` reparte faroles por TODA la polilínea cada `paso`.** Con varios pueblos en una `ruta` y `paso` chico sale una raya de luz entre ellos. Un farol por sitio = una capa `luces` por punto, con una ruta de dos puntos casi iguales (helper `faroles()` en `tomas.py`).
- **`luz` va en `xyz`, no en u, v.**
- **El GLOW de la losa con cámara rasante** (incl ≲ 30°) pinta puntos negros en el filete de la cara. En vistas rasantes: `brillo: false` y `canto` claro (#c9b48a).
- **Una vista rasante enseña el vacío al fondo:** fov 26-28 e incl ≥ 27.
- **Sobre el papel claro una ventisca blanca no se ve:** copos `tam` .42, `n` 1800, y el `mapa` con `oscuro` .42 mientras dura.
- **`nova` + `niebla` juntas = destello blanco** que borra el cuadro: una de las dos.
- **Un medallón anclado a un punto alto del 3D se sale del cuadro** cuando la cámara se acerca. Medallón en posición fija de pantalla con línea punteada a su punto (`med(pos=…)` en `montaje.py`).
- **Una regla 2D anclada encima de la losa mide aire:** anclas `pie` (en el papel) y `tope` (en la cara).
- **`abre` (y todo campo de tiempo nuevo) hay que pasarlo a local en `toma()`.**

### 10.3 Improvisaciones (★) nacidas de la frase
- «nacieron los hombres» → faroles que se encienden en los pueblos.
- «desde su cumbre se ven…» → rayos de MIRADA a Soledad y Ventalia, con destello donde tocan.
- «siete mil pasos… terminas en Carrera Blanca» → HUELLAS hasta la plaza, con contador de pasos, y el macizo se hunde en «ninguna cima».
- «tiembla la tierra» → onda del Thu'um y DOVAHKIIN en azul hielo temblando con el cuadro.
- «una ventisca que solo se abre con la Voz» → la VENTISCA se aparta con CIELO DESPEJADO.
- «los antiguos nórdicos… herida en el tiempo» → tres estandartes y el sello azul con haz.
- «setecientos sesenta y seis metros» → vista rasante, el macizo sube poquito, regla 2D y sello CERRO DE 700 M.

### 10.4 Para el siguiente juego con mapa de tinta
- El papel original tal cual, con sus letras.
- Afín LOCAL por zona.
- Diorama con `preparar_sepia.py` como modelo.
- Figuras como medallones 2D con cara.
- Comprobar la cámara rasante sin `brillo`.

Tiempo medido: las 7 tomas (116 s de 3D) se renderizaron en ~6 min (~12 cuadros/s).

## 11. ADAPTACIÓN A OTRO JUEGO: MINECRAFT (VOXEL CON MATERIAL DEL JUEGO) — demo `videos/_atlas_minecraft/` (13-dic-2026)

Pedido: «1 de prueba para un canal nuevo de Minecraft, con su estilo voxel obviamente y objetos del Minecraft… 30 segundos con
narración como si fuera el inicio de 1 video». Tema: el creeper nació de un error en el modelo del cerdo (minecraft.wiki,
Creeper › Development; mecha de 1,5 s = 30 ticks, › Behavior). Voz David (`qRUgOhnxGASxirG4fKjv`, cuenta 4).

### 11.0 Decisiones del canal (14-dic-2026, el usuario)
- **Canal en INGLÉS:** la ayuda de YouTube («Use automatic dubbing», support.google.com/youtube/answer/15569972) dobla un video
  en inglés a 20 idiomas (español, portugués, francés, alemán, italiano, hindi e indonesio con entonación expresiva) y uno en
  español solo a 3 (inglés, portugués, árabe). Escritura y nombres = versión inglesa del juego.
- **Voz = Alex - Upbeat, Energetic and Clear** `yl2ZDV1MzN4HbQJbMihG` (biblioteca pública, americana, joven), `eleven_v4_turbo`,
  `language_code="en"`. Muestras comparadas: `videos/_muestras_voz_mc_en/` (Brian, Michael C. Vincent, James, Russell).
- **Sin música de C418 ni de Lena Raine** (excepción a §R19 «canales de juegos = OST»): un video con contenido reclamado por
  derechos NO se dobla, y la OST de Minecraft es de sus compositores. Música propia sin reclamos (Lyria, piano/ambiente en el
  espíritu del juego, o la Biblioteca de audio de YouTube); los SFX del juego sí.
- **Competencia medida (14-dic, búsqueda en YouTube, cuadros de sus videos más vistos):** nadie hace el formato «mapa que se
  levanta en 3D». Casi todos son captura del juego con rótulos (Skip the Tutorial, Prism, Sipover «the entire history of
  minecraft, i guess» 38 M, Crescendex, Wifies 4,3 M subs), motion graphics de documental (neo «How Minecraft Was Made»,
  The Game Theorists) o cámara con la cara (EYstreem). Los más cercanos usan modelos 3D renderizados: **Block Facts**
  (1,8 M subs, escenas 3D con los modelos del juego) y **Flatlife** (bloque 3D + clips con su fuente).

### 11.1 La receta §8.16 traducida a Minecraft
| Ingrediente de `_ref_forsaken` | En Minecraft |
|---|---|
| mapa ORIGINAL del juego | el MAPA del juego (objeto «mapa lleno»): `minecraft/mapa.py` lo pinta con los colores MapColor y el sombreado por el vecino norte, sobre `map_background.png`; lo transparente del papel deja ver tablones de roble |
| entrada desde la mesa | toma A: el mapa sobre un piso de tablones GIGANTE (1 bloque = 25 del mundo) con antorchas que echan llama, librero, mesa de trabajo, barril y farol, todo bloques reales (`mesa.py`) |
| solo la zona brota con acantilado | la llanura (radio ~33 bloques, borde irregular) SUBE del papel por grupos con rebote y cada bloque hace «pop»; los estratos (lecho de roca, pizarra profunda, piedra con menas, tierra) son el acantilado |
| edificio apoyado | casas de aldea de la llanura armadas con bloques reales (cimiento de piedra labrada, troncos, tablones, vidrio, puerta, escaleras de tejado, antorchas de pared), pozo, huerto con canal de agua, faroles |
| cámara a ras mirando arriba | contrapicado al creeper («así nació el creeper»): giro 32, incl −8 |
| atmósfera | tarde dorada (`ambientacion` sol 1,35 / relleno .5), cielo con degradado, sol cuadrado y nubes del juego (`cielo_mc`, 1 texel = 12 bloques), niebla suave, hojas que caen, luciérnagas en el estanque, llamas de antorcha |
| efecto en capas | la EXPLOSIÓN: bolas `explosion_0-15` en dos olas, humo `generic_7→0`, luz con halo, temblor, bloques enteros que vuelan con su textura y caen como OBJETOS TIRADOS (flotan y giran), trozos, y el cráter real en la malla y en el mapa |
| 2D legible | la INTERFAZ DEL JUEGO con su letra bitmap (`minecraft/letra.py`): /title «Llanura», barra de objetos, tooltip, aviso «¡Progreso realizado!», barra de jefe, subtítulos del juego; textos oficiales de `lang/es_mx.json` |
| vuelta sin corte | «Minecraft» → la zona se hunde en el papel y el mapa queda con el cráter (`calco_mc` con el mapa «después») + medallón del creeper recortado de la toma |

### 11.2 Piezas nuevas (código)
- `nucleo/atlas3d/minecraft/extraer.py` — copia del `client.jar` instalado (texturas, modelos, blockstates, fuentes, idiomas,
  sonidos del índice) a `videos/_kit_atlas3d/modelos_mc/` (fuera de git). Correr con `python -X utf8`.
- `minecraft/bloques.py` — modelos y blockstates del juego (padres, variantes, multipart, rotaciones), atlas 1024² con borde
  envuelto, tinte de bioma del colormap, cullface con VENTANAS de ocultación (una cara se oculta solo mientras su vecino
  existe), AO por vértice, agua sintética (el juego no trae modelo). `Mundo.guarda()` → json + .bin + atlas.
- `minecraft/construir.py` — terreno, roble, abedul, casa, pozo, huerto, farol. `minecraft/mapa.py` — el mapa del juego.
- `atlas.js` §MINECRAFT — capas `voxel` (animación en la GPU: atributos aT/aH/aC), `ente_mc` (cerdo, creeper y el MORFO
  cerdo → de pie → creeper con disolución por texel; camina, gira, mira a cámara, mecha de Java), `item_mc`, `particulas_mc`,
  `vuelan_mc`, `cielo_mc`, `calco_mc`, `temblor_mc` (`posCamara`).

### 11.3 Trampas (cada una costó una vuelta)
- **Los colores por vértice del juego van en sRGB:** sin pasarlos a lineal (`pow 2,2` al cargar) el pasto sale gris oliva.
- **El agua con luz Lambert y sol bajo se ve gris:** el agua va sin luz (`MeshBasicMaterial`) con el azul del bioma.
- **Cámara a ras entre matas = pantalla tapada de hierba:** el pasillo del personaje y de la cámara se deja sin `short_grass`.
- **`alturas` cuenta aleros de tejado:** el personaje junto a una casa lleva `y` fija, no la altura de la columna.
- **Nubes a `nubesY` 26 con la cámara arriba tapan el mapa:** el cielo entra solo cuando la cámara ya bajó.
- **La luz del estallido a 80 quema el cuadro:** 30 con halo 4; la cámara retrocede a ~9,5 bloques en el BUM.
- **Glifos bitmap:** el primero de la lista de proveedores gana; ancho = última columna con alfa + 1; espacio = 4.

Tiempo medido: B (27,4 s) = 822 cuadros en 42 s; A en ~10 s.

### 11.4 Lo que sumó `mc_farlands` (Far Lands, 19-dic-2026; Gavilán)
Mundos por toma en `videos/mc_farlands/atlas/mundos.py` (generador propio de Far Lands por densidad 3D con `ruido3`: columnas
estiradas en un eje = la pared; `pared_lejana()`/`pon_pared()` = pared sin interior macizo) y tomas en `tomas.py` (un `def Tn()`
por toma, cámara con `Toma.cam(t, x, z, y, dist, incl, giro)` y `Toma.alto(...)`, siempre norte arriba y giro ≤ 35°).
- **Capa `voxel`:** `desfase` (s que se retrasa el reloj de la capa), `popAdelanto` (uPop0), `hondoHunde` (cuánto se hunde,
  distinto de `hondo`, lo que sube), `mueve: {x|y|z: claves en bloques}` (la capa entera se desliza: la pared de T8a se va
  53 cuatrillones al norte). `hondo` NEGATIVO = la capa CAE desde arriba (el Stack de T2).
- **Piezas nuevas:** `lluvia_mc` (lluvia o `nieve` con su textura, `area`/`y`/`n`; la negra de las Far Lands = `color`
  oscuro y n ≥ 10 000 en un área chica, si no, no se ve), `cartel_mc` (el letrero de roble con texto en la fuente del juego;
  `revela` = una línea por palabra de la voz), `ente_mc` con `yk` (claves de altura: cae, sube), `nombre` (nametag del juego,
  se ve a través de los bloques como en el juego), modelos `lobo`, `lobo_manso`, `calamar` (con `nada`/`fase`); partículas
  `corazon` (domar) y `chispa` (fuegos artificiales del juego: `centro`, `t0`, `colores`); bloque `lava` en `bloques.py`.
- **TRAMPA (costó 2 tomas): piezas «pop» en una capa con `hunde`.** Un bloque que solo brota con `pop` lleva `sube` =
  −NUNCA/4; el hundimiento escalonado hacía `(aT.x − sube0)·hundeK` ≈ −1e7 y el bloque moría desde el segundo 0 (el muro
  entero de T2 y la pared de T6 invisibles, sin error). Arreglado en `MC_VERT`: esas piezas se hunden en `hunde`, sin escalón.
  Si un muro «no sale», probar la capa sola sin `hunde` antes de sospechar de la carga.
- **TRAMPA: el .bin explota sin cullface.** Dos bloques vecinos solo se tapan si tienen el MISMO `sube`, `pop` y `fuera` (o
  ambos `fuera` = NUNCA): un `sube` distinto por bloque deja todas las caras (T8a: 104 MB con 43 k bloques). Cuantizar los
  tiempos por chunk (`x // 8 * 8`) o por grupo (`ZonaGrande`: la pared brota en bloques de 16×16) → 50 MB. `pon_pared()` quita
  el interior macizo. Límite práctico ~150 MB por capa.
- **Cámara en las Far Lands:** el terreno llega a y 70; con la mira en la cima y `dist` < 40 la cámara queda pegada a una
  ladera (cuadro de pasto + cielo). Para leer los cañones a rayas: `dist` 50-80, `incl` 36-44. Al pie de una pared, nunca
  `incl` negativa (la cámara se entierra: cuadro negro) y despejar árboles y cascadas del claro (`CLARO`, `SIN_CASC`).
- **Revisión:** hoja de cuadros cada ~1,5 s (`render.py --cuadros`) + `chequeo.py` + `repetidos.py`; `_horneados` en cada capa
  voxel para que `chequeo.py` vea lo que cambia dentro de la malla.

### 11.5 KIT «AIRE Y DATO GRANDE» (23-dic-2026; Ajolote, jornada) — `minecraft/capas_mc.js`, `minecraft/aire.py`, final de `nucleo/mg_mc.py`
**✔ LISTO PARA USAR (23-dic, aviso para `mc-video`): revisado en cuadros de cuatro tomas de `mc_farlands` y en una prueba de 10 s
(`videos/_kit_atlas3d/ajolote/2026-12-23_mapped_in_blocks/prueba_10s.mp4`, muda mientras falte el disco E:).** Archivos: los tres del
título; `atlas.js` no se tocó. Nada se prende solo: las tomas viejas quedan igual.


**Diagnóstico de los dos videos** (hojas de un cuadro cada 10 s; el canal tiene 2 videos y ~1 800 vistas, 30 % visto en Herobrine:
muestra chica, solo orienta), por impacto:
1. **Todo el Atlas se veía café y apagado.** La bruma, el fondo y el tinte eran los del mapa de WoW (`#6e5a44`, viñeta .55): el cielo
   salía color lodo y el pasto aceituna, junto a clips del juego con cielo azul.
2. **Los datos no se leen en celular.** Toast y subtítulos a `esc` 4 = 9 px en la hoja de 640×360.
3. **Mundo quieto y muros lisos.** Nada se movía con el viento, el agua era azul plano y la piedra lejana, una mancha gris.
4. **Siempre la misma forma de dar el dato:** toast en la esquina o título al centro; el mismo fundido entre clip y Atlas.

**Qué usar y cuándo**
| Pieza | Para qué | Cuándo sí / cuándo no |
|---|---|---|
| `aire.pon(toma, hora)` → `aire_mc` | cielo del juego en degradado, sol cuadrado, nubes 3D de bloques, estrellas, bruma del color del horizonte, luz | SIEMPRE en tomas voxel del canal; `hora` según lo que cuenta la voz |
| `vida_mc` (la pone `aire.pon`) | hojas y matas al viento, agua que corre, variación por bloque, sombras de nube | siempre; `vida=False` si la toma es solo interfaz o bloques sueltos |
| `aire.texto(...)` → `texto_mc` | palabra o cifra construida con bloques DENTRO del mundo: cae, da sombra y se derrumba | 1 o 2 por video, en la frase que lo merece; nunca para un dato secundario |
| `MC.cifra(...)` | la cifra del video, en bloques, sobre clip o Atlas | cuando la voz dice el número; máx. 2 por video |
| `MC.rotulo(...)` | nombre, fecha o cita corta con su objeto en una casilla del inventario | el dato principal del beat; `toast` queda para el secundario |
| `MC.escala(...)` | comparar 2-4 cantidades con barras de bloques a escala exacta | viejo contra nuevo, distancias, alturas; cifras con fuente |
| `MC.corte(...)` | pared de bloques que cae y tapa el cambio clip ↔ Atlas | 3-5 por video, en cambios de capítulo; no en cada corte |

**Tomas 3D** (`sys.path` con `nucleo/atlas3d/minecraft`):
```python
import aire
toma = aire.pon(toma, hora="dia")                        # dia · dorada · noche · nether · end
toma = aire.pon(toma, hora=[[0, "dia"], [14, "dorada"]]) # el sol baja mientras la voz habla
toma["capas"].append(aire.texto("NOWHERE", en=[71, 31, 62], t0=13.2, t1=15.4, tam=.34))   # en = bloques de la capa voxel; y = base
```
- Se pone sobre una toma YA escrita: no hay que hornear otra vez. Quita `cielo_mc` y hereda su `op`, `dir`, `solTam` y `pixel`.
- `aire_mc` manda sobre `ambientacion` (luz, bruma, tinte, viñeta). Ajustes: `solK`, `rellenoK`, `bruma` (multiplicador, admite claves),
  `vineta` (.16), `ao` (.5), `nubesY` (60), `nubes` (opacidad), `viento`. Una toma con `noche` (días que pasan) la sigue usando: pasa
  de `hora` a noche con esos mismos valores.
- Las nubes se apagan solas cuando la cámara sube hasta ellas (adiós a la trampa de `nubesY` de §11.3).
- `vida_mc` va DESPUÉS de todas las capas `voxel` en la lista. Ajustes con `vida={"viento": 1, "manchas": 1, "sombraNube": .2, "agua": 1}`.
- Ancho de `texto` ≈ letras × 6 × `tam` bloques, centrado en `en`: revisar un cuadro con la palabra ya completa (con 7 letras y .42
  se salió la última; con .34 cabe).
- `hora="nether"`: si asoma el mapa claro de la mesa, contrasta mucho con el cielo oscuro (T10 9 s): encuadrar sin él u oscurecerlo. Con terreno
  de netherrack, el fondo rojo se come la silueta: poner al sujeto contra algo claro (lava, `glowstone`) o de más cerca.
- `texto_mc`: solo ASCII; `tam` = bloques por píxel de letra; `bloque` = textura de `block/`; `giro`, `reparte`, `cae`, `brillo`, `color`, `ancla`.

**Datos sobre el video** (en `efectos.py`, con el `mc()` de `mc_farlands`):
```python
mc(MC.cifra(12550821, "blocks from spawn", y=.24), "twelve and a half million", ("blocks|fin", .8), ["twelve"], "cifra Far Lands")
mc(MC.rotulo("NOBODY WILL REACH IT", "Notch - 2011", "item/writable_book.png"), "nobody would ever", ("there|fin", .5), [], "rotulo Notch")
mc(MC.escala([("Far Lands", 12550821, "stone"), ("World border", 29999984, "obsidian")], "DISTANCE FROM SPAWN", "blocks"), …)
dict(tipo="mg", fn=MC.corte(("dirt", "stone", "deepslate")), de=corte - .4, a=corte + .4, marcas=[], x=.5, y=.5, sale=0, nombre="corte bloques", ver=1.0)
```
- El cambio de plano va justo a la mitad de `corte`. Bloques según a dónde se entra: `("netherrack", "nether_bricks")`, `("end_stone",)`.
- `rotulo` y `cifra` bajan la letra solos si el texto no cabe. `rotulo` a `y=.70` deja libre la barra de objetos del clip.
- SFX sugerido del juego: `block/stone/place` al asentarse cada pieza y `block/gravel/break` en `corte`.

**Sombras al alejar la cámara:** comprobado en cuadros de cinco planos abiertos (T1 33 s, T2 44 s y 88 s, T7 9 s, T10 19 s), con la cámara
de 34 a 82 bloques del foco: árboles, cerros y aldeas conservan su sombra hasta el fondo. El módulo no toca `ajustarSol`; la caja que
imprime `render.py` (`sombra=[ancho, alto, prof, dist]`) crece sola. Si en una toma nueva faltan sombras, mirar primero ese dato.

### 11.6 Lo que sumó `mc_pack_seed` (semillas perdidas, 23-dic-2026; Gavilán)
Mundos en `videos/mc_pack_seed/atlas/mundos.py` + `tomas_def.py` (uno por toma), cámara y capas en `tomas.py`, piezas propias en
`capas_seed.js`. Orden de trabajo: `mundos.py Tn` (hornea) → `tomas.py Tn` → `revisa.py` (0 ERROR) → `cuadros.py` → revisor aparte
→ `entrega.py Tn`, que se niega a renderizar sin «revisión pre-render ✔ Tn» en `ESTADO.md`, busca negros y congelados en el mp4 y
escribe `tomas/_lista.json`.
- **Terreno recortado de un mundo real:** el «fondo bajo la base» de `terreno()` queda como PLANCHA flotando si la zona es una isla
  en el aire: se quita del horneado. Cada columna que no nace en el segundo 0 necesita su momento de subir: las del subsuelo
  olvidadas salen como postes y motitas en el cielo.
- **Hundir una zona:** tiempo de cada columna = `hunde + (sube − sube0)·hundeK`. Toda capa con `hunde` lleva `sube0=0`; con `hundeK`
  alto la colina queda como cáscara en pedazos varios segundos, con .015-.05 se va pareja en menos de 1 s.
- **Fondo del mar:** si el agua ya está puesta, su lecho no se anima (se ve picado a través del agua). Lecho de arena, porque con el
  tinte del agua la tierra se ve morada.
- **Cascada:** agua con agua encima = cubo lleno (`alto=1`), y cae recta mientras haya aire (`cae_agua`); en diagonal salen cubos sueltos.
- **Construcciones sobre terreno con ruido:** aplanar debajo antes de poner nada; el cráneo y la torre flotaban un bloque y a
  640×360 casi no se nota.
- **Matas:** `matas(..., sin=…)` deja libre el pasillo entre la cámara y el personaje. El pasto alto es de Beta 1.6: fuera de los
  mundos anteriores.
- **Varios objetos que la voz cuenta («three icebergs»):** nacen con tiempo para verse JUNTOS y enteros en un plano sostenido antes
  de que la cámara se vaya al siguiente dato.
- **Lo que brota del agua (témpanos):** el bloque que reemplaza al agua no lleva `pop`; si nace después, deja un hueco en el mar.
- **Raya blanca que cruza el cuadro:** la capa de nubes vista de canto. `nubesY` lejos de la altura de la cámara en los planos sostenidos.
- **`tomas/_lista.json` va en segundos DEL VIDEO** (ventanas de `tomas_def.TOMAS`), no en tiempo local de la toma: `efectos.py` coloca con eso.
- `item_mc`: `xyz` en coordenadas del mundo, `en` en bloques. `vida_mc` exige una capa `voxel` antes en la lista.
- `cuadros.py` borra los cuadros viejos de cada toma que saca: con una lista parcial, las hojas del revisor quedan incompletas.
- Ritmo medido: 49 s de toma en 109 s de render, 18 s en 45 s.

### 11.7 Lo que sumó `mc_mobs_secretos` (lista de 13 mobs, 27-dic-2026; Gavilán)
Primera LISTA del canal: 14 tomas cortas (18-52 s), una por puesto o por par de puestos, 64 % del video. Mobs con modelo y textura
oficiales (`atlas/modelos.py`), capas propias en `atlas/capas_mobs.js`, trampas completas en `atlas/REVISION.md`.
- **Nether:** `M.cima()` devuelve el TECHO; para apoyar algo en el suelo, `suelo()`.
- **`mira`:** `maxV` pone tope al cabeceo; sin él el cuello se dobla 40° si el blanco está cerca y abajo.
- **Fantasma o versión vieja de un mob:** `macizo=True` + `fantasma` = translúcido sin caras internas. Sin eso se ve como error.
- **Aclarar un mob:** `tinteRGB` (> 1) aclara sin lavar la boca; `blanco` la borra.
- **Mobs grandes (ghast, warden):** el encuadre se comprueba en el cuadro, no solo con `proy.py`: el ghast mide ~4,5 bloques sobre su `y`.
- **Gato dormido:** `ovillo` + textura de ojos cerrados; el `echado` del juego lo pone de lado y se le pierde la cara.
- **Dos tomas pegadas:** corte directo (entrada y salida 0) o se asoma el clip que va debajo.
- **Clip de fondo por puesto:** la búsqueda automática trae paisajes SIN el mob nombrado: escogerlos a mano desde el principio.
- **2D del formato lista:** `nucleo/mg_mc_mobs.py` (`puesto`, `onda`, `receta`, `traduce`).

## 12. ADAPTACIÓN A OTRO JUEGO: ELDEN RING (Runa Caída) — base común en `videos/_kit_atlas3d/mapas/er/` (16-dic-2026)
Videos previos con el kit (sus FORMAS no se repiten, §R58): `er_lugares_pisaste` (8 tomas, 4-dic) y `er_midra_atrocidades`
(5 tomas, 170 s = 13 %, 10-dic; antes del piso del 20 %). Mecanismo para copiar: `tomas.py` (F/E/W, `toma()` con paso a local,
CONTRATO DEL HUD) + `hud.py` (capa 2D con `mg_er`) de `er_midra_atrocidades/atlas/`; diorama con `er_lugares_pisaste/atlas/preparar_er.py`.

### 12.1 Material común (no depende del tema)
| Archivo | Qué es |
|---|---|
| `ti_mundo_8k.jpg` (8192×7745) | papel de las Tierras Intermedias = pantalla de la tecla M, pergaminos de región en inglés (se quedan; los nombres en español van en 2D) |
| `ti_rios_8k.jpg` | ríos subterráneos en el MISMO marco u,v que `ti_mundo_8k` |
| `sombras_8k.jpg` (6730×8192) | papel de la Tierra Sombría (DLC) |
| `lugares_ti.json` · `lugares_sombras.json` | u,v MEDIDOS (18 + Midra); cada lugar nuevo se mide sobre el mapa y se suma aquí con su fuente |
| `iconos/` (65) | íconos ORIGINALES del mapa (stormveil, raya_lucaria, site_of_grace, table_of_lost_grace…) para el marcador de cada punto (U8) |
| `estilo_er.json` | paleta de `mg_er`, `ambiente` por región (cielo, niebla, partículas), cámara y HUD |
Los JPG son enlaces duros a los de los videos previos (no ocupan disco de más). `_kit_atlas3d/mapas/` no se versiona.

### 12.2 La receta §8.16 traducida a Elden Ring
| # | Ingrediente | En Elden Ring |
|---|---|---|
| 1 | Entrada desde el mundo | la MESA DE LA GRACIA PERDIDA (Mesa Redonda): `escritorio` con velas y el papel TI sepia encima, zoom con desenfoque de PANTALLA; al DLC se entra por el capullo de Mohg (la mano que toca el capullo → `sombras_8k`) |
| 2 | Título de la zona | el letrero de «lugar descubierto» del juego: serif clara centrada con filete fino (Garamond de `mg_er`, GARA.TTF), mayúsculas y minúsculas, con placa (§R72) |
| 3 | Brota SOLO la zona | diorama de `preparar_er.py` (mar = b* bajo de Lab, costa en acantilado: las Tierras Intermedias salen del mar en paredes, que es su forma real); suavizar el `_alt` (cierre 31-41 px + σ 12-24) o sale un bosque de agujas; `paredK 1` roca gris |
| 4 | Vegetación densa | sin modelos del juego (12.3): el bosque procedural del diorama con el color del bioma (dorado en Altus, gris azul en Liurnia, rojo seco en Caelid), n 2500-3500, alto ≤ 1 |
| 5 | Edificio APOYADO | sin modelos del juego (12.3): `lamina` de pie con la CAPTURA real (o Flow «como captura», §R36) recortada con rembg, `nivel` en el suelo del diorama; el hito de escala heroica = el Árbol Áureo con `arbol_mundo` en oro (una vez por video) |
| 6 | Cámara | baja de `incl 40` a ras y mira ARRIBA (`incl −2…−5`, `y` = meseta + 3,5, fov 35) con `ambiente`; lo nombrado entero en el tercio de arriba |
| 7 | Atmósfera | `ambiente` de `estilo_er.json` por región (Caelid escarlata, Altus dorado, Liurnia niebla azul, Sombras gris violáceo); ceniza = `nieve` gris tam ≥ .24 |
| 8 | Efecto con CAPAS | gracia dorada, podredumbre escarlata, Llama Frenética, magia lunar o sangre: `mirada` con `nucleo` + `particulas` + `anillos` + `chispa` del color, humo local, `nova` + `polvo` en el golpe (cada efecto una vez por video) |
| 9 | Luz que toca el terreno | `luz` con `u, v, dy` del color del efecto (dist ≤ 6) |
| 10 | 2D en español | `hud.py` + `mg_er` (ficha de objeto del juego = la prueba; mensaje del suelo; «ENEMIGO ABATIDO») + `mg_atlas_ref` (`tarjeta_clip`, `medallon_lugar`, `fila_retratos`) — todo con placa |
| 11 | Vuelta SIN corte | la lámina/el hito se encoge (`zoom`) hasta el ícono ORIGINAL del mapa en su punto |
| 12 | Revisión | `--cuadros` en las palabras clave + hoja a 4 c/s ≤ 640 px; `chequeo.py --canal runa_caida` y `repetidos.py` en 0 ERROR |

### 12.3 Hueco conocido: NO hay modelos 3D de Elden Ring
El juego no está instalado en esta PC (`D:/SteamLibrary` = Skyrim SE, Oblivion, HL2; `C:/…/Steam` = Fallout NV), así que no hay
nada que extraer y `pedido_exports.py` (wow.export) no aplica. Ruta si el usuario la quiere: instalar Elden Ring + DLC (≈ 60 GB) →
UXM/WitchyBND para desempaquetar `.dcx`/`.flver` → Blender + importador FLVER → `.glb` a `_kit_atlas3d/modelos_er/` (mismo
contrato que `modelos_tes|fo`). Mientras tanto: láminas con captura real, íconos del mapa y el diorama del mapa pintado.

## 13. ADAPTACIÓN: NFL (Snap Theory, EN) — demo `videos/_atlas_nfl/`, 1.ª toma `nfl_philly_special` T1 (20-dic-2026; Gavilán)
(§12 ya es Elden Ring: la NFL va en §13.) Aquí no hay mapa de juego: el «mapa» es el CAMPO. Todo se dibuja en código (estadio,
jugadores, balón, holograma) porque el canal tiene PROHIBIDO el metraje, las fotos y los logos de la NFL: Content ID apaga el
doblaje automático a 20 idiomas.

### 13.0 Decisiones del canal
- Identidad holograma: **cian `#29d3ff` = ofensiva (O)**, **naranja `#ff7a1a` = defensa (X)**, sobre pasto nocturno; lema «Every play, rebuilt in 3D».
- Uniformes con colores reales del equipo, números y apellidos reales; **cascos lisos, sin alas, escudos ni logos** (el ala de PHI
  es una marca: se queda fuera aunque el guion la cite). Zonas de anotación con el color del equipo y SIN letras.
- Atlas ≥ 50 % del video (como Mapped in Blocks, excepción a §R64): la jugada recreada ES el video.

### 13.1 Piezas (código)
- **Gancho `E.modulos`** de `atlas.js` (≈ 10 líneas): lista de URLs de módulos ES. Cada uno exporta `registrar(api)` → `{tipo: fn}`
  y sus capas entran como cualquier otra. `api` trae THREE, GLTFLoader, scene/camera/renderer (getters), `anclasDef`, `actualizables`,
  helpers (`suave`, `rnd`, `clamp`…). Sirve para cualquier kit futuro sin tocar `atlas.js`. `chequeo.py` lee los tipos del
  `return {…}` de `registrar` (no revisa sus parámetros); `repetidos.py` trata las 3 capas NFL como gramática.
- **`nucleo/atlas3d/nfl/nfl.js`** = 3 capas: `estadio_nfl` (campo reglamentario en textura: franjas cada 5 yd, hash marks, números
  con flecha, postes, pilones; muro con LED; gradas en 3 niveles con público instanciado y flashes; techo con anillo de focos, halo,
  haces volumétricos y motas; FogExp2), `jugadores_nfl` (rig procedural, poses, recorridos, balón con estela, RELOJ) y `holo_nfl`
  (marca O/X, ruta que se dibuja, lectura, zona, arco del pase, onda, etiqueta con placa opaca, chispas).
- **`nucleo/atlas3d/nfl/nfl.py`** = `EQUIPOS`, `Toma(nombre, de, a)` con `.cam(t, x, z, y, dist, incl, giro, fov)` en YARDAS,
  `Toma.estadio(**kw)`, `jugador(id, eq, num, nombre, pos, ruta, poses, mira, **kw)`.
- Unidades: **1 = 1 yarda**; x = largo (yarda 50 en x 0, gol en ±50, fondo en ±60), z = ancho (bandas ±26,67); la ofensiva ataca +x,
  su derecha = +z. Giro de cámara: 0 = cámara en z+, 90 = en x+, 180 = en z−, 270 = en x−.
- **Jugador:** `ruta [[t, x, z], …]` (Hermite con tangente 0 en las paradas), `poses [[t, 'pose', {dur, mano, quieto}], …]`
  (erguido, stance3, centro, stance2, escopeta, manosRodillas, listo, bloquea, pitch, recibe, lanza, atrapa, celebra, apunta, corre;
  las piernas de carrera se mezclan solas según la velocidad), `mira [[t, grados | [x,z] | None]]`. Anclas `j_<id>` y `balon`.
- **Balón:** segmentos `{t0, t1, de, mano}` (en mano) o `{t0, t1, de, a, alto, espiral, manoDe, manoA}` (vuelo); une a las manos reales.
- **RELOJ** `[[t_escena, t_jugada], …]`: velocidad real, cámara lenta, rebobinado y congelado con la misma coreografía.

### 13.2 La receta §8.16 traducida a la NFL
1. Entrada: a ras de pasto desde la zona de anotación o la banda, desenfoque 3-4. 2. Lo que «brota» = la formación (marcas O/X
escalonadas). 3. Cámara a ras siguiendo el balón a velocidad real; 3/4 elevada (incl 25-35) para leer la jugada. 4. Atmósfera: noche,
neblina, haces, motas, flashes del público. 5. Efectos en capas: ruta que se dibuja + zona + arco del pase + chispas al atrapar.
6. 2D legible: etiqueta de placa opaca con NOMBRE y #/posición. 7. **Congelar en el instante clave y girar alrededor del
protagonista** (el gancho de cada jugada). 8. Vuelta sin corte: rebobinar con el RELOJ en vez de cortar.

### 13.3 Trampas
- `turno.py` NO acepta `--help`: lo encola como comando.
- El objetivo de la órbita al congelar es la posición del jugador EN EL INSTANTE CONGELADO (calcúlala de su `ruta`), no el punto de
  la atrapada: si no, la cámara rodea un hueco (T1 v1).
- Un círculo de `zona` grande cerca de la cámara se come el cuadro: r ≤ 2,5 yd y que quede detrás del protagonista.
- Halos de focos a escala 9 = manchas blancas: 4-5.

### 13.4 FICHAS en lugar de jugadores (20-dic-2026, el usuario: «sustituye a los jugadores por algún tipo de figura… y en un globito la foto del jugador real»)
- Por defecto `jugadores_nfl` pinta **fichas de pizarra** (`fichas: false` = muñeco/bronce, p. ej. la estatua br13). El muñeco procedural sigue
  como guía INVISIBLE (ruta, rumbo, poses, manos para el balón); la ficha cuelga de `J.raiz`: cuerpo de torno con el número delante y detrás,
  aros, cabeza con franja, DISCO del número arriba (mira a cámara en planos altos), aro de base con brillo del color holo, estela.
- Movimiento sin animar: inclinación por aceleración + rebote al frenar + agachado en stance (`resorte()` subamortiguado, w 15, ζ .32).
  `fichaAncho` (def. .8) adelgaza la fila de la línea para que se cuente.
- Colores `FICHA_COL` por equipo (cuerpo, aro, número); `PHI_COACH` → PHI por prefijo; `eq.gorra` = visera (entrenadores).
- Balón REAL siempre: snap, pitch y pase con parábola, espiral y estela; `anillosAtrapada` = anillo + destello al final de cada segmento con
  `a`, NUNCA en un balón que se cae (segmento `cae`); `patadasPasto` = pasto/tierra que salta en arranques y cortes.
- **Globo con FOTO** (`etiqueta` con `sub`): círculo grande (≈ .16 de la altura de pantalla) con la foto `c.fotos/<apellido>.jpg` (busca
  apellido, inicial+apellido, dos últimas palabras), aro del color del equipo, placa NOMBRE + #·POS debajo. Sin foto = su número en el círculo.
  `foto="clave"` fuerza la foto (títulos que no son el nombre, p. ej. estaturas); `foto="sinfoto"` = número (foto con logo).
  **Un globo con foto a la vez** (el último que nombra la voz); `junto=True` para compararlos lado a lado. Apaga el globo ANTES de un plano
  cerrado (se corta arriba). Fotos: Wikimedia, recortadas a la cara, **revisadas a mano por logos** (cascos, gorras): 4 de 19 traían logo.
- Pasto «hair» (`pastoCapas`: 20 conchas, hojas planas inclinadas con viento, color del mapa del campo) + briznas 3D; `luzYAire`: rayos desde
  el techo, polvo, flare; `E.bloom` (atlas.js, opt-in) = bloom suave. La laca de la ficha con `clearcoatRoughness` .2: con .06 el anillo de
  focos se refleja como puntitos brillantes en la cabeza.
- Trampa: un comentario `//` al final de una línea que cierra un bloque se come la `}` → «Unexpected end of input» en TODO render;
  `node --check` sobre `.js` no lo ve: comprueba con una copia `.mjs`.
- Candado de cuota: `snap_theory` = (100, 100) y piso 50 % en `cuota.py` (§C14), como Mapped in Blocks.

---

### 13.v3 KIT NFL v3 «ATARDECER» (21-dic-2026 · Tlacuache) — código `nucleo/atlas3d/nfl/nfl_v3.js`, ejemplo `videos/nfl_philly_special/atlas/escena_10s.py`
Todo es OPT-IN: sin estos interruptores una toma vieja sale igual. Muestra pendiente de que el usuario la vea antes de rehacer el video.

| Mejora | Cómo se enciende | Qué hace |
|---|---|---|
| Piezas-busto | `jugadores_nfl`: `pieza="busto", casco=".../casco_13688.glb"` | casco 3D real (CC0), hombreras y jersey con número PLANO delante y detrás, base con aro LED; el casco sigue al balón; el balón va al costado y no tapa el número |
| Atardecer | `estadio_nfl`: `dia=True, tarde=True` + `solColor`, `solK`, `cieloColor`, `rellenoK`, `entornoK` | cielo tras cristales, techo encendido, reflejos cálidos; sigue siendo DE DÍA |
| Obturador de cine | escena: `obturador=dict(n=16, angulo=.5, sol=.014)` (cualquier canal) | promedia n instantes por cuadro: desenfoque de movimiento real, bordes limpios y sombras que se abren |
| Pasto que reacciona | `estadio_nfl.pisoVivo=dict(x=[..], z=[..])` + `jugadores_nfl.ondas=[...]` | las hojas se doblan al pasar una pieza y la atrapada levanta una onda en el pasto |
| Letras en el pasto | `jugadores_nfl.pintura=[dict(texto, x, z, giro, alto, t0, t1)]` | el paso de la jugada se pinta sobre las hojas; `giro` = el de la cámara |
| Hilo del balón | `holo_nfl`: `dict(tipo="hilo", de=, a=)` (tiempos de JUGADA) + `estela=False` | dibuja el camino real del balón |
| Público vivo | `publico=dict(vivo=True, euforia=[[t, 0-1], …])` | brazos que se alzan y saltos, por oleadas |
| Cámara viva | `camaraViva=dict(mano, golpes=[[t, f]], alabeo=[[t, grados]])` | cámara en mano leve y golpe en la atrapada |
| Balón de la NFL | `balonNFL=True` | sin los aros blancos (son del balón universitario) y con costura curva |

Trampas: (1) **los reflejos del casco llovían como puntitos**: venían del BLOOM, no del desenfoque; `dofMip=True, topeBrillo=1.4` lo quita en ambos. (2) La niebla cálida a .002 ensucia todo: ≤ .0008. (3) Las letras del pasto van en el PRIMER plano o a un lado del jugador; detrás de él las tapa. (4) La luz pegada al balón mancha el hombro de verde: `balonNFL` la apaga. (5) `pisoVivo` se abre ANTES de crear el campo (lo hace `capaEstadio`): la capa del estadio va antes que la de jugadores.

### 13.v4 Lecciones de rehacer el video completo (22-dic-2026 · Tlacuache)
- **Dorsales y alineación = ACTA OFICIAL del partido (gamebook PDF de nfl.com), nunca de memoria:** 11 por bando y ningún número de alguien que no jugó. La misma acta dice el LADO del pase («short right»), la yarda final y quién derriba.
- **Lado equivocado → `espejo_z(T)`** (`videos/nfl_philly_special/atlas/tomas2.py`) voltea la jugada entera: piezas, balón, cámara, globos. La derecha de quien ataca a +x es +z; la de quien ataca a −x es −z.
- **Globos:** `sobre=` (altura de la punta sobre la cabeza; negativo la baja al casco) y `guia=` (0..1, de qué punto de la placa sale la línea). Con piezas amontonadas, sin esto la punta cae sobre el jugador de ATRÁS.
- **Encuadre y choques sin GPU:** `python nucleo/atlas3d/nfl/encuadre.py <toma.json> hoja.jpg t1 t2…` y `--choques` antes de formarse en la fila; 0 choques o no se piden cuadros.
- **Balón a la mano que da a cámara** (si no, el busto lo tapa) y el que derriba se frena para no taparlo al caer.
- **Entrenadores y árbitro:** busto con gorra y diadema (`cabezaGorra`), con nariz y mentón: sin ellos no se sabe hacia dónde miran.
- **Lecciones de la rehechura (23-dic):** el QB que retrocede lleva `mira` al campo, nunca `None` (sale de espaldas) · huddle = los once en rueda viendo a Foles (`br15`) · video hecho de tomas propias: el empuje `slideleft` SOLO entre planos distintos (`atlas/llenar_medios.py` escribe `atlas/continuos.json` → `FUNDIDO`), si no el plano se empuja contra sí mismo · toda toma que no cubra su frase entera se une con B-roll en el mismo clip.

## 14. ACTUALIZACIÓN AAA DEL KIT ATLAS 3D — RONDAS 1, 2 Y 3 (21-dic-2026 · `[Neon 21-dic-2026]`)
Mejoras opt-in (`calidad: "aaa"`; qué cambia y qué no para las tomas viejas: `atlas3d_capas.md` §12) en `nucleo/atlas3d/atlas.js` y `nucleo/mg_atlas.py`, validadas primero para **Crónicas de Warcraft** y diseñadas desde origen para reutilizarse en **Runa Caída (Elden Ring)**, **Crónicas de Tamriel** y **Radio Yermo**.
Escena de referencia del nuevo techo del kit (15 s, **8.4 / 10** en primera auditoría → pulido HUD ~9/10; curva medida `Base 4.5 → R1 6.6 → R2 7.6 → R3 Asedio 8.4`): `videos/wow_hardcore_reglas/atlas/asedio_crestagrana/escena.py` + `render_asedio.py`.

### 14.1 Regla de oro de color y postprocesado (el usuario, 21-dic-2026: «se ve muy rojo todo»)
- **Paleta sobria y natural de pergamino antiguo SIEMPRE:** prohibido empujar el mapa a naranja/rojo saturado.
- Configuración estándar AAA en la escena:
  - `calidad: "aaa"`, `tonemap: true`, `bloomUmbral: 0.76–0.78`, `bloomRadio: 14–16`, `bloom: 0.18–0.26`.
  - `ambientacion`: `tinte: [1.0, 1.0, 1.0]`, `sat: 0.92–0.93`, `contraste: 1.02–1.03`, `solTinte: 0.05–0.06`, `ao: 0.36–0.46`, `sol: 1.12–1.20`, `relleno: 0.58–0.72`, `tonemap: true`.
  - El `tonemap` de `atlas.js` aplica **compresión suave solo a altas luces (`> 0.78`)** para proteger velas/rayos/bloom sin alterar los tonos medios del pergamino.
  - En `ambientacion.rim`: luz de contorno direccional fría/neutra (`color: "#a4c8f5"` o `"#b8d0f2"`, `int: [[...]]` animable) que recorta monumentos, castillos y héroes sobre fondos oscuros.
  - La bruma de distancia (`uBru`) respeta el cielo infinito (`zc >= uL * .93`) para no apagar nunca la cúpula ni la luna.

### 14.2 Nuevo piso de ingredientes visuales del kit (Rondas 1 + 2 + 3)
Referencia completa de parámetros y valores por defecto en `docs/atlas3d_capas.md` §12.

| Capa / Función | Archivo | Qué aporta al kit | Uso en Warcraft / Elden Ring / Tamriel / Yermo |
|---|---|---|---|
| **Materialidad PBR cartográfica** (`calidad: "aaa"`) | `atlas.js` | Normal map procedural de fibra de pergamino en mapas/losas; canto de piedra esculpida + filete metálico de bronce envejecido (`bordeMetal`) + sombra de levitación de 3 capas en `capaLosa`; llama orgánica + halo exponencial en `capaVela` (`suave: true`). | Todos los canales con mesa/pergamino o losas elevadas. |
| **Escritorio de cartógrafo 4 bordes** (`capaEscritorio`) | `atlas.js` | Props PBR procedurales nuevos: `brujula`, `pergaminos`, `monedas`, `tachuela`, `botella` (vidrio translúcido verde oscuro) + `inclina` + `sombraDinamica: true` + `vis` (oculta mesa/props en vuelos rasantes para que nada asome sobre el cielo/luna). | Mesa de Azeroth, Mesa Redonda (ER), mesa de pergamino (Tamriel), escritorio técnico (Yermo). |
| **Cúpula 360° + horizonte + niebla baja** (`capaAmbiente`) | `atlas.js` | Cielo 3 bandas con `depthTest: true` (nunca pinta encima de los modelos), nubes fBm, luna con cráteres (`astro`), horizonte 360° en 2 capas (`horizonteSilueta`: `bosque` / `montana` / `yermo`) y niebla baja rodante circular sin bordes cuadrados (`nieblaBaja`). | Todo vuelo rasante o diorama nocturno/atardecer. |
| **Luces prácticas y modo espectral** (`capaModelo`) | `atlas.js` | `mancha: "auto"` (sombra de contacto ajustada al `Box3`), `luz: {color, intensidad, dist, dy, parpadeo, halo...}` en edificios/faroles/antorchas, `espectral: {color, borde, op, int}` (Fresnel compatible con `SkinnedMesh` animados) y `realce`/`realceK`. | Faroles, forjas, fantasmas Hardcore, espíritus de ceniza (ER), draugr/fantasmas (Tamriel), balizas/ghouls (Yermo). |
| **Tinta cartográfica + onda rúnica + almas** (`capaRegion`, `capaNova`, `capaAlmas`) | `atlas.js` | `region` con `estilo: "tinta"` (lavado orgánico + borde doble), `nova` con `estilo: "runa"` (doble anillo con marcas de brújula) y nueva `capaAlmas` (`tipo: "almas"`: haz vertical translúcido que se disipa + espiral de motas ascendentes). | Almas Hardcore (WoW), Sitios de Gracia (ER), portales/almas (Tamriel), radiación/balizas (Yermo). |
| **Agua cartográfica animada** (`capaAgua`, `tipo: "agua"`) | `atlas.js` | Rejilla subdividida con distancia exacta al perímetro del polígono: ondas fBm, cáusticas, reflejo especular solar y espuma orgánica en la orilla; `op ≈ 0.56–0.60` deja legibles las letras del mapa bajo el agua. | Lago Sempiterno / mares (WoW), Liurnia (ER), Lago Ilinalta / Mar de los Fantasmas (Tamriel), Lago Mead / ríos (Yermo). |
| **Bandadas de aves 3D** (`capaAves`, `tipo: "aves"`) | `atlas.js` | Aves/cuervos 3D con alas articuladas, alternancia determinista de aleteo/planeo e inclinación en curva orbitando torres, castillos o campos de batalla. | Cuervos de guerra (WoW/ER), halcones/cuervos (Tamriel), cazadores/buitres (Yermo). |
| **Proyectiles de asedio y tormenta arcana** (`capaRayos`, `tipo: "rayos"`) | `atlas.js` | `estilo: "proyectil"` (andanadas parabólicas incendiarias con estela continua de 26 sprites, luz móvil, chispas y destello al impactar) · `estilo: "arcano"` (rayos quebrados + círculo rúnico giratorio + orbe y luz parpadeante). | Balistas/magos (WoW), flechas de Radahn / Raya Lucaria (ER), magia/dragones (Tamriel), artillería/plasma (Yermo). |
| **Columnas de humo volumétrico** (`capaHumoColumna`, `tipo: "humo_columna"`) | `atlas.js` | Columnas de humo moldeadas con viento (`texturaNube` con máscara radial = cero bordes cuadrados), brillo cálido en la base y chispas ascendentes. | Incendios, Estepas Ardientes, volcanes (Monte Gelmir), aldeas atacadas, explosiones (Yermo). |
| **Velo de nubes sobre el mapa** (`capaNubesMapa`, `tipo: "nubes_mapa"`) | `atlas.js` | Capa atmosférica de nubes fBm traslúcidas deslizándose sobre las cordilleras 3D con fundido suave en bordes. | Vistas generales de continente o zona con relieve. |
| **HUD heráldico forjado sin colisiones** (`mg_atlas.py`) | `mg_atlas.py` | `placa()` forjada con degradado/bisel/remaches; `placa_dato()` y `marcador_tactico()` (Alianza/Horda/Arcano/Neutral) en **2 pasadas** (`solo="linea"` y luego `solo="placa"`) con pin de latón y `resolver_colisiones(cajas, fijas=...)`; `titulo_epico()` con barrido metálico (`sheen`) y `sello()` oscuro forjado. | Todos los canales (cambiando fuente/paleta por facción o juego). |

### 14.3 Trampas y reglas obligatorias aprendidas en las 3 rondas
1. **Modelos planos o anchos → SIEMPRE `ancho=`, NUNCA `alto=`:** escudos (`battlegladeshield*`), ataúdes/tapas (`coffin*`), esqueletos tendidos, huesos, botes, fogatas, empalizadas, rocas planas y edificios WMO se escalan con `ancho=`. Usar `alto=` en un escudo o tapa los agranda 20×.
2. **Ocultar escritorio Y velas en planos rasantes:** pasar el mismo array de visibilidad a `escritorio.vis` y a `vela.op` (`[[0, 1], [t_entra_ras, 0], [t_sale_ras, 1]]`); si solo se baja `vela.intensidad` a 0, el candelabro sigue asomando como silueta sobre el cielo.
3. **Ocultar flechas tácticas 3D durante close-ups:** `capaFlecha` brilla en vistas generales (apertura y cierre), pero en planos cerrados sobre héroes/puentes tapa la acción; desvanecer su `op` a `0` al bajar la cámara y devolverla al alejar.
4. **Cero bloques grises sin textura ni rocas cónicas:** evitar `big_keep.glb` (sale gris liso sin textura; armar fortalezas con edificios `redridge_*` 100 % texturizados) y evitar `redridgerock01..03.glb` / `volcanicventsmall01.glb` escalados por `ancho` (son agujas/conos; usar `elwynnrock1/2.glb` con `alto <= 0.8` y arbustos).
5. **Presupuesto de GLBs de NPCs:** cada NPC HD de `wx/npc/` pesa ~95–100 MB (trae ~400 animaciones). Mantener **≤ 4–5 héroes NPC por toma** (~400–500 MB totales) para que Chromium cargue en ~10 s sin OOM.
6. **Relieve esculpido real cuando `*_alt.png` viene de luminancia:** si el mapa de alturas automático deja el lago más alto que los cerros, generar un relieve geográfico limpio (lago hundido a `0.0`, mesetas planas en pueblos/fortalezas, cordilleras altas en los bordes) y colocar `capaAgua` justo dentro de la cuenca hundida (`dy ≈ 0.28–0.30`).
7. **2 pasadas obligatorias en HUD anclado:** dibujar primero todas las líneas guía (`solo="linea"`) y después todas las placas (`solo="placa"`), pasando a `resolver_colisiones(cajas, fijas=[...])` las cajas de los títulos superiores/inferiores (`fijas` son 4-tuplas `(x0, y0, x1, y1)`).
8. **Invocación de `turno.py` y `render.py`:** `turno.py --yo <video> "<comando entero entre comillas>"` (sin comillas cada palabra se ejecuta como comando separado y `"python"` solo abre un REPL colgado); `render.py` recibe `<destino>` posicional antes de `--cuadros` (no `--out`).
9. **Validar sintaxis ES module de `atlas.js`:** `node --check` no detecta declaraciones duplicadas en modo módulo; comprobar siempre con `node --input-type=module` o `new Function(...)` antes de renderizar.
10. **Flujo iterativo de calidad:** probar primero 6 cuadros clave con `--cuadros` (~35 s), corregir escala/encuadre/texturas, renderizar el MP4 completo, auditar con `atlas-visual-critic` sobre hoja 4×3 + 6 héroes HD + video `960×540`, y aplicar micro-pulido de HUD con `--solo-hud` antes de entregar.

## 15. ARENAS Y PELEAS: personajes, tiempo bala y línea de visión (21-dic-2026)
Toda jugada de arena o pelea por bandos se arma con `nucleo/atlas3d/capas_accion.js` + `nucleo/atlas3d/arenas.py` (posiciones en yardas, un modelo por clase, verde aliado / rojo rival). Campos y trampas: `atlas3d_capas.md` §14. Ejemplo: `videos/gaia_arenas_jugadas/atlas/prueba10/toma.py`.
**Kit completo (23-dic-2026):** las 16 arenas de Retail y las 13 clases con ropa y armas ya están en `arenas.py` (hoja: `videos/_kit_atlas3d/arenas/hoja_arenas.jpg`; detalle en `atlas3d_capas.md` §14.1-§14.3).
**Receta de la repetición explicada** (`videos/gaia_arenas_jugadas/atlas/tomas_v2.py`): el juego se congela → funde al 3D con la MISMA cámara, medio segundo quieta y sin marcas → sube a vista aérea y explica UNA cosa por frase → vuelve a la misma pose. En la ficha va la CLASE y no el apodo (salvo la protagonista), la vida es la que marca el juego en ese cuadro, y lo que no se sabe no se dibuja.
