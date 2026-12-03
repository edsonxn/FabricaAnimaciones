export const meta = {
  name: 'investigar-video',
  description: 'R45: investigación antes de un video (lo nuestro × el mundo abierto + comentarios + noticias ≤ 3 días) → FÓRMULA VIGENTE y 3 temas verificados',
  whenToUse: 'Al decir el usuario «hagamos un video» (cualquier canal) o antes de proponer tema; args = {alias, hoy:"AAAA-MM-DD", tema?}',
  phases: [
    { title: 'Datos', detail: 'lo nuestro · mundo abierto · comentarios · noticias' },
    { title: 'Cruce', detail: 'FÓRMULA VIGENTE en canales/formula/<alias>.md + 3 temas' },
    { title: 'Verificación', detail: 'cifras, fechas, títulos y «secretos de verdad», con escepticismo' },
    { title: 'Ajuste', detail: 'corregir lo que no pasó la verificación' },
  ],
}

// Uso: Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/investigar-video.js', args: {alias: 'cronicas_warcraft', hoy: '2026-12-03', tema: 'opcional: si el usuario ya trae tema'}})
const A = args || {}
if (!A.alias || !A.hoy) throw new Error('Faltan args: {alias, hoy:"AAAA-MM-DD", tema?}')
const R = 'C:/FabricaAnimaciones'
const BASE = `Proyecto ${R} (Fábrica de Animaciones; escribe en español). Canal: ${A.alias} (ficha canales/${A.alias}.json, fórmula canales/formula/${A.alias}.md). Hoy: ${A.hoy}.${A.tema ? ` El usuario YA TRAE el tema: «${A.tema}» → la investigación decide ángulo, título y duración, y si los datos van en contra se dice con números y una alternativa (RGC §R05).` : ''}
Reglas que mandan en este paso (léelas en docs/reglas_globales_completas.md): §R45 (investigación, REGLA DE ORO), §R11, §R49 (noticias ≤ 3 días en canales de actualidad), §R46 (secretos/mitos DE VERDAD), §R08 (títulos), §R18/§R50 (comentarios). Método: docs/que_funciona.md.
Nunca inventes cifras: si una herramienta no responde (cuota, créditos), dilo y sigue con lo que haya. No abras canales/tokens/ ni pruebes APIs de pago. No hagas commits. No toques videos/.`

phase('Datos')
const datos = await parallel([
  () => agent(`LO NUESTRO del canal. Corre \`python fab.py yt metricas ${A.alias} 90\` y lee la sección 1 del informe de \`python fab.py ideas ${A.alias}\` (NO uses --actualizar: otro agente lo hace). Saca con números: qué temas, ángulos, títulos, miniaturas y DURACIONES ganan y cuáles fallan (× sobre la mediana), curva de retención típica, fuentes de tráfico, BÚSQUEDAS que nos encuentran y que todavía no tienen video público nuestro, y lo que dice canales/formula/${A.alias}.md (fórmula anterior y su fecha, hipótesis pendientes y si se cumplieron).
${BASE}`, { label: 'nuestro', phase: 'Datos' }),
  () => agent(`EL MUNDO ABIERTO del nicho. Si el informe de ideas tiene > 7 días, corre \`python fab.py ideas ${A.alias} --actualizar\` (nuestra cuota de la API). Revisa los \`competidores\` fijos de canales/${A.alias}.json (≥ 5 en español; si faltan, propón cuáles agregar con su id) y búsquedas que cubran TODO el nicho. Extra solo si hay créditos: Nexlev y vidIQ (outliers, keyword research) por ToolSearch. Para cada video que despega: canal, enlace, × sobre la mediana de su canal, vistas/día, duración, si el canal es chico (replicable), y si el tema se repite en ≥ 2 canales (señal de TEMA) o un canal repite el formato (señal de FORMATO). Señal solo en inglés = hueco en español.
${BASE}`, { label: 'mundo', phase: 'Datos' }),
  () => agent(`COMENTARIOS del canal. Corre \`python fab.py yt comentarios ${A.alias}\` (separa NUEVOS, QUEJAS y SUGERENCIAS por ♥). Saca: quejas repetidas o con ♥ (se corrigen EN el próximo video), sugerencias de tema con muchos likes (candidatas; mira docs/ideas_guardadas.md), y candidatos para el próximo video: ≥ 4 agradecimientos CON algo dentro (anécdota/remate, §R50) y 2-3 críticas para contraburla, solo ≤ 10 días y NINGUNO ya usado (marca ✗ = usado; §R46: ni la misma persona agradecida otra vez, ni la misma corrección). Da id, autor, texto y por qué sirve.
${BASE}`, { label: 'comentarios', phase: 'Datos' }),
  () => agent(`NOTICIAS. Primero decide si el canal es de actualidad según §R49 (LoL, Warcraft, CoD, T Menos Cero, LogIA, Edsonxn, Juchipila… sí; lore/historia/ciencia no). Si NO lo es, responde «no aplica» y por qué en una línea. Si lo es: busca en la web (búsqueda estándar; ampliada solo si sale flaco) las noticias del nicho de los últimos 3 días con FECHA exacta y fuente oficial (blog del juego, cuenta oficial, prensa); para cada una: fecha, edad en días a ${A.hoy}, por qué tendría vistas, y si ya la cubrió algún competidor. Lo de 4+ días solo como dato secundario. Sin noticia buena → 2 temas de polémica o personaje atemporal con referencia.
${BASE}`, { label: 'noticias', phase: 'Datos' }),
])

phase('Cruce')
const cruce = await agent(`CRUZA los datos y ESCRIBE la fórmula. Gana el tema con señal fuera Y encaje con lo que ya nos funciona (público, búsquedas, duración buena). Escribe/actualiza en canales/formula/${A.alias}.md la sección «FÓRMULA VIGENTE — investigación del ${A.hoy}» (no borres las anteriores: déjalas abajo como historial): tabla de lo nuestro, lo de fuera con enlace y ×, la fórmula del cruce, «Evitar», comentarios a usar/corregir y la hipótesis siguiente. Luego propone ${A.tema ? 'el ÁNGULO, 3 títulos y la duración para el tema del usuario (y si los datos van en contra, la alternativa con números)' : '3 TEMAS'}: cada uno con referencia NUESTRA y de FUERA con su ×, la UNA variable que cambia, duración recomendada, 2-3 títulos que cumplan §R08 (40-55 caracteres, sin paréntesis/corchetes/|/emoji, clave y número al inicio, 1-2 palabras en MAYÚSCULAS), y si es noticia: fecha y edad (≤ 3 días). Si son listas de secretos/mitos, aplica el filtro «¿lo sabía el jugador normal?» (§R46).
${BASE}
DATOS (JSON): ${JSON.stringify(datos.map((d, i) => ({ fuente: ['nuestro', 'mundo', 'comentarios', 'noticias'][i], informe: d || 'SIN DATOS (el agente falló)' })))}`,
  { label: 'cruce', phase: 'Cruce' })

phase('Verificación')
const VER = { type: 'object', properties: {
  problemas: { type: 'array', items: { type: 'object', properties: { tema: { type: 'string' }, detalle: { type: 'string' }, arreglo: { type: 'string' } }, required: ['tema', 'detalle', 'arreglo'] } },
  veredicto: { type: 'string' } }, required: ['problemas', 'veredicto'] }
const lentes = [
  'CIFRAS Y FUENTES: comprueba cada número (×, vistas, duración, fechas) contra la salida real de las herramientas o la página enlazada; marca lo inventado, redondeado de más o sin fuente. Abre los enlaces de fuera.',
  'REGLAS: noticias ≤ 3 días a la fecha de hoy (§R49), títulos según §R08, secretos/mitos que el jugador normal NO sabía (§R46), comentarios no usados antes (§R46, corre `python fab.py yt comentarios` o mira las marcas ✗), tema que no repite un video nuestro reciente, y que la fórmula escrita en canales/formula/<alias>.md tenga la fecha y las partes pedidas.',
]
const verifs = await parallel(lentes.map((l, i) => () => agent(`Eres un verificador ESCÉPTICO de una investigación de video: tu trabajo es encontrar lo que está mal, no confirmar. ${l}
${BASE}
PROPUESTA A VERIFICAR: ${cruce}`, { label: `verificar:${['cifras', 'reglas'][i]}`, phase: 'Verificación', schema: VER })))
const probs = verifs.filter(Boolean).flatMap(v => v.problemas)
log(`Verificación: ${probs.length} problema(s)`)
if (!probs.length) return { propuesta: cruce, verificacion: verifs }

phase('Ajuste')
const ajustada = await agent(`Corrige la propuesta y la sección FÓRMULA VIGENTE de canales/formula/${A.alias}.md según estos problemas (comprueba cada uno antes; si uno es falso, dilo y no lo apliques). Devuelve la propuesta final completa (temas o ángulo, referencias con ×, títulos, duración, comentarios a usar) lista para enseñársela al usuario.
${BASE}
PROPUESTA: ${cruce}
PROBLEMAS: ${JSON.stringify(probs)}`, { label: 'ajustar', phase: 'Ajuste' })
return { propuesta: ajustada, verificacion: verifs }
