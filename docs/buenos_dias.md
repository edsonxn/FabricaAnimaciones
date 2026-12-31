# «Buenos días»: Claude dirige la orquesta (el usuario, 12-oct-2026)

El usuario arranca cada día con «buenos días». Claude propone el plan del día (canal, tema, qué tramo, en qué cuenta) y lo ejecuta; el usuario mira los videos y da su veredicto. Objetivo: más videos buenos con menos tokens.

## 1. Al recibir «buenos días» (una sola sesión de gestión, barata)
1. `get_usage` → `python fab.py buenosdias --uso <cuenta> <semanal%> <5h%> <resetsAt>` (cuenta = parte local del correo del usuario de esa sesión).
2. `python fab.py buenosdias` (añade `--actualizar` si los datos de canales tienen > 1 día). No leas más archivos salvo el `ESTADO.md` del video elegido.
   - **Comentarios de Facebook (4-dic-2026):** el tablero muestra los comentarios sin contestar de Historias Perdidas MX (`historias_mx`) y Lágrimas y Venganza (`novelas_ia`), publicaciones de 30 días, por la Graph API (`C:\PaginaFace\pagina.py`). Si hay, el plan incluye una línea «Comentarios: N» y se proponen las respuestas (`pagina.py --pagina <p> comentarios` para la lista completa); salen con `responder <id> --archivo … --si` SOLO tras el OK del usuario a ese texto; `visto <id>` para los que no se contestan. Noticias de Juchipila va en su propio tablero (§4): es anónima.
   - **Carrusel de la tele (9-dic-2026, pedido del usuario):** al final el tablero abre el carrusel en la tele (`fab.py carrusel tele`) si está prendida y no reproduce nada; si no, deja la línea con el comando. `--sin-carrusel` lo omite. Detalle en `docs/tele.md` § «Carrusel».
   - **Disco (25-nov-2026):** el tablero corre solo `limpiar --publicados --borrar --conservar-master --dias 2` (borra renders y mezclas de los públicos hace ≥ 2 días; conserva MASTER, voz, guion e imágenes) y muestra los GB libres de C:/D:/E:. Si un disco sale «← poco espacio», dilo en el plan.
3. Responde con el plan en ≤ 12 líneas:
   - **Canal urgente** (ATRASADO o el primer hueco) y **qué hacer**: terminar un video en producción antes que empezar otro.
   - **Tema** si hay que empezar uno: los 3 candidatos salen de `canales/metricas/ideas/<alias>.md` + `canales/formula/<alias>.md` (no los inventes; si el informe tiene > 7 días, `fab.py ideas <alias> --actualizar`).
   - **Tramos del día** (cuántas sesiones, cuál primero) y **en qué cuenta** (la que tenga más margen semanal la producción pesada; la más gastada solo gestión).
   - **Qué necesito de ti** (mirar un video, una decisión, cerrar programas para el render).
   - Una línea de tokens: ritmo ×N del sostenible y la recomendación.
4. Pide el visto bueno con AskUserQuestion (plan recomendado primero) y arranca. Cada tramo de producción en **su propia sesión** («continúa el video X»), no en la de buenos días.

- **Pruebas A/B de miniaturas (Edson, 26-dic-2026; §R86):** una vez por semana, PRIMERA el 2-ene-2027, leer en Studio las pruebas de `docs/pruebas_ab_miniaturas.md`, llenar «Resultado» y decirle a Edson qué tipo de miniatura funciona más (normal, Atlas con personaje, Atlas con ruta u objeto), sin declarar ganadora si Studio aún dice «en curso».
- **Radar de noticias (19-dic-2026, el usuario):** `buenosdias` recolecta solo (sin tokens) las noticias ≤ 3 días y los picos de YouTube de 72 h de cada canal con producción; el hilo lanza UN agente Opus en segundo plano con el prompt de `docs/radar_noticias.md` (ventana ±3 días; anuncio especial = excepción) y al terminar `python nucleo/radar_noticias.py reporte --rayo` (láminas con gráficas al celular). En el plan: ≤ 2 líneas con la ola que aprovechar; «priorizar» con urgencia ≥ 7 adelanta ese video en el calendario. `--sin-radar` lo omite.
- **Camarada Patrocinios (el usuario, 24-dic-2026: «agrega a la rutina de los buenos días al agente patrocinio»; antes, solo el correo, 18-dic):** paso fijo. `buenosdias` dice hace cuánto fue la última revisión; el hilo lanza UN agente Opus en segundo plano con el prompt de `docs/correo_patrocinios.md` § «Camarada Patrocinios», a la vez que el radar. Su reporte entra al plan en ≤ 5 líneas: qué llegó, qué envió, el patrocinador más probable y qué tiene que decidir el usuario. También deja al día los patrocinios de la pantalla de Ganancias (25-dic). Si Chrome no está conectado, se dice y el plan sigue sin esperarlo.

## 2. Encuesta tras cada video que el usuario revisa
Cuando el usuario ve un render (avance o MASTER), AskUserQuestion de 2-3 preguntas, nunca más:
- **Veredicto:** aprobado / ajustes menores / rehacer partes / rehacer todo.
- **Qué falló** (multiSelect): gancho o ritmo · calidad del dibujo/imagen · voz · música o sonido · tema/guion · nada.
- **Qué te gustó** (multiSelect, opcional, solo si aprobado o ajustes).
Luego: `python fab.py buenosdias --feedback <video> <aprobado|ajustes|rehacer> "<fallos; gustos; nota libre>"`. Si un mismo fallo sale 2 veces en un estilo, va a «hallazgos» de su `docs/estilo_*.md`.
Una vez por semana (lunes), 1 pregunta extra de estrategia: qué canal le importa más esta semana.

## 3. Las 3 cuentas Pro y el gasto
- Cada cuenta tiene su cupo semanal y de 5 h; `get_usage` solo ve la cuenta de la sesión. Anota cada cuenta el día que se use (`--uso`).
- **Cuenta agotada a mitad de tramo (13-oct-2026):** el usuario cambia de cuenta y escribe «continúa el video X»; la sesión nueva concilia con `fab.py continuar` (aviso «TRABAJO SIN REGISTRAR»). Anota la cuenta agotada con `--uso <cuenta> 100 <5h%> <resetsAt>` y reparte el plan del día con las otras (protocolo: `docs/sesiones.md` §6).
- Ritmo = semanal% / % de semana transcurrida. > 1,3 → aviso y solo lo urgente; < 0,7 en las 3 → hay margen ocioso.
- **Revisión mensual (día 1):** con `canales/uso_tokens.csv`, si el promedio de fin de semana de las 3 cuentas queda < ~60 %, proponer bajar a 2 cuentas; si 2 o más llegan a 100 % antes del reinicio, mantener 3 (o comparar con un plan mayor: precios actuales en claude.ai, no de memoria).
- Ahorros de proceso que siempre aplican: una tarea por sesión; no sesiones en paralelo sin necesidad; cerrar las terminadas; correcciones en lote; renders sin vigilancia (`avisar-por-voz`).

## 4. «Buenos días Juchipila» (el usuario, 19-nov-2026)
Rutina aparte para la página de Facebook «Noticias de Juchipila» (`C:\PaginaFace`): skill `buenos-dias-juchipila` (en `~/.claude/skills/`, sirve desde cualquier proyecto). Tablero: `python fab.py buenosdias juchipila` (= `C:\PaginaFace\buenosdias_jch.py`; `validar` y `previa` para la cola de piezas listas). No se mezcla con el «buenos días» de los canales: va en su propia sesión.

## 5. Rutina programada diaria (Edson, 31-dic-2026)
Pedido: «una rutina programada de todos los días de buenos días de la fábrica que active su rutina, así como al señor patrocinio, así como poner a producir video o videos que hagan falta en ese momento».
- Tarea `buenos-dias-fabrica`, todos los días a las 8:30 (si la PC está apagada o suspendida, corre al prenderla). Instrucciones: `C:\Users\jaire\.claude\scheduled-tasks\buenos-dias-fabrica\SKILL.md`.
- Hace: tablero + radar + camarada Patrocinios + arranca lo que haga falta en los próximos 4 días, primero los canales que monetizan. **No pide visto bueno** (cambia el paso 4 de §1 solo para la rutina programada; R79).
- No choca: no toca un video que otra sesión esté trabajando, máximo 2 videos a la vez, y con 85 % de la cuota semanal ya no empieza nuevos.
- `reporte-patrocinios` (cada 2 días, 10:10) sigue de respaldo: se salta sola si ya se revisó en las últimas 36 h.

### Corridas (una línea por día)
