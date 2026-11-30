# Estilo MG «documental de negocios» (`nucleo/mg_docu.py`) — kit de Mil por Minuto

Creado el 30-nov-2026 a partir del documental de CNBC sobre Monster (W8zB-YLW1Fg, visto en `mpm_monster` min 2:40).
Se toma el ACABADO; la identidad es la del canal:
- fondo azul hondo con viñeta y retícula de plano casi invisible;
- todo entra con rebote suave, con sombra suave debajo y brillo en los acentos;
- naranja de seguridad + amarillo, cian para líneas y conectores, letra Bahnschrift;
- logo del canal arriba a la derecha y rótulo de fuente abajo a la izquierda.

El usuario vio las 34 pruebas y le gustaron todas (30-nov-2026). Desde entonces rige la **REGLA DE ORO R48**: en cada video,
**≥ 3 animaciones nuevas** que no estén en este catálogo. Se programan como función reutilizable y se añaden aquí.

## Cómo se usa
```python
import mg_docu as D
L = D.Lienzo()                          # lienzo 2× (antialias) + capa de brillo
L.texto(960, 540, "HOLA", 80, D.BLANCO, g=True)
frame = D.componer(L, t, zoom=1.03, cx=.5, cy=.5, fuente_txt="…", encima=capa_fija)   # → bytes RGB 1920×1080
```
- Cada escena es una función `esc(L, t) -> dict(zoom, cx, cy, fuente_txt, encima)`.
  - `encima` es una capa fija que la cámara no mueve (títulos, tableros, contador): se arma con un `Lienzo` aparte y `hud()`.
- Render de prueba: `canales/arte/mil_por_minuto/prueba_docu/comun.py` (`Kit`) en paralelo → xfade → audio con `mezclar_audio`.
  - Hoja de cuadros: `python demoN.py hoja [n,m]`.
- **Ojo con la transparencia:** ImageDraw REEMPLAZA los píxeles, no mezcla. Un relleno con `a < 255` encima de algo opaco abre
  un hueco hasta el fondo.
  - Para un tono suave sobre algo opaco: color mezclado (`D.mezcla`) con `a=255`.
  - O bien oscurecer la imagen antes de pegarla.

## Piezas del motor (`mg_docu.py`)
- **Dibujo** (`Lienzo`): `linea`, `discontinua`, `circulo`, `arco`, `rect`, `poli`, `texto` (con `track` y brillo `g`), `pastilla`,
  `pegar` (contain / cover, giro, reflejo).
- **Animación:** `palabras` (título palabra por palabra), `kicker` (rótulo de sección), `liquido` (transición de líquido naranja).
- **Íconos y curvas:** `icono` (fábrica/camión/tienda), `bezier`, `cuadratica`, `catmull`, `parcial` (trazo que se dibuja), `punto_en`.
- **Mapas:**
  - `puntos_mundo` (mundo de puntos), `puntos_latlon` + `orto` (globo ortográfico), `gran_circulo`;
  - `estados_mx`, `Proy` (lat/lon → px), `relieve_mx_rgba` / `pegar_relieve` (relieve real de México sombreado en azules).
- **Formas que se transforman:** `remuestrear`, `transformar`, `rect_redondo`, `circulo_pts`.
- **Línea de producción:**
  - `maquina` (carcasa de acero con franja de seguridad y foco), `banda` (banda que corre con rodillos);
  - `chispas`, `brazo` (robot de 2 tramos), `burbujas`, `contador_piezas` (contador de la firma del canal).

## Catálogo (34 animaciones; código en `canales/arte/mil_por_minuto/prueba_docu/`)
| N.º | Animación | Archivo · función |
|---|---|---|
| 01 | Gráfica de línea que se reescala sola | `demo.py` · `esc_linea` |
| 02 | Logos que se tachan + transición de líquido | `demo.py` · `esc_tachados` |
| 03 | Fotos de archivo sobre un riel, años que se escriben | `demo.py` · `esc_archivo` |
| 04 | Latas que cambian de dueño | `demo.py` · `esc_intercambio` |
| 05 | Red de conectores que se dibujan, paquetes que viajan | `demo.py` · `esc_red` |
| 06 | Mapa de puntos con rutas desde las plantas | `demo.py` · `esc_mapa` |
| 07 | Dona con rótulos en codo | `demo.py` · `esc_dona` |
| 08 | Tabla que se arma, fila destacada | `demo.py` · `esc_tabla` |
| 09 | Globo que gira + rutas de gran círculo | `demo2.py` · `esc_globo` |
| 10 | Del mundo a México + estados por color (coroplético) | `demo2.py` · `esc_mexico` |
| 11 | Ruta en camión sobre el relieve, cámara que lo sigue, odómetro | `demo2.py` · `esc_ruta` |
| 12 | Burbujas en el mapa + conectores a un top 3 + lupa | `demo2.py` · `esc_burbujas` |
| 13 | Carrera de barras (se rebasan, eje que se reescala) | `demo2.py` · `esc_carrera` |
| 14 | Pictograma de 100 latas | `demo2.py` · `esc_waffle` |
| 15 | Cascada de costos + contador mecánico de rodillos | `demo2.py` · `esc_cascada` |
| 16 | Documento con acercamiento y marcatextos | `demo2.py` · `esc_documento` |
| 17 | VS en pantalla dividida (sacudida, barras desde el centro) | `demo3.py` · `esc_vs` |
| 18 | Cortina antes / ahora que se arrastra | `demo3.py` · `esc_cortina` |
| 19 | Foto en capas 2.5D (fondo, tarjeta, producto a distinta velocidad) | `demo3.py` · `esc_capas` |
| 20 | Línea de tiempo que corre con tarjetas arriba/abajo | `demo3.py` · `esc_tiempo` |
| 21 | Formas que se transforman (lata → dinero → camión → tienda → ganancia) | `demo3.py` · `esc_morph` |
| 22 | Tipografía cinética (palabras que golpean, cifra que cuenta, letras que caen) | `demo3.py` · `esc_cinetica` |
| 23 | Anillos de progreso (con vuelta extra en rojo si pasa del 100 %) | `demo3.py` · `esc_anillos` |
| 24 | Terminal de bolsa (velas, volumen, precio vivo, cinta de cotizaciones) | `demo3.py` · `esc_bolsa` |
| 25 | Plano de la planta desde arriba (latas corriendo, llenadora girando) | `demo3.py` · `esc_plano` |
| 26 | Mapa de flujos (cientos de envíos a la vez) | `demo3.py` · `esc_flujos` |
| 27 | Línea: latas de aluminio (bobina → copa → estirado → impresión → cuello) | `demo4.py` · `esc_latas` |
| 28 | Línea: botella PET (horno → soplado que infla → llenado → tapa) | `demo4.py` · `esc_pet` |
| 29 | Línea: lápices vista desde arriba (minas → pegado → corte → pintura) | `demo4.py` · `esc_lapiz` |
| 30 | Línea: galletas (laminado → corte → horno túnel → chocolate) | `demo4.py` · `esc_galletas` |
| 31 | Línea: papas fritas (lavado → pelado → rebanado → frito → sazón → bolsa) | `demo4.py` · `esc_papas` |
| 32 | Línea: tornillos (alambre → cabeza en frío → rosca) | `demo4.py` · `esc_tornillos` |
| 33 | Línea: autos (robots que sueldan → pintura → ruedas) | `demo4.py` · `esc_autos` |
| 34 | Línea: papel higiénico (rollo madre → gofrado → tronco → sierra → paquete) | `demo4.py` · `esc_papel` |

| 35 | Ticket de compra que se imprime renglón por renglón, total con pastilla | `mg_docu.py` · `ticket` (mpm_nescafe) |
| 36 | Balanza de platillos que se inclina entre dos cifras | `mg_docu.py` · `balanza` (mpm_nescafe) |
| 37 | Embudo de merma (cada franja = etapa, cifra que baja, polvo que cae) | `mg_docu.py` · `embudo` (mpm_nescafe) |

Adaptador al motor secuencia (30-nov-2026): `D.fx(esc)` con `esc(L, t, marcas)` → `fn(dt, dur, marcas)` BGRA a cuadro entero,
para `dict(tipo="pantalla", fn=D.fx(...), de=…, a=…)` en `efectos.py`.

Videos de muestra: `demo_mg_docu.mp4` (01-08), `demo2_mg_mapas.mp4` (09-16), `demo3_mg_ideas.mp4` (17-26),
`demo4_mg_lineas.mp4` (27-34).

## Cómo llevar una prueba a un video
1. Copiar la función de la escena al `efectos.py` del video, o mejor, convertirla en función del kit con sus datos como
   parámetros.
2. Poner datos REALES con su fuente: las pruebas usan datos de ejemplo.
3. El rótulo `fuente_txt` dice de dónde sale cada cifra.
4. Revisar en `FAB_FX_FINAL=1 fab.py <v> fx hoja` (regla de oro 8).
5. Sobre escenas 3D no va nada (fórmula de Mil por Minuto, 25-nov). Estas animaciones van en su propio plano.

6. **Mezclar con clips reales de YouTube** (R48, 30-nov): la animación va entre clips, no en su lugar; no más de ~20 s seguidos
   de MG. Reciclar poco: si una prueba ya salió en uno de los 2 videos anteriores del canal, cambiarle dato, acomodo o color.

## Banco de ideas (para cumplir R48 en los próximos videos)
- Mapa de calor sobre el plano de una máquina: dónde se calienta, dónde se gasta.
- Explosión de piezas de un producto (despiece) que se vuelve a armar.
- Báscula o balanza que se inclina entre dos cifras.
- Reloj o cronómetro que corre mientras sale una pieza («cada 0.03 s»).
- Embudo de ventas o de merma: cuánto entra y cuánto sale.
- Ticket de compra que se imprime renglón por renglón.
- Árbol genealógico de marcas o dueños, con ramas que se dibujan.
- Comparación de tamaño (el producto junto a objetos conocidos, escala que se aleja).
- Calendario que se llena (días de producción, temporadas).
- Diagrama de Sankey (de dónde viene y a dónde va el dinero o la materia).
- Pantalla de control SCADA de la planta con indicadores que cambian.
- Vista en corte de una máquina (la carcasa se abre y se ve el mecanismo).

## Tema LoL — Crónicas de ligoleyen, documental POLÉMICO (`nucleo/mg_docu_lol.py`, 30-nov-2026)
Al importar `mg_docu_lol`, `mg_docu` queda con el fondo y la insignia de LoL; todo lo demás del motor se usa igual.
- Fondo azul noche con retícula HEXAGONAL; oro de LoL / oro claro, cian hextech, ROJO = acusación; títulos en Bahnschrift
  «Bold Condensed» (`COND`); insignia hexagonal «CL».
- Piezas propias: `marco` (esquinas cortadas + rombos), `kicker` (rombo que gira), `golpe`, `sello` (¿CULPABLE?, con tinta
  gastada), `Clip` (VOD o video de YouTube dentro de la animación, con pausa), `tratar` (grado de color del clip),
  `pantalla_clip` (el clip recortado con el marco hextech).
- Prueba: `canales/arte/cronicas_lol/prueba_docu/demo_lol.py` → `demo_lol_docu.mp4` (datos DE EJEMPLO):

| N.º | Animación | Función |
|---|---|---|
| L01 | Apertura en frío sobre el VOD (escaneo rojo, título que golpea, pregunta que se escribe) | `esc_apertura` |
| L02 | Expediente del jugador: polaroid con clip, campos a máquina, sello ¿CULPABLE? | `esc_expediente` |
| L03 | VOD en marco: pausa con destello, círculo rojo y flecha «AQUÍ EMPIEZA TODO», cámara que se acerca | `esc_vod` |
| L04 | Balanza de la culpa: cada argumento cae a su platillo y la balanza se inclina con resorte | `esc_balanza` |
| L05 | Muro de comentarios con chinchetas + lupa y subrayado | `esc_muro` |
| L06 | Cara a cara de junglas (colores de lado azul/rojo, hexágono VS) | `esc_vs` |
| L07 | Tipografía cinética con glitch RGB y tachón «Y 1 SOLO CULPABLE» → «¿DE VERDAD?» | `esc_cinetica` |
| L08 | Veredicto: aguja que duda entre INOCENTE y CULPABLE + VOD al lado → «TÚ DECIDES» | `esc_veredicto` |
