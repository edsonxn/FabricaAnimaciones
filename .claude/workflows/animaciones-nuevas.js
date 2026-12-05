export const meta = {
  name: 'animaciones-nuevas',
  description: 'R48: ≥ 3 animaciones NUEVAS por video: buscar los momentos del guion donde una animación cuenta mejor el dato, proponer diseños en paralelo, juez anti-repetición y programarlas en el kit del canal',
  whenToUse: 'APAGADO 4-dic-2026 (RGC §R52): NO lanzar por tu cuenta; solo si el usuario lo pide por nombre. En su lugar: el hilo principal (≥ 3 animaciones nuevas, §R48). Antes: Al planear los efectos de un video (antes de fx), cualquier canal; args = {video, alias, n?}',
  phases: [
    { title: 'Momentos', detail: 'dónde del guion hace falta una forma nueva de mostrar el dato' },
    { title: 'Propuestas', detail: 'un diseñador por momento' },
    { title: 'Juez', detail: 'elige ≥ n que no repitan el kit ni los 2 videos anteriores del canal' },
    { title: 'Programar', detail: 'funciones reutilizables en el kit del canal + cuadro de prueba' },
  ],
}

// Uso: Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/animaciones-nuevas.js', args: {video: 'wow_bandas_9dic', alias: 'cronicas_warcraft', n: 3}})
// Devuelve las funciones nuevas y dónde llamarlas; el hilo principal las coloca en efectos.py y revisa con FAB_FX_FINAL=1 fx hoja.
const A = args || {}
if (!A.video || !A.alias) throw new Error('Faltan args: {video, alias, n?}')
const N = A.n || 3
const R = 'C:/FabricaAnimaciones'
const V = `${R}/videos/${A.video}`
const BASE = `Proyecto ${R} (escribe en español). Video ${V} (guion.py, efectos.py si ya existe, ESTADO.md), canal ${A.alias} (canales/${A.alias}.json; su estilo y kit están en la tabla «Estilo por canal» de CLAUDE.md y en el doc de estilo que cita). Reglas: RGC §R48 (≥ 3 animaciones NUEVAS, mismo acabado del kit y paleta del canal, reciclar poco: nunca idénticas a los 2 videos anteriores del canal; mezclar con clips reales, no más de ~20 s seguidos de MG en canales SECUENCIA YT), §R04 (regla de oro: lo que dice la voz se ve en ese momento), §R44 (caras en tarjetas). Banco de ideas: docs/estilo_mg_docu.md § «Banco de ideas». Para saber qué existe: el catálogo del doc de estilo del canal, las funciones del kit (nucleo/mg_*.py del canal) y la sección «## Animaciones nuevas» de los ESTADO.md de los 2 videos anteriores del canal (ver canales/${A.alias}.json → publicados o videos/<prefijo>_* por fecha).
Imágenes reducidas (≤ 640 px). No toques efectos.py ni guion.py, no renderices el video, no mates procesos python, no hagas commits.`

phase('Momentos')
const MOM = { type: 'object', properties: { momentos: { type: 'array', items: { type: 'object', properties: {
  clave: { type: 'string', description: 'id corto' }, segundo_o_escena: { type: 'string' }, frase: { type: 'string' },
  dato: { type: 'string', description: 'qué información hay que presentar' }, que_hay_hoy: { type: 'string', description: 'qué animación del kit se usaría hoy y por qué se queda corta' } },
  required: ['clave', 'segundo_o_escena', 'frase', 'dato', 'que_hay_hoy'] } }, kit_existente: { type: 'string' }, previos: { type: 'string' } },
  required: ['momentos', 'kit_existente', 'previos'] }
const mom = await agent(`Lee el guion completo del video y el kit del canal. Elige ${Math.max(N * 2, 6)} MOMENTOS del guion (repartidos desde el gancho hasta el cierre) donde hay un dato, comparación, proceso, lugar, cita o conteo que una animación NUEVA contaría mejor que lo que ya hay en el kit. Resume además qué animaciones tiene el kit (nombres de función) y cuáles salieron en los 2 videos anteriores del canal.
${BASE}`, { label: 'momentos', phase: 'Momentos', schema: MOM })
if (!mom || !mom.momentos.length) return { error: 'sin momentos' }

phase('Propuestas')
const PROP = { type: 'object', properties: {
  nombre: { type: 'string' }, concepto: { type: 'string', description: 'qué se ve, cuadro a cuadro, y por qué cuenta mejor el dato' },
  firma: { type: 'string', description: 'firma de la función propuesta para el kit del canal (args, duración, anclas)' },
  paleta_acabado: { type: 'string' }, por_que_es_nueva: { type: 'string', description: 'en qué se distingue de lo que ya hay en el kit y en los 2 videos anteriores' } },
  required: ['nombre', 'concepto', 'firma', 'paleta_acabado', 'por_que_es_nueva'] }
const props = await parallel(mom.momentos.map(m => () => agent(`Diseña UNA animación NUEVA para este momento del video (no la programes todavía). Debe nacer del dato, con el acabado del kit del canal (sombras, brillo, entradas con rebote, cámara) y su paleta, y no parecerse a ninguna del kit ni de los 2 videos anteriores (lista abajo). Piensa en cómo lo mostraría un documental de primer nivel.
${BASE}
MOMENTO: ${JSON.stringify(m)}
KIT EXISTENTE: ${mom.kit_existente}
EN LOS 2 VIDEOS ANTERIORES: ${mom.previos}`, { label: `proponer:${m.clave}`, phase: 'Propuestas', schema: PROP }).then(p => p && { momento: m, ...p })))
const validas = props.filter(Boolean)

phase('Juez')
const JUEZ = { type: 'object', properties: { elegidas: { type: 'array', items: { type: 'object', properties: {
  nombre: { type: 'string' }, momento: { type: 'string' }, mejoras: { type: 'string', description: 'ajustes al diseño antes de programarlo' } },
  required: ['nombre', 'momento', 'mejoras'] } }, descartadas: { type: 'string' } }, required: ['elegidas', 'descartadas'] }
const juez = await agent(`Eres el JUEZ. De estas propuestas elige al menos ${N} (más si de verdad suman) que: cuenten mejor su dato, no se repitan entre sí ni con el kit ni con los 2 videos anteriores, estén repartidas por el video y respeten la paleta del canal. Di qué mejorar en cada una antes de programarla y por qué descartas las demás.
${BASE}
PROPUESTAS: ${JSON.stringify(validas)}
KIT EXISTENTE: ${mom.kit_existente}
EN LOS 2 VIDEOS ANTERIORES: ${mom.previos}`, { label: 'juez', phase: 'Juez', schema: JUEZ })
const elegidas = (juez?.elegidas || []).map(e => ({ ...e, diseno: validas.find(p => p.nombre === e.nombre) }))
if (!elegidas.length) return { error: 'el juez no eligió ninguna', propuestas: validas }

phase('Programar')
const prog = await agent(`Programa estas ${elegidas.length} animaciones NUEVAS como funciones reutilizables en el KIT DEL CANAL (el módulo nucleo/mg_*.py que usa este canal; si no está claro cuál, el del doc de estilo del canal), siguiendo exactamente el patrón y el acabado de las funciones que ya tiene ese módulo. Para cada una: (1) la función con docstring en español; (2) un cuadro de prueba en ${V}/previews/anim_nueva_<nombre>.jpg generado llamando a la función directamente (script de prueba en la carpeta del video, no el render del video) y MÍRALO a 640 px: texto encima de casillas, cortado por el borde, caras visibles, nada borroso; corrige hasta que se vea bien; (3) agrégala al catálogo del doc de estilo del canal y a «## Animaciones nuevas» del ${V}/ESTADO.md (nombre, función, en qué segundo/escena va). No toques efectos.py: devuelve para cada una la llamada exacta que hay que poner en efectos.py y en qué momento del guion.
${BASE}
ELEGIDAS: ${JSON.stringify(elegidas)}`, { label: 'programar', phase: 'Programar' })
return { elegidas, programacion: prog, descartadas: juez.descartadas }
