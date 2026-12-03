export const meta = {
  name: 'revisar-master',
  description: 'Revisión del MASTER terminado antes de subir: citas de audio con Whisper sobre la mezcla FINAL (+ citas_audio.mp3), promesas visuales en cuadros del MASTER, sonidos nombrados, y datos de publicación; cada hallazgo verificado',
  whenToUse: 'Tras `fab.py <v> final` + `verificar` y antes de `yt subir`, cualquier canal; args = {video}',
  phases: [
    { title: 'Lentes', detail: 'audio · imagen · publicación' },
    { title: 'Verificación', detail: 'un escéptico por lente' },
  ],
}

// Uso: Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/revisar-master.js', args: {video: 'wow_bandas_9dic'}})
const A = args || {}
if (!A.video) throw new Error('Falta args.video')
const R = 'C:/FabricaAnimaciones'
const V = `${R}/videos/${A.video}`
const BASE = `Proyecto ${R} (escribe en español). Video ${V}: MASTER en salida/*_MASTER.mp4 (+ .srt), guion.py, efectos.py, promesas.md, youtube.json, ESTADO.md, audio/.
No edites guion.py, efectos.py ni el MASTER; puedes escribir en ${V}/previews/ (cuadros, mp3 de revisión, notas). No mates procesos python, no hagas commits, no subas nada. Imágenes reducidas (≤ 640 px).
Cada hallazgo: segundo, regla (RGC §Rnn), evidencia (cuadro, medición, comando) y arreglo.`

const HALL = { type: 'object', properties: { hallazgos: { type: 'array', items: { type: 'object', properties: {
  donde: { type: 'string' }, regla: { type: 'string' }, evidencia: { type: 'string' }, arreglo: { type: 'string' }, gravedad: { type: 'string', enum: ['bloquea', 'importante', 'menor'] } },
  required: ['donde', 'regla', 'evidencia', 'arreglo', 'gravedad'] } }, revisado: { type: 'string' }, archivos: { type: 'string', description: 'archivos de revisión generados (p. ej. previews/citas_audio.mp3)' } },
  required: ['hallazgos', 'revisado', 'archivos'] }

const LENTES = [
  { k: 'audio', p: `CITAS Y SONIDOS EN LA MEZCLA FINAL (RGC §R04-10, §R17): busca en el guion toda frase que manda escuchar («escucha», «oye», «dice», «suena así», «grita», cita en otro idioma) o que nombra un sonido, y los beats con ambiente_por alto. Para cada uno extrae ESE tramo del audio del MASTER (ffmpeg, no de la pista suelta), pásalo por Whisper y mide el nivel de la cita contra la música (dB): debe entenderse, con la música agachada y sin la voz encima. Junta todos los tramos en ${V}/previews/citas_audio.mp3 (con 0,5 s de silencio entre ellos). Whisper usa la GPU: antes comprueba que no corre ningún render/voz de la fábrica (lista los procesos python con su línea de comandos; NO mates ninguno; si hay uno, espera a que acabe).` },
  { k: 'imagen', p: `PROMESAS EN EL MASTER (RGC §R33, §R34, §R44): para cada promesa de promesas.md (y cada frase que nombra algo concreto) saca el cuadro de ESE segundo del MASTER (ffmpeg -ss) a ${V}/previews/master/ y míralo: ¿se ve lo prometido, nítido, con la cara si es personaje, sin texto cortado ni encimado, sin subtítulos quemados (§R13)? Revisa además el primer minuto cada ~3 s (gancho) y los cambios de tramo 3D/clip (cortes negros, saltos).` },
  { k: 'publicacion', p: `PUBLICACIÓN: corre \`python fab.py ${A.video} verificar\` y explica su salida; youtube.json: título según §R08 (40-55 caracteres, sin paréntesis/corchetes/|/emoji, clave y número al inicio), descripción, capítulos dentro de la duración REAL del MASTER (ffprobe) y en orden, promo a otro canal propio al final y en descripción (§R06), patrocinio según su brief si lo hay, miniatura en salida/ (Flow, §R14), hueco de publicación según \`horario\` de canales/<alias>.json sin otro video del mismo canal ese día (§R24), y si el canal es "monetizado": true, recordar el paso de Studio (§R07). Duración, resolución 1080p y .srt presentes.` },
]

const lentes = await pipeline(LENTES,
  l => agent(`Revisa el MASTER desde esta lente. ${l.p}
${BASE}`, { label: `lente:${l.k}`, phase: 'Lentes', schema: HALL }),
  (r, l) => !r || !r.hallazgos.length ? { lente: l.k, confirmados: [], revisado: r ? r.revisado : 'falló', archivos: r ? r.archivos : '' } :
    agent(`Eres un verificador ESCÉPTICO. Intenta REFUTAR cada hallazgo comprobando tú mismo la evidencia (vuelve a sacar el cuadro o el tramo de audio). Quédate solo con los que se sostienen.
${BASE}
LENTE: ${l.p}
HALLAZGOS: ${JSON.stringify(r.hallazgos)}`, { label: `verificar:${l.k}`, phase: 'Verificación', schema: HALL })
      .then(v => ({ lente: l.k, confirmados: v ? v.hallazgos : r.hallazgos, revisado: r.revisado, archivos: r.archivos, sin_verificar: !v })))

const todo = lentes.filter(Boolean)
const conf = todo.flatMap(l => l.confirmados.map(h => ({ lente: l.lente, ...h })))
const orden = { bloquea: 0, importante: 1, menor: 2 }
conf.sort((a, b) => orden[a.gravedad] - orden[b.gravedad])
log(`${conf.length} hallazgo(s) confirmados · ${conf.filter(h => h.gravedad === 'bloquea').length} bloquean la subida`)
return { confirmados: conf, cobertura: todo.map(l => ({ lente: l.lente, revisado: l.revisado, archivos: l.archivos, sin_verificar: !!l.sin_verificar })) }
