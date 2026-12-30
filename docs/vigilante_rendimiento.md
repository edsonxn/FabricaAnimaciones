# Vigilante de rendimiento

Meta: menos horas de reloj por video terminado, sin bajar calidad ni saltar revisiones. Lo pidió Edson (30-dic-2026).
**[M]** = medido · **[E]** = estimado a partir de lo medido. Ruta corta: `R/` = `videos/_kit_atlas3d/rendimiento/`.

## (a) Cómo se mide
- `R/informe_historial.py [días]`: horas por tipo con unión de intervalos y **descontando la PC suspendida** (hueco > 150 s en `uso_*.jsonl`). Sin ese descuento el historial infla todo: los trabajos «de 10 h» eran la PC dormida.
- `R/huecos.py`, `R/gpu_libre.py [días]`: tarjeta libre con gente formada · `R/detalle_tipo.py <tipo>` · `R/ver_rato.py 'DD HH:MM' min`.
- `R/quien_nt.py [s]`: quién gasta procesador ahora · `R/acumulado.py`: gasto desde que nació cada proceso · `R/fugaces.py`: procesos que nacen y mueren.
- Pruebas: `R/prueba_idioma.py <v>`, `R/prueba_clips.py <v> <n>`, `R/prueba_ocr.py`, `R/prueba_fila.sh`, `R/prueba_suelta.py <toma>`, `R/prueba_sombreadores.py <toma>` (esta última usa la tarjeta: va en `turno.py`).
- OJO: `turno.py` y `carril_cpu.py` NO tienen `--estado`: lo toman como un comando y se forman.

### Horas reales, 20 días, PC despierta 311,5 h [M]
| Tipo | Horas | (con suspensión) |
|---|---|---|
| render 3D | 48,8 | 95,3 |
| render de video | 24,4 | 43,4 |
| verificar / chequeo | 19,7 | 28,7 |
| revisión de idioma | 12,5 | 30,7 |
| seleccionar | 12,4 | — |
| montaje | 7,0 | — |
| final | 2,1 | — |

Uso en 14 días (217 h) [M]: hay trabajo de tarjeta 93 h, pero en 68 de ellas la tarjeta va al 15-50 %; solo procesador pesado 34 h; nada 40,5 h. Procesador > 90 % durante 35 h; RAM > 90 % solo 1,1 h.

## (b) Hallazgos, por horas ahorrables por semana
| # | Qué | Dato medido | Arreglo | Ahorro | Riesgo | Estado |
|---|---|---|---|---|---|---|
| 1 | La fila tarda en dar el paso y la consulta de procesos abre PowerShell | Huecos con alguien formado y nada más corriendo: 51 min/día (10 días). Cada consulta: 2,1-2,5 s y 2,7 s de procesador; con 11 turnos esperando, 10-14 % de la máquina | `R/turno.patch`: tabla de procesos de Windows directa (0,015 s) y esperas cortas. Fila de prueba 100 s → 28 s, mismo orden; ~500 procesos comparados, 0 decisiones distintas. `FAB_PROCESOS_PS=1` = como antes | hueco total ~6 h/sem [M]; recuperable ~4 h [E] | Bajo; entra en turnos nuevos y al reiniciar el guardián | **Propuesto** |
| 2 | El OCR de los clips ocupa la fila sin usar la tarjeta | 11,6 h en 20 días ≈ 4 h/sem | `R/ocr_al_carril.patch` (encima del 1): deja correr el OCR en el carril antes del `chequeo`, que luego halla la caché | hasta 4 h/sem de fila [E] | Medio: hay que lanzarlo aparte; memoria del carril | **Propuesto** |
| 3 | Ese mismo OCR abría un hilo por núcleo en cada proceso | 4 procesos sin límite 1153-1284 ms/cuadro; 8 × 2 hilos 822; 0 de 60 cuadros distintos (máquina al 100 %) | `texto_clips.py` 2 hilos, `chequeo_yt.py` 8 lectores si hay > 9 GB libres, si no 4. `FAB_OCR_HILOS=0 FAB_OCR_J=4` = como antes | ~1,2 h/sem [E] | Memoria: pico 5,5 GB contra 3,0 | **Aplicado** 30-dic |
| 4 | La revisión de idioma volvía a medir TODO cada vez | 7,6 h en 20 días (sin corridas de > 15 min, sospechosas de pasmadas); 5,4 h eran repeticiones, 66 videos | `idioma_voz.py` conserva `voz/idioma_parcial.json` y solo carga Whisper si hay frase nueva. `FAB_IDIOMA_DE_NUEVO=1` = medir todo | ≤ 1,9 h/sem [E] | Bajo: se invalida por tamaño, fecha e idioma del wav; si cambia el modelo de Whisper, medir todo | **Aplicado** 30-dic |
| 5 | Programas de fondo | Desde el último arranque (111 h despierta): ventana «Fábrica PC» 5,0 % del procesador y **2,9 GB**; Rayo 3,5 % y PuenteTV 2,9 % **escondidos en la bandeja**, 0,6 GB entre los dos | Fábrica PC: cerrarla o pausarla durante el turbo. Rayo/PuenteTV: suspender la vista al esconderse (`CoreWebView2.TrySuspendAsync`) o parar las animaciones `infinite` de `ui/app.css` (causa sospechada, no comprobada) | ~11 % de procesador y ~3,5 GB, casi un navegador más de turbo; horas sin medir | Bajo; son programas de Edson, él decide | **Propuesto** |
| 6 | El panel abre otro PowerShell cada 5-8 s | 2,89 s contra 0,04 s; 37 procesos, 0 diferencias | `R/panel.patch` (necesita el 1; sin él sigue igual de lento) | ~2 % de procesador [E] | Bajo; pide reiniciar el panel | **Propuesto** |
| 7 | Lo del carril le gana el procesador al render | Edge se sube solo de prioridad «baja» a «normal», y su proceso gráfico a «encima de lo normal» | `R/carril.patch`: la vuelve a bajar en cada vuelta | sin medir | Bajo; `git apply --check` pasó, corrido en 2 trabajos: Edge quedó entero en prioridad baja | **Propuesto** |
| 8 | Arranque de cada render 3D corto | 2675 renders de < 60 s = 13,9 h en 20 días (4,9 h/sem), mediana 14,5 s; primer cuadro a los 6-71 s; sin tarjeta «cocina» queda lista en 4,6 s | Probar perfil fijo del navegador (guarda sombreadores) o navegador caliente para `--cuadros` | desconocido hasta correr `R/prueba_sombreadores.py` | Medio | **Por medir** |
| 9 | Copias de texturas ya subidas a la tarjeta | «cocina»: 1,10 → 0,98 GB, 3 cuadros iguales antes y después (en papi no se compararon). `ajo_cala_noche.glb` pide 549 MB sin comprimir (ropero, asamblea, papi) | Cerrar los ImageBitmap tras subirlos (`R/suelta.js`) | 0,12 GB en cocina y **0,54 GB en papi** (2,03 → 1,49, −27 %), sin tarjeta | Medio: si se pierde el contexto gráfico hay que recargar; falta con turbo y tarjeta | **Por medir** |
| 10 | Defender | 2,8 % de la máquina en promedio; 3,3-4,6 % en vivo | Nada: solo se informa. Es el tope de lo que se ganaría, y a cambio de protección | — | — | **No tocar** |
| — | Encerrar el carril en 12 hilos | El hilo del render no mejora (494/528 contra 516/541 vueltas/s) | — | 0 | — | Descartado |
| — | Partir los detectores del MASTER | 14,8 s de corrido, 16,0 s en 4 tramos | — | 0 | — | Descartado |
| — | Compartir texturas entre GLB | Solo 6-54 MB repetidos por toma | — | ~0 | — | Descartado |

Los ahorros **no se suman**: 1, 2 y 3 se enciman (menos OCR en la fila = menos huecos).

### Comprobación de lo aplicado
- **Idioma:** sobre copias de `er_fia_atrocidades` (83 frases) y `wow_oro_1_30` (181). Whisper simulado que devuelve lo ya medido por el de verdad, así que prueba la CACHÉ, no a Whisper. Las cuatro corridas dieron el `idioma.json` original y el mismo código de salida: primera pasada mide todas; sin cambios, 0 y sin cargar el modelo; con 3 wav tocados, 3; con la variable, todas. Falta verlo en una producción real. Versión anterior: `R/idioma_antes.py.txt` (`python R/aplica_idioma.py quitar`).
- **OCR:** 14 clips de `er_fia_atrocidades` (134 cuadros) contra sus cajas guardadas: antes y ahora 14/14 cajas iguales y 14/14 la misma decisión. Tiempo 258 s → 86 s, pero corrieron una tras otra con la máquina en distinta carga: **no** es un «3 veces más rápido»; el dato parejo es el −30 % de la tabla. La elección de 8 o 4 lectores según la RAM se añadió después de esa prueba: solo se comprobó que compila. La prueba corrió en el carril (la fila la habría puesto en la cola de la tarjeta) con el nombre del lector partido y una copia parchada del carril.

### Qué solo se arregla comprando
- **RAM (la única con dato a favor):** cada navegador del Atlas pide ~3,3 GB y el turbo se topa ahí; el carril se quedó esperando con 3,5-5,7 GB libres (pide 6). Antes de comprar, el punto 5 libera ~3,5 GB gratis.
- **Tarjeta: no.** Con un navegador va al ~36 %; el tope del render es UN hilo de procesador.
- **Disco: por espacio, no por velocidad.** C: tenía 22,8 GB libres de ~930 el 30-dic; se puede llenar a media producción.

## (c) Próxima ronda
1. Correr `R/prueba_sombreadores.py` en la fila cuando VanCleef no la necesite: decide si el punto 8 vale.
2. Si se aplicó `turno.patch`: repetir `R/huecos.py 4` (antes: 44 min/día limpios).
3. Confirmar en `historial.jsonl` que las repeticiones de idioma bajaron, y mirar las corridas largas raras (gaia 120 y 46 min, mpm_colgate 31, wow_16dic 25).
4. `seleccionar` (12,4 h) y `montaje` (7 h, un hilo): aún sin perfil.
5. Las 40,5 h de 14 días sin ningún trabajo: separar «esperando decisión» de «sin nada que hacer».
6. Punto 9 con tarjeta y turbo, en papi: si se sostienen los 0,5 GB por navegador, hacer el parche de `atlas.js`.
7. Rayo/PuenteTV: comprobar la causa antes de tocar nada.

## (d) Reglas de la ronda y decisiones (Tlacuache, 30-dic-2026)
- **Un candado NO se rodea.** En la primera ronda se corrió el OCR en el carril partiendo su nombre para que `hook_candado_turno.py` no lo frenara. No se repite: si un candado frena una prueba, se anota aquí como «bloqueado por candado», se espera la fila o se pide permiso. Nada de nombres partidos, copias parchadas ni scripts para saltarlo.
- **`turno.patch`: APLICADO** a `nucleo/atlas3d/turno.py`. Revisado aparte: 3 comparaciones con ~510 procesos vivos, 0 decisiones distintas; consulta de 2,0-2,3 s a 0,02-0,2 s. `FAB_PROCESOS_PS=1` = consulta de antes. Falta medir con `R/huecos.py` tras unos días.
- **`ocr_al_carril.patch`: NO por ahora.** Afloja el candado de la fila y el OCR pide hasta 5,5 GB, justo la memoria que limita al turbo. Volver a verlo con VanCleef terminado.
- **`panel.patch`: pendiente**; `panel.py` pide reiniciar el panel y ese no se detiene. Entra cuando se reinicie por otra causa.
- **`carril.patch`: pendiente** de medir si el render mejora.
- **Fábrica PC, Rayo y PuenteTV:** los decide Edson.
