# Kit Face 3D — reels del perfil personal de Edson (Ajolote, 21-dic-2026)
Sustituye al `reel.py` que se copiaba de video en video (tarjetas sobre fondo negro, media pantalla vacía, letreros encimados).
Un solo mundo 3D con luz, piso y fondo; la cámara VIAJA entre estaciones; el dato es un objeto que se mueve, no una tarjeta.

| Archivo de `nucleo/face3d/` | Qué hace |
|---|---|
| `face.js` | motor (brillo, tono, grano), cámara por claves, voz por palabras (`w`), letreros que se miden |
| `feria.js` | plató «Feria»: noche, rueda, puestos, `cartel` (saca/marca/apaga celdas), `gente`, `martillo`, `monedas`, `ruedo`, `teatro`, `mesa`, `boleto`, `hojaCal`, `cohetes`, `confeti` |
| `canon.js` + `canon/` | plató «Cañón» (2.ª jornada): Juchipila y la carretera a Zacatecas con relieve REAL; ver «Plató Cañón» abajo |
| `seco.mjs` | `node … <v>`: ensayo SIN GPU, dice qué palabra o pieza truena. Siempre antes de formarse en la fila |
| `render.py` | `--cuadros t…` (hoja) · `--revisa` (candado de letreros + `codigo/sfx.json`) · sin nada = mudo |
| `tiempos.py` · `mezcla.py` | línea de tiempo desde la voz; mezcla con los SFX que declaró el reel (`--final` = MASTER) |

**Receta:** `videos/<v>/codigo/reel.js` exporta `montar({F,P,esc,cam,ui,base,mo,voz})` → `{dur, cuadro(t), sfx}`. Todo depende de `t` y de
`voz.w('frase_0','palabra')`; nada de segundos a mano. Ejemplo: `videos/jch_feria_2027/`.

**Reglas**
1. Zona segura de Reels: x 44-1036, y 185-1600; a la derecha, abajo de y 1060, van los botones. `--revisa` = 0 fallos o no se renderiza.
2. Máximo dos letreros grandes a la vez; la fuente del dato siempre con `ui.fuente`, legible.
3. Una cantidad se CUENTA con objetos iguales (1 moneda = X), y X se dice en pantalla o se deduce de la fuente.
4. Persona real = su foto o su recorte del cartel, sin animarle la cara ni ponerla a hacer algo que no hizo.
5. El plató es genérico: nunca se presenta como un lugar real. Otro tema = otro plató (módulo nuevo junto a `feria.js`), no este repintado.
6. **La cifra entra CON su objeto y se queda** (crítico a ciegas, 21-dic): torre sin número = adorno. Título del tema desde que llega la
   cámara; el nombre de la persona no se va mientras se hable de ella.
7. Nada importante sobre una cara: `--revisa` mide letreros contra letreros, NO contra caras; eso se mira en la hoja (`--cada 2.5`).
8. Suelo útil: el objeto principal termina arriba de y 1480 (debajo van la fuente y el texto de Facebook).
9. El dato fuerte va GRANDE (título, no placa) y entra con su palabra. Lo que dura < 2.5 s se revisa con `--palabra frase:prefijo`.

## Plató «Cañón» (Ajolote, 2.ª jornada, 21-dic-2026)
Para noticias del cañón, carreteras, gobierno y pueblo. En `montar` llega como `CA`. Datos horneados una vez con `canon_datos.py` (no repetir).
- **Mundos:** `await CA.mundo(esc,'canon')` = Zacatecas–Juchipila (1 unidad = 1 km, relieve ×5) · `'juchi'` = 5 km de Juchipila (1 unidad = 50 m) con `CA.traza(M)` = calles, río y campo reales de OSM. Cada cuadro: `M.mueve(t, foco, radio)`. Poner `cam.far=700` y `fin.vi=.28`, `fin.br=.5` (de día).
- **Piezas:** `carretera` (`at(u)` da punto y rumbo) · `monte` · `pueblo` · `casas` · `iglesia` · `letrero` · `camioneta` · `helicoptero` · `polvo` · `punteada` · `espectacular` (boletín oficial; `viento` lo sacude) · `sello` · `postal` · `bache`.
- **Piezas de «Ya tenemos dos»:** `explanada` (piso plano sobre el relieve) · `precio` (letrero que se voltea) · `mono` (moño de regalo) · `bicicleta` · `piramide` · `escalera` (lugares 1-n) · `vuelo` (cámara por claves con arco). Ejemplo completo: `videos/jch_dos_helicopteros/codigo/reel.js`.
- **Rotor bajo el remate:** el SFX `rotor` a −22 dB tapaba «por arriba»; a −27 dB y entrando antes de la frase sí se entiende.
- **La burla la hace la escena, no el letrero:** el helicóptero pasa encima del anuncio que presume la carretera; la vista «preciosa» se vuelve postal.
- **Honestidad:** casas, iglesias y árboles son de maqueta: decirlo en `ui.fuente`. Fuera del recorte el relieve es espejo (relleno): nunca como tema. `bache` SOLO con foto o fuente de esos baches.
- **Encuadre sin gastar GPU:** el módulo devuelve `mira()` y `node nucleo/face3d/seco.mjs <v> [módulo] --mira t1 t2…` dice en qué píxel cae cada pieza. Los letreros que miran a la cámara se mueven DESPUÉS de fijar la cámara.
- Ejemplos: `videos/_kit_atlas3d/ajolote/2026-12-21_face2/codigo/{canon,llegada}.js`.
