# Tomas Kit Atlas 3D · tes_seguidores_nunca (Gavilán, 25-dic-2026)

**✔ RETRATOS LISTOS (19:35) para Tlacuache:** `../pegatinas/<slug>.png` (700×700, cara visible, comprobados contra UESP): golldir belrand sven kharjo stenvar annekke sylgja talvas illia vigilancia eola durak teldryn iniciada ciceron serana. Hoja: `rev/caras_hoja.jpg` (filas 2 y 4).

## Idea fuerza: LAS DOS HUELLAS
Dos fichas de mesa sobre el mapa: la tuya (base de ORO, casco de hierro) y la del seguidor (base de HUESO, su cara y su TOPE). Cada una deja pisadas de su color. Lo que falla de cada seguidor es lo que le pasa a la SEGUNDA ficha. ROJO = el defecto.

## Estado
- 19:35 · fase 1: infraestructura copiada de tes_nivel_mal, modelos en la fila de Blender (`pruebas/_modelos.log`), capas nuevas en `capas_seguidor.js`.

## Checkpoint 25-dic 19:55
- `tomas.py` (se arma con `bash atlas/chq.sh` a partir de `_base.py` + `_tomas_cuerpo.py`) con las 12 tomas: chequeo.py 0 ERROR · repetidos.py 0 ERROR · 20,9 % a la vista (estimado).
- `sonidos.py` → `sfx/listo/*.wav`: sonidos ORIGINALES de Skyrim (incluida la flauta de bardo del juego) y `render/<id>_sfx.json` por toma (t ya descuenta el pico).
- Capas propias en `capas_seguidor.js`. Falta: catálogo de modelos (cat.sh), hoja de prueba at_gancho → revisor → las demás.

## Checkpoint 25-dic 21:16
- Ventanas con el timeline DEFINITIVO (881,25 s): `tomas/_lista.json` + `tomas/_ventanas.json`; 21,0 % a la vista, 76 % en el primer 35 %, nada tras el segundo 487. chequeo 0 ERROR · repetidos 0 ERROR.
- Hojas vistas y corregidas de las 12; en cola la 2.ª tanda: `_r3.log` (p15 p12 p14 p13a) · `_r4.log` (p10 p9 p8 p7 p6) · `_r5.log` (gancho p13b p11). Revisor: 1.ª vuelta de at_gancho ✗ (todo corregido; falta la 2.ª).
- Colas: `bash cola.sh <log> rev_lote.sh at_x …` (hojas) · `bash cola.sh _rend.log render_lote.sh at_x` (definitivo, UNA toma por turno, solo con ✔). Segundos extra para la hoja: `rev/<toma>.extra`.
- Decidido: Hillgrund = túmulo de rocas + círculo de piedras + sarcófago (el modelo de su celda flotaba); torre de Illia sin los muros del acantilado; p12 sin tiendas; Belrand y Annekke con la cara menos roja en `atlas/img/`.

- **revisión pre-render ✔ at_gancho** (revisor aparte, 2026-12-25 21:3x, rev/hoja_at_gancho.jpg)
- **revisión pre-render ✔ at_p13a** (revisor aparte, 25-dic 21:32, rev/hoja_at_p13a.jpg)
- **render ✔ at_gancho** 21:34, 308 s, comprobado (599 cuadros, sin negros ni congelados)
- **render ✔ at_p13a** 21:41, comprobado. Desde aquí las demás llevan capa mas_papel (tapa el mapa en espejo y el filo negro del horizonte)
- **CHECKPOINT 21:58** hojas nuevas (capa mas_papel) de p15 p14 p13b p12 p11 p10 p9 p8 p7 p6 listas; 4 revisores nuevos lanzados. Finales: at_gancho, at_p13a.
- **revisión pre-render ✔ at_p14 at_p10 at_p8 at_p11 at_p13b at_p6** (revisores aparte, 25-dic 22:01). ✗ p15 (filo delante de la roca), p9 (sin agua en nivel 10), p12 (TÚ atraviesa a Kharjo), p7 (correa clavada en la ficha)
- **render ✔ at_p14** (22:03)
- **REPARTO (coordinador, 22:05):** lo ya formado (p11, p10, p8, p13b, p6, lote _r20) se queda. p15, p9, p12, p7 (hojas y renders) de UNO en uno: antes `python videos/tes_seguidores_nunca/_cede.py` desde la raíz; no formar el siguiente hasta que acabe el anterior.
- **render ✔ at_p11** (22:09)
- **26-dic 08:28** la PC estuvo suspendida ~10 h con p10 a medias; reanudó sola. C: 18 GB.
- **render ✔ at_p10** (26-dic 08:29)
- **render ✔ at_p8** (26-dic 08:33)
- **HORARIO (coordinador, 26-dic):** la PC se suspende entre 21:00 y 00:00 y vuelve ~8:30. Hoy van antes cod_perturbadores y novela_ermitano. Meta: 12 tomas listas el domingo 27 antes de las 13:00.
- **render ✔ at_p13b** (26-dic 08:38)
- **render ✔ at_p6** (26-dic 12:49). Van 8: gancho p14 p13a p13b p11 p10 p8 p6. Faltan p15 p9 p12 p7 (hojas en _r20.log)
- **revisión pre-render ✔ at_p15** (revisor aparte, 26-dic 12:58). p9, p7 y p12: 2.º arreglo (letrero GENIO, correa por el lomo al cuello, encuadre de Riften) y hojas nuevas en _r21_*.log. Cola propia: `despacha.sh` lee pruebas/pend.txt y forma de UNO en uno.
- **p7 SIMPLIFICADA** (correa rechazada 2 veces): sin correa ni poste; el reloj pasa de 2 a 3 días y el perro se regresa solo por otro rastro de patas; letrero VUELVE AL ESTABLO.
- **revisión pre-render ✔ at_p12** (revisor aparte, 26-dic 13:48); aplicadas sus dos sugerencias baratas: flechas que se voltean al volver y TÚ sin espada.
- **revisión pre-render ✔ at_p9** (revisor aparte, 26-dic 13:54); cámara un poco más baja al final (cuña negra arriba).
- **render ✔ at_p12** (26-dic 14:05)
- **14:08 (coordinador):** CoD programado, ya no hace falta _cede.py; p15 y p9 formadas. NO cambiar ventanas ni reescribir mp4 aprobados (él arma la base con 9 tomas y mete p15/p9/p7 por tramos).
- **revisión pre-render ✔ at_p7** (revisor aparte, 26-dic 14:47). En fila: p15b (letrero sin chocar con TÚ), p9b (letrero Tel Mithryn sale antes, sin cuña negra), p7.
- **render ✔ at_p15** (26-dic 14:52, segunda pasada: letrero corrido tras el ✔, comprobado en el mp4)
- **render ✔ at_p9** (26-dic 14:56, segunda pasada: cámara final y salida de TEL MITHRYN ajustadas tras el ✔, comprobado en el mp4)
- **render ✔ at_p7** (26-dic 14:58). **LAS 12 TOMAS TERMINADAS.** chequeo 0 ERROR (73 AVISO), repetidos 0 ERROR, cuota 21,0 % a la vista, 76 % en el primer 35 %, última toma acaba al 55 %.
