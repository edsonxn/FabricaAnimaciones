# Flujos multiagente por paso (2-dic-2026) — RGC §R52

> **4-dic-2026: APAGADOS** salvo `investigar-video` (RGC §R52, enmienda). Los scripts se guardan para cuando el usuario los pida por nombre; la revisión pasa a `chequeo`/`verificar` + `nucleo/detectores.py` y al hilo principal (esfuerzo extra en guion, tomas 3D y revisión final).

Claude los lanza **solo, sin preguntar**, en su paso de cualquier video de cualquier canal (autorización permanente del
usuario: «arma eso para que así funcione en futuros videos de cualquier canal», 2-dic-2026). Todo lo demás va en un solo hilo.
Scripts en `.claude/workflows/` (cada uno trae en su cabecera los `args` y qué hace el hilo principal después).

## Cuándo va cada uno

| Paso del video | Flujo | args | Agentes aprox. | Qué devuelve | Qué hace después el hilo principal |
|---|---|---|---|---|---|
| «Hagamos un video» / antes de proponer tema (§R45) | `investigar-video` | `{alias, hoy:"AAAA-MM-DD", tema?}` | 4 datos + 1 cruce + 2 verificadores (+1 ajuste) | 3 temas (o ángulo si él trae tema) con referencias nuestras y de fuera, títulos §R08, comentarios a usar; escribe la FÓRMULA VIGENTE en `canales/formula/<alias>.md` | enseñar los 3 temas al usuario (tele §R25), `fab.py nuevo` con el elegido |
| Tomas 3D del Kit Atlas (§R51) | `disenar-tomas-3d` | `{video, tomas:[{id, idea?, actual?}], voz?, previos?, revisor?}` | 1 director por toma + 1 crítico (+ ajustes; + revisor por toma si `revisor:true`) | código por toma para `atlas/tomas.py`, JS de capas nuevas, preparación, cambios en `efectos.py` | pegar, `PYTHONUTF8=1 python tomas.py`, `nucleo/atlas3d/chequeo.py`, `render.py --cuadros` a 640 px, render una a una |
| Efectos: ≥ 3 animaciones nuevas (§R48) | `animaciones-nuevas` | `{video, alias, n?}` | 1 momentos + 6-8 diseñadores + 1 juez + 1 programador | funciones nuevas YA programadas en el kit del canal con cuadro de prueba, anotadas en ESTADO y en el doc de estilo; la llamada para `efectos.py` | colocarlas en `efectos.py`, `FAB_FX_FINAL=1 fab.py <v> fx hoja` |
| Antes del render (§R04, §R32-R35, §R44, §R46, §R17, §R21) | `revisar-antes-de-render` | `{video}` | 6 lentes + 6 escépticos | hallazgos CONFIRMADOS por gravedad (bloquea / importante / menor) con evidencia y arreglo | arreglar, volver a `chequeo` / `fx hoja`, luego `video` → `final` |
| MASTER antes de subir (§R04-10, §R17, §R08, §R06, §R24) | `revisar-master` | `{video}` | 3 lentes + 3 escépticos | hallazgos + `previews/citas_audio.mp3` + cuadros del MASTER | arreglar lo que bloquea; `avisar`; `yt subir … --publicar` |

## Reglas de uso

- `Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/<flujo>.js', args: {...}})` corre en segundo plano (por RUTA: `Workflow({name})` solo ve los flujos registrados al abrir la sesión; comprobado 2-dic: por nombre «not found», por ruta sí) y avisa al terminar; **no se vigila**. Mientras, el hilo
  hace lo que no choca (otro render, checkpoint en `ESTADO.md`).
- **Uno a la vez** además del hilo. Con la ventana de 5 h > 80 % (§R01) no se lanza ninguno: checkpoint y un solo hilo.
- Los agentes **no** usan la GPU (salvo Whisper en `revisar-master`, solo sin render corriendo), **no** editan `guion.py` ni
  `efectos.py` (excepto `animaciones-nuevas`, que programa en el kit del canal), **no** matan procesos python, **no** hacen
  commits. El hilo principal integra, prueba y hace el commit.
- **Cortado por límite de uso:** relanzar con `Workflow({scriptPath, resumeFromRunId})`; lo terminado sale de caché y los
  directores reutilizan su carpeta de trabajo (`videos/<v>/atlas/_dirigir/<toma>/`, fuera de git).
- **Ultracode** (la palabra en el mensaje del usuario) sigue existiendo y manda cuando él la escribe; esta regla es para no
  depender de ella.
- Fuera de estos pasos: Opus 5.5 en un solo hilo; esfuerzo alto para guion y dirección, normal para lo mecánico.

## Por qué así (datos)

- 2-dic-2026, `wow_bandas_9dic`: 12 directores de Opus en paralelo (uno por toma 3D) agotaron la ventana de 5 h de la cuenta
  en una sola tanda (corte a las 21:57) sin terminar: el diseño en paralelo vale, pero no todo el video así.
- La producción es una fila (voz → seleccionar → render → mezcla → MASTER → subida) frenada por la GPU (un render a la vez) y
  por la revisión del usuario: más agentes no la aceleran.
- Donde sí rinden: trabajo independiente por pieza (una toma, una lente de revisión, una fuente de datos) + una verificación
  escéptica que mata lo plausible-pero-falso + un crítico que ve el conjunto (repeticiones).

## Bitácora (anotar al cerrar cada video: flujo, duración, qué encontró, qué cambiar en su script)

- 2-dic-2026 · `wow_bandas_9dic` · primera corrida del diseño de tomas (antecesor de `disenar-tomas-3d`, `wf_c131fefc-58a`):
  cortada por el límite de 5 h; relanzada con reutilización de carpetas de trabajo e imágenes a ≤ 640 px. Resultado (3-dic 00:23): 36 agentes, 8,2 M de tokens, 2 h 16 min; 12 tomas con código (`videos/wow_bandas_9dic/atlas/_dirigir/resultado/`). El revisor
  arregló en todas: ★ faltante, huecos > 6 s, choques de nombre en atlas.js (con capas de OTRA sesión: `capaHuellas` de Tamriel),
  claves fuera de la toma, letras del papel partidas, sombras flotando, diorama sin el gris del papel. El crítico pidió cambiar 11 de 12
  (reciclaje de escenas del video anterior y entre tomas; nombres de capa repetidos entre tomas). Cambios al script: las trampas
  van ahora en `disenar-tomas-3d.js` (CONTEXTO) y el `revisar` devuelve solo código: guardar también `direccion`/`tomas_nuevas`
  del director (se pierden en `final`; salen del journal).
- 4-dic · **balance de 2 días (18 corridas):** los flujos = 50 % del consumo desde el 2-dic (`disenar-tomas-3d` ≈ 18 %, revisiones ≈ 12 %, `investigar-video` 1,7 %); la semana llegó a 93 %. Revisiones de Bandas/Villanos/Mojave: 242 confirmados, 13 «bloquea»; ~130 eran sincronía al segundo, acabados o papeleo. Valieron: negros y bandas en el MASTER, logo de otro youtuber, Legado = Lanius, pizarra 2198 vs 2277, Villanos sin .srt. Cambio: `revisar-antes-de-render` (12 agentes Opus → 3 Sonnet) y `revisar-master` (6 Opus → 3 Sonnet), sin verificador aparte, máx. 12 por lente, solo bloquea/importante (RGC §R52 «Revisiones LIGERAS»). Pendiente de medir en el próximo video: cuánto gastan y si se escapa algo que el usuario note.
- 4-dic · **tiempo y tomas 3D:** `disenar-tomas-3d` = un director por cada 2 tomas contiguas (`porDirector`, 1-3; la lectura de docs + atlas.js + tomas.py se paga la mitad de veces; los ajustes del crítico también van de 2 en 2; probado con simulación: 5 tomas → 3 directores, 3 ajustes → 2 agentes). `revisar-master` con `parte: 'adelantado'` (audio + publicación durante el render) e `imagen` (tras el MASTER). `revisar-antes-de-render` corre blackdetect/freezedetect/cropdetect sobre cada clip de `medios/` para cazar antes del render lo que en Villanos y Mojave obligó a rehacer tramos. Medir en Runa: minutos de MASTER → subida y consumo por flujo.
- 4-dic · **APAGADOS.** Comparación: 24-nov a 1-dic ≈ 70 M-eq/día y ~2,4 videos/día sin flujos; 2-4 dic ≈ 316 M-eq/día y 1 video/día con flujos (mitad flujos, mitad Kit Atlas 3D). Se queda `investigar-video`. Nuevo `nucleo/detectores.py` (probado: en Mojave, 8 clips con franjas sin recortar y las diapositivas finales de New Vegas congeladas con subtítulos en inglés; en el MASTER de Villanos, franjas reales a 35-45 s y algunos falsos avisos en escenas oscuras, que la hoja deja descartar de un vistazo).
