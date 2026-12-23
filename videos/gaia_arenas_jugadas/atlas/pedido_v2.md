# Pedido a Gavilán · gaia_arenas_jugadas V2 (22-dic-2026)

Video horizontal 1920×1080, 30 fps. A Edson le gustó la prueba `atlas/prueba10/` (`salida/prueba_arena_10s.mp4`): **ese es el nivel y el estilo**
(personajes animados por clase, fichas con ícono y vida, silueta tras muros, tiempo bala, luces del escenario, línea de visión, impactos, cámara viva).

## Lo que pidió Edson (manda sobre todo)
- Modelos 3D por clase como referencia; ícono de CLASE en la ficha. **VERDE = nosotros, ROJO = rivales** (la v1 usó turquesa).
- La arena real, llena: sus objetos, luces y sombras.
- Kit de arenas completo y reutilizable para los próximos videos.
- Que un espectador que nunca jugó entienda: pocas cosas a la vez, etiquetas grandes, flechas, pausas.
- Repetición = el gameplay se congela, se CONVIERTE al 3D con la MISMA cámara, la cámara vuela a vista aérea, explica, y regresa a la MISMA pose. La conversión la hace el montaje; la toma empieza y termina en la pose del juego.

## Parte A · 4 tomas (primero esto; el video las espera)
Poses, posiciones y datos ya medidos: `atlas/render/R1.json`, `R2.json`, `R3.json` y `atlas/tomas.py` (v1, con íconos). Se conserva la pose; se rehace con personajes de `nucleo/atlas3d/arenas.py` + `capas_accion.js`.
Salida: `atlas/render/v2/{T0,R1,R2,R3}.mp4`, 1920×1080 o más, 30 fps, + `.anclas.json`. Duraciones exactas: `atlas/duraciones_v2.json` (lo escribe el hilo cuando esté la voz; si aún no está, dirige con los segundos de abajo).
El montaje recorta el cuadro a x 57-1811, y 0-987 (quita barras negras y botones): nada importante fuera de ahí.

### CORRECCIONES a los datos de la v1 (comprobadas hoy en los marcos de arena; ESTO manda sobre los .json)
- **R2: los bandos estaban AL REVÉS.** B ronda 2: ALIADOS = Gaia, Jwsinglemalt, Kåpucchi. RIVALES = Hagarth, Peanutmage, Vibrationz.
- **R3: Vibrationz NO estaba controlado** en 212.5. El «borde rojo» es el rastreador de DR, no un control. Estaba libre, con la vida llena, y acababa de lanzarle Maleficio a Gaia. Nada de jaula de control sobre él.
- **R1: Chonn SÍ tenía su trinket disponible.** Nada de «sin trinket».

| Toma | Seg. | Dónde | Voz | Qué se ve |
|---|---|---|---|---|
| T0 «quién es quién» | ~15 | Ruinas de Lordaeron, equipos reales de C ronda 5 | «Tres contra tres. En verde, mi equipo. En rojo, los que me quieren matar.» / «Cada equipo lleva dos que pegan y uno que cura. En el mío, la que cura soy yo.» / «Y la regla de oro es: apaga a quien cura, y los demás se caen solos. Adivina a quién le pegan todos.» | Es la carta de presentación del 3D: vuelo de entrada a la arena, los dos equipos formados frente a frente, fichas con ÍCONO + rol (PEGA / CURA); énfasis en las sanadoras; al final los tres rivales voltean hacia Gaia con flechas rojas. Aliados: Gaia (sacerdotisa Disciplina), Fatemonk (monje), Pheenrix (brujo). Rivales: Blowëd (guerrera Furia, orca), Ïtachï (monje, CURA), Chonn (monje pandaren). No es una jugada real: solo presentación, sin ganar ni perder vida |
| R3 (B 212.5, coliseo) | ~11 | pose de `R3.json` | «Desde arriba. Su guerrero está aquí, en medio, con mi paladín y mi maga encima. Su chamán, el que cura, está a diecisiete metros. Y su gran idea fue… volverme rana.» | Gaia es una RANA (modelo de rana, verde). Flecha/anillo al guerrero; luego Hagarth y Peanutmage le pegan; luego regla de 17 m chamán→guerrero; al final el hechizo del chamán va hacia la rana. Vida real de Jw: 609 mil de 1175 (52 %) |
| R2 (B 439.0, coliseo) | ~10 | pose de `R2.json` | «Desde arriba se ve clarito: está a dieciséis metros, y el pilar no me tapa nada. Lo tengo enfrente. El problema… fui yo.» | Línea de visión verde LIMPIA Gaia→Jw con «16 m»; el pilar lejos, señalado; al final un «?» o foco sobre Gaia. Jw 26 % y bajando, con Hagarth (rival) encima; Peanutmage (rival) en Bloque de hielo |
| R1 (C 494.2, Lordaeron) | ~10 | pose de `R1.json` | «Desde arriba: yo, en el aire, disparando. El monje, allá abajo, con mi compañero encima. ¿Y su sanador? Ni en la foto.» | Gaia flota con alas/luz y dispara rayos a Chonn; Fatemonk le pega; Blowëd al lado. Ïtachï NO se coloca (no se sabe dónde estaba): letrero «SANADOR: FUERA DE CUADRO» o similar. Chonn 656 de 1102 mil (60 %) |

Regla de honestidad: solo se afirma lo de los .json + estas correcciones; posición desconocida = no se dibuja.
Razas reales para elegir modelo si hay: Jw tauren, Hagarth humano, Peanutmage elfa de sangre, Kåpucchi druida en forma felina, Vibrationz enana, Chonn pandaren, Blowëd orca, Fatemonk humano, Pheenrix orco, Ïtachï elfa de la noche. Si no hay, el modelo de su clase.

## Parte B · Kit de arenas y clases (en paralelo con la GPU ocupada, o después)
- Exportar de Retail (instalación `E:\wow\World of Warcraft`, 12.1.5): modelo de **cazador de demonios** y **evocador**, y mejores modelos para **cazador (con arco), chamán, brujo y monje** (hoy provisionales).
- Exportar TODAS las arenas de Retail (lista desde `Map.db2`, instanceType = arena), con objetos y luces → GLB en `videos/_kit_atlas3d/wx/mundo/`, y sumarlas a `Arena` en `nucleo/atlas3d/arenas.py` con una hoja de miniaturas `videos/_kit_atlas3d/arenas/hoja_arenas.jpg`.
- Cómo sin clics: el puente que usa `videos/wow_premios_viaje/atlas/exports/saca.py` (copia de wow.export con un servidor local). **Ese en `E:\tmp_wowexport_puente`, puerto 9444, es de otra sesión: no tocarlo ni cerrarlo.** Hacer una copia PROPIA, con otro puerto, solo en 127.0.0.1, exigiendo una clave en una cabecera (si no, cualquier página abierta en el navegador podría mandarle código), con su propio `--user-data-dir`, y cerrarla y borrarla al terminar. No cambiar la configuración de la instalación buena.
- **Disco:** E: tiene ~21 GB libres y otra sesión lo está limpiando; C: tiene ~250 GB. Los OBJ/BLP crudos van a una carpeta temporal en C: (se borran al terminar, son tuyos) y a la biblioteca solo el GLB final.
- Documentar en `docs/estilo_atlas3d.md` §15 y `docs/atlas3d_capas.md` §14.

## Reglas de siempre
`docs/estilo_atlas3d.md`, cuadros sueltos antes de renderizar, **revisor aparte en Opus con `docs/revisor_atlas.md`; sin su ✔ no se renderiza**, y todo lo pesado dentro de `python nucleo/atlas3d/turno.py --yo gaia_arenas_jugadas "…"` en segundo plano. `chequeo.py` y `repetidos.py` con 0 ERROR.
No tocar: `guion.py`, `montar_v2.py`, `voz/` (los lleva el hilo). Hay cambios sin commit de otras sesiones en `nucleo/atlas3d/` (capas_pro, bethesda, nfl): no revertirlos ni meterlos en tu commit.
Escribir avances solo en `ESTADO.md` § «## Atlas V2 (Gavilán)».
