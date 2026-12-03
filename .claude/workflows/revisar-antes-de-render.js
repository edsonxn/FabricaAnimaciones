export const meta = {
  name: 'revisar-antes-de-render',
  description: 'Revisión del video ANTES del render del MASTER, por varias lentes en paralelo (promesas visuales, identidad de imágenes y caras, todo lo nombrado se ve, comentarios, voz/sonido/título, chequeos automáticos, tomas 3D), cada hallazgo verificado con escepticismo',
  whenToUse: 'Con efectos.py listo y antes de `fab.py <v> video`/`final`, cualquier canal; args = {video}',
  phases: [
    { title: 'Lentes', detail: 'una revisión por tipo de regla' },
    { title: 'Verificación', detail: 'un escéptico por lente intenta refutar cada hallazgo' },
  ],
}

// Uso: Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/revisar-antes-de-render.js', args: {video: 'wow_bandas_9dic'}})
// Devuelve los hallazgos CONFIRMADOS con su arreglo; el hilo principal arregla y vuelve a correr chequeo / fx hoja.
const A = args || {}
if (!A.video) throw new Error('Falta args.video')
const R = 'C:/FabricaAnimaciones'
const V = `${R}/videos/${A.video}`
const BASE = `Proyecto ${R} (escribe en español). Video ${V}: guion.py, efectos.py, ESTADO.md, promesas.md, previews/ (promesas_NN.jpg, fx_NN.jpg de \`FAB_FX_FINAL=1 fab.py ${A.video} fx hoja\`, pegatinas_check*.jpg), pegatinas/, medios/, youtube.json, voz/ (tiempos). El canal y su estilo salen de ESTADO.md y de la tabla de CLAUDE.md.
SOLO LECTURA: no edites nada del video ni del núcleo; puedes escribir notas/recortes en ${V}/previews/revision/. No corras render/video/final/fx hoja, ni nada con GPU (voz, whisper, navegador), no mates procesos python, no hagas commits. Imágenes reducidas (≤ 640 px).
Cada hallazgo: segundo o escena, qué regla rompe (RGC §Rnn), evidencia concreta (archivo:línea, cuadro, comando) y el arreglo propuesto. No reportes gustos.`

const HALL = { type: 'object', properties: { hallazgos: { type: 'array', items: { type: 'object', properties: {
  donde: { type: 'string' }, regla: { type: 'string' }, evidencia: { type: 'string' }, arreglo: { type: 'string' }, gravedad: { type: 'string', enum: ['bloquea', 'importante', 'menor'] } },
  required: ['donde', 'regla', 'evidencia', 'arreglo', 'gravedad'] } }, revisado: { type: 'string', description: 'qué se revisó y qué no se pudo revisar' } },
  required: ['hallazgos', 'revisado'] }

const LENTES = [
  { k: 'promesas', p: 'PROMESAS VISUALES (RGC §R33, §R04-2): toda frase del guion que describe algo que el espectador debería ver. Compara contra promesas.md y los cuadros previews/promesas_*.jpg y fx_*.jpg de ese segundo: ¿se ve de verdad? Busca también frases que NO están en promesas.md y deberían.' },
  { k: 'identidad', p: 'IDENTIDAD DE IMÁGENES Y CARAS (RGC §R32, §R44): cada pegatina/foto/ícono es de lo que se nombra, comprobado contra su fuente (infobox de la wiki por web: especie, juego, desambiguación); revisa previews/pegatinas_check*.jpg; personajes en tarjeta con la CARA visible; mapas originales con ícono en cada punto; ningún clip o imagen de otro juego/tema (§R04-3).' },
  { k: 'nombrado', p: 'TODO LO NOMBRADO SE VE (RGC §R34, §R35, §R36): personaje, objeto, lugar o paso que la voz nombra = clip o captura nítida o pegatina GRANDE en ese segundo; hechizos/efectos se ven FUNCIONANDO; sucesos importantes en movimiento (clip real o Flow marcado RECREACIÓN). Cruza el guion (con tiempos de voz/) contra efectos.py y los beats/medios.' },
  { k: 'comentarios', p: 'COMENTARIOS (RGC §R46, §R18, §R50): corre `python fab.py yt repetidos ' + A.video + '` y revisa: ningún comentario/corrección/persona repetida de otro video, ≥ 4 agradecimientos con algo dentro, 2-3 críticas con contraburla del comentario (no de la persona), ≤ 10 días, nada de «antes de seguir»/«otra tanda», «todos se leen» solo en el cierre, bloque ≤ 25 s con gancho, nunca pegado a Overgear.' },
  { k: 'voz_titulo', p: 'VOZ, SONIDO Y PUBLICACIÓN: corre `python nucleo/idioma_voz.py ' + A.video + '` si hay voz (§R21); la voz no cita fuentes (§R22); si la voz nombra un sonido, ese sonido está puesto (SFX/ambiente_por/pausa; §R17); citas de audio original con su beat y ambiente_por (§R04-10); título y descripción en youtube.json según §R08 y §R06 (promo al final), Overgear según su brief si aplica; capítulos dentro de la duración real.' },
  { k: 'automaticos', p: 'CHEQUEOS AUTOMÁTICOS: corre `python fab.py ' + A.video + ' chequeo` y `python fab.py ' + A.video + ' fx --seco` y explica cada aviso real (densidad, voz ↔ imagen, clip de otro juego, variedad de pegatinas, ≥ 3 animaciones nuevas anotadas en ESTADO.md § «Animaciones nuevas» — §R48). Si existe ' + V + '/atlas/tomas/, corre `python nucleo/atlas3d/chequeo.py ' + V + '/atlas/tomas --previos videos/_kit_atlas3d` (si el script existe) y revisa que cada toma 3D listada en atlas/tomas/_lista.json tenga su mp4 en atlas/render/ legible (ffprobe).' },
]

const lentes = await pipeline(LENTES,
  l => agent(`Revisa el video desde esta lente. ${l.p}
${BASE}`, { label: `lente:${l.k}`, phase: 'Lentes', schema: HALL }),
  (r, l) => !r || !r.hallazgos.length ? { lente: l.k, confirmados: [], revisado: r ? r.revisado : 'falló' } :
    agent(`Eres un verificador ESCÉPTICO. Intenta REFUTAR cada uno de estos hallazgos abriendo tú mismo la evidencia (archivo, cuadro, comando). Quédate solo con los que de verdad se sostienen; si dudas, refutado. Devuelve los confirmados (puedes afinar su arreglo).
${BASE}
LENTE: ${l.p}
HALLAZGOS: ${JSON.stringify(r.hallazgos)}`, { label: `verificar:${l.k}`, phase: 'Verificación', schema: HALL })
      .then(v => ({ lente: l.k, confirmados: v ? v.hallazgos : r.hallazgos, revisado: r.revisado, sin_verificar: !v })))

const todo = lentes.filter(Boolean)
const conf = todo.flatMap(l => l.confirmados.map(h => ({ lente: l.lente, ...h })))
const orden = { bloquea: 0, importante: 1, menor: 2 }
conf.sort((a, b) => orden[a.gravedad] - orden[b.gravedad])
log(`${conf.length} hallazgo(s) confirmados · ${conf.filter(h => h.gravedad === 'bloquea').length} bloquean`)
return { confirmados: conf, cobertura: todo.map(l => ({ lente: l.lente, revisado: l.revisado, sin_verificar: !!l.sin_verificar })) }
