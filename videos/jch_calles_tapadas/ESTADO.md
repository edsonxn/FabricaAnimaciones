# jch_calles_tapadas — reel «Juchipila: todas las calles tapadas a la vez»
Vertical, ~60 s · perfil PERSONAL de Edson · voz clonada (cuenta 4) · Kit Face 3D con la MAQUETA estándar (`docs/estilo_face3d.md` § MAQUETA). **Guion con su sí antes de grabar; publicar con OTRO sí.** Nunca en «Noticias de Juchipila».
Pedido (29-dic, textual): «mejor hagamos uno de las calles tapadas el problema no es que tapen una calle para reparar el problema es que tapen todas deja te muestro en el mapa las calles que yo he visto tapadas y para llegar a un punto se vuelve muy dificil». Reemplaza a `jch_drenaje` (en pausa).

## En curso
- [x] Mapa de Edson recibido y pasado a calles reales (`codigo/cierres.py`, `fuente/tus_calles_tapadas.jpg`)
- [x] Guion v1 APROBADO: «Sí, grábalo» (29-dic), con las calles y las naranjas ya preguntadas. Publicar necesita OTRO sí
- [x] Voz revisada: 7/7 frases, CER 0-0.007 (la 1.ª pasada murió por memoria: usar `FAB_WHISPER_INT8=1`); tiempos REALES 58.5 s
- [x] `codigo/reel.js` escrito y ensayado en seco con tiempos PROVISIONALES (el pueblo = juego de laberinto de madera; firma en el letrero de DESVIACIÓN)
- [x] 1.ª tanda de fotos mirada y corregida (gancho que se abre a la maqueta de madera, regla legible, una sola vista de las rojas, cierre centrado)
- [x] 2.ª y 3.ª tandas (`previews/f3d2`, `f3d3`) miradas: vallas del laberinto más grandes, «AHÍ NO» adelantado a «por donde»
- [x] Sonidos (`sfx_eleven.resolver`; `fab.py sfx` no sirve aquí: pide `bpm`) y `codigo/musica.py`
- [ ] `render.py --revisa` = 0
- [x] MASTER 13:39 (58.5 s, 0 fallos en la revisión, detectores limpios); 1.ª mezcla tapaba «Juchipila» y «manejas» con la valla → sonidos bajados y vuelto a oír: 7/7 frases enteras. Copia: `_subir_fb/jch_calles_tapadas_fb.mp4`
- [x] ✔ PUBLICADO 29-dic-2026 en el perfil personal con su sí («Sí, publícalo»): https://www.facebook.com/reel/1551059370270755 · público, 58.5 s, con sonido (medido en el reel), portada «CERRADAS», etiqueta de IA apagada, sin grupos ni promoción. Se subió por el navegador de la app (los dos Chrome estaban sin sesión de Facebook).
- [x] `salida/post_facebook.md` (borrador). Publicar SOLO con otro sí de Edson
- Voz → tiempos → `codigo/reel.js`
- `codigo/rutas.py`: ruta más corta por calles reales con tramos cerrados = la vuelta de más en metros. Los datos solo traen sentido en 37 vías: el desvío se dice «por lo menos» o se comprueba con él.

## Enfoque
- La queja: reparar está bien; tapar todas AL MISMO TIEMPO no. Burla a la falta de orden del ayuntamiento actual, no a los trabajadores.
- Solo las calles que él vio; nada de motivos de la obra sin fuente.
- Firma escondida: distinta a las anteriores, a la mitad (idea: letrero naranja de «DESVIACIÓN»).
