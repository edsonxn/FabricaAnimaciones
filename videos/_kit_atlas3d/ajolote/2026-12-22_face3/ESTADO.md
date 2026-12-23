# Ajolote · 3.ª jornada del kit Face 3D (22-dic-2026) · pedida por Edson: «tiene muchos fallos… 1 o 2 rondas»
Caja al empezar: semana 4 % · tokens de salida de la sesión 565,381.
## Fallos que se ven (reel `jch_feria_tres_dias`, 2.ª versión muda = `antes/antes_mudo.mp4`)
1. Muñecos sin cara, sin manos ni piernas: no actúan, no venden el chiste.
2. Puestos = cajas lisas vacías; cielo pelón; entre estación y estación hay cuadros sin nada (10.6, 22.6, 28.6, 58.6, 72.1, 85.6 s).
3. Luz plana: nada pesa sobre el piso, el oro no brilla, todo está igual de enfocado.
4. Viajes de cámara sin barrido: brincan.
5. El candado no veía que un letrero tapara un rótulo 3D (AYUNTAMIENTO) ni un plano vacío.
6. Todos los títulos entran igual.
## Ronda 1 (`nucleo/face3d/pro.js` + opt-in en `face.js`, `escena.html`, `seco.mjs`)
- [x] `vecinos` (cara con 7 gestos, parpadeo, codos, botas, sombrero), `mano`, `monedasPro`, `redonda`, `feriaPro` (puestos con mercancía y vendedor, paseantes, cerros y pueblo, guirnaldas, ruedas)
- [x] `mo.pro` (sombra de contacto, fondo desenfocado, reflejos) · `estela` (barrido) · título `entra:'letras'` · candados `ui.vigila`
- [x] Compatibilidad: 5 cuadros de `jch_dos_helicopteros` y `jch_feria_2027`, diferencia 0. Hojas `previews/r1/`.
- [x] Crítico a ciegas (Opus, sin saber cuál era): gana la NUEVA «con claridad»; 15 fallos.
## Ronda 2
- [x] Barrido continuo (copias según pixeles + desenfoque chico), golpe de cámara sin copias (`F.OBT`), letras más rápidas, papel picado más oscuro, gestos nuevos (`cabeza`, `hombros`, `carga`, `trompeta`, `senala`), uña, `sinGente`
- [x] Reel: banda que toca, dedo que toca a uno, ZONA VIP colgada de la cadena, protagonista en monedas, calle (con baches) y cierre, tarjetas que se voltean, polilla visible
- [x] Hojas `previews/r2/` vistas, `--revisa` 0 fallos; retoques: dedo, raya del bache, fuente del presupuesto
- [x] 2.º crítico a ciegas (A = ronda 2, B = ronda 1): gana la ronda 2; corregido: «todos los demás» ya no pisa ZONA VIP, lupa y personaje dentro de cuadro, regla más fina. Pendiente para otra jornada: fuentes más grandes, bota señalada más clara
- [x] `cierre.py`: compatibilidad diferencia 0 en 5 cuadros con los cambios de la ronda 2 · MASTER del reel · `antes_despues.jpg`
- Recibo: ≈ 95 700 tokens de salida; semana 4 → 6 % (otras sesiones trabajando)
## Idea radical
**La lotería del gritón:** todo el reel es una partida de lotería. Cada dato es una carta que se canta («¡La convocatoria!», «¡El dedo!», «¡La calle!»), cae en la tabla del que mira y se anima dentro de la carta; al final la tabla queda llena y nadie gana, o falta la carta que el gobierno nunca publicó. Cuenta lo que hoy el kit no puede: datos sueltos sin hilo entre sí, con un remate que se ve venir. Reutiliza muñecos, `ui` y el plató «Feria»; se programan carta, tabla y grano de maíz. Riesgo: parecerse al juego comercial (dibujos propios, sin copiar las cartas de Don Clemente) y que el gritón se coma la voz. No choca con ninguna regla.
