# Kit Face 3D — reels del perfil personal de Edson (Ajolote, 21-dic-2026)
Sustituye al `reel.py` que se copiaba de video en video (tarjetas sobre fondo negro, media pantalla vacía, letreros encimados).
Un solo mundo 3D con luz, piso y fondo; la cámara VIAJA entre estaciones; el dato es un objeto que se mueve, no una tarjeta.

| Archivo de `nucleo/face3d/` | Qué hace |
|---|---|
| `face.js` | motor (brillo, tono, grano), cámara por claves, voz por palabras (`w`), letreros que se miden |
| `feria.js` | plató «Feria»: noche, rueda, puestos, `cartel` (saca/marca/apaga celdas), `gente`, `martillo`, `monedas`, `ruedo`, `teatro`, `mesa`, `boleto`, `hojaCal`, `cohetes`, `confeti` |
| `canon.js` + `canon/` | plató «Cañón» (2.ª jornada): Juchipila y la carretera a Zacatecas con relieve REAL; ver «Plató Cañón» abajo |
| `pro.js` | capa PRO opt-in (3.ª jornada): vecinos con cara y gestos, puestos llenos, mano, monedas de metal; ver «Capa PRO» |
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

## Capa PRO (Ajolote, 3.ª jornada, 22-dic-2026) — usarla en TODO reel nuevo
Los reels viejos no cambian (comprobado: 5 cuadros con diferencia 0). Se prende en `montar({ …, PR, … })`:
```js
P = PR.mejora(P);                       // gente, feria y monedas mejoradas, mismos argumentos
mo.pro(esc, { ao: .9, foco: 3.4 });     // sombra de contacto, fondo desenfocado, reflejos del metal
ui.cam = cam; ui.vigila('NOMBRE', objeto3D, { tema: true });   // candados
return { dur, cuadro, sfx, mira, estela: 20 };                 // barrido de cámara en los viajes
```
- **Actuar:** cada persona acepta `cara` (neutro, feliz, susto, duda, triste, enojo, picaro), `gesto` (cabeza, hombros, carga, trompeta, senala) con `g` 0-1, `mira`, `alza`, `paso`. El protagonista lleva ropa fija (`ropa, paliacate, bigote, som, piel`) y tiene UNA acción propia por escena; no el mismo gesto dos veces seguidas.
- **Feria:** `sin: [[x0,x1]]` = tramo sin puestos ni gente; `sinGente` = puestos sí, paseantes no (donde un señalamiento o una pieza se confundiría con ellos).
- **Piezas:** `PR.redonda` (caja con filo que atrapa luz), `PR.mano()` (punta en x −.42, y .21).
- **Títulos:** `entra: 'letras'` solo en remates, y arranca 0.15-0.2 s antes de la palabra.
- **Candados nuevos de `--revisa`:** «letrero X tapa Y» (Y = rótulo o cara vigilada; `tapa: false` si es solo tema) y «plano vacío» (> 0.55 s sin ningún `tema` en cuadro). En `seco.mjs` las siluetas son de mentiras: ahí «plano vacío» puede ser falso, el bueno es `render.py --revisa`.
- **Errores ya vistos:** el golpe de cámara dentro del barrido duplicaba el remate (por eso `F.OBT`); letrero 2D sobre la foto del grupo → colgarlo en 3D; papel picado saturado detrás del título; instrumentos flotando sin músico.

## MAQUETA de Juchipila (29-dic-2026, pedido de Edson: «un mapa más rico, más detallado, mejor diseñado, para que lo dejemos como estándar en el kit») — usarla en todo reel nuevo del pueblo
- **Qué es:** `nucleo/face3d/maqueta.js` + `hitos.js` + `canon/valle.json` y `canon/detalles.json`. Relieve, calles, río y manzanas reales; parroquias, capilla, presidencia, mercado, plaza y jardín del kiosco; ~5000 casas con herrería, tinaco, bardas y patio; postes con cables, carros, árboles; base de madera con placa. 1 unidad = 1 m, x = oriente, z = −norte.
- **Uso:** `const MQ = await import('/nucleo/face3d/maqueta.js'), M = await MQ.maqueta(esc, mo, {centro:[-150,170], medio:330, cerca:[x,y,70]})`; en cada cuadro `M.hora(18.4)`, `M.bloque(true)` = maqueta cortada sobre su base / `false` = valle completo, `M.mueve(t, foco, radio)`. Cámara `near 1`, `far 9000`. `cerca` = zona con piso pintado fino: obligatoria para planos a ras de calle.
- **Revelado:** `mo.pro(esc, {ao:.9, radio, foco, rango, frente, entorno:false})` con `sujeto()`; de lejos `radio` 2-3, a ras de calle .8; `vi` .3, `br` .45. Los seis planos de muestra con sus números: `videos/jch_drenaje/codigo/prueba.js`.
- **Horas que lucen:** 8.6 (mañana), 16.8 (calle), 18.6 (atardecer, la mejor), 20.6 (noche con focos).
- **Sin gastar tarjeta:** `node nucleo/face3d/seco.mjs <v> <módulo>` ya sabe armar la maqueta (~4 s).
- **Honestidad:** casas, carros, postes, bardas y árboles son de maqueta, no la casa de nadie: decirlo en `ui.fuente`. Opción `relleno:false` = solo las manzanas de origen.
- **Errores ya pagados:** cielo con esfera más allá de `far` = hoyo negro (ahora va pegado al fondo) · casas sueltas con árboles = parece potrero, el pueblo va de fachadas pegadas · chorros de intemperie en azoteas = parece lámina.
