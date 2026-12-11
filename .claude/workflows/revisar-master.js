export const meta = {
  name: 'revisar-master',
  description: 'Revisión LIGERA del MASTER antes de subir (4-dic): 3 lentes en Opus: negros/congelados/barras/cosas ajenas detectados con ffmpeg, citas y sonidos nombrados con Whisper sobre la mezcla FINAL (+ citas_audio.mp3), y datos de publicación',
  whenToUse: 'APAGADO 4-dic-2026 (RGC §R52): NO lanzar por tu cuenta; solo si el usuario lo pide por nombre. En su lugar: `fab.py <v> verificar` (corre detectores --master + hoja) y la revisión final del hilo en esfuerzo extra. Antes: args = {video, parte?}. parte "adelantado" = audio + publicación, en cuanto hay mezcla (audio/final.wav) y MIENTRAS se renderiza; parte "imagen" = solo imagen, al salir el MASTER; sin parte = las tres tras `final` + `verificar`',
  phases: [
    { title: 'Lentes', detail: 'imagen · audio · publicación, en Opus; cada una comprueba su evidencia', model: 'opus' },
  ],
}

// Uso: Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/revisar-master.js', args: {video: 'wow_bandas_9dic'}})
// 4-dic-2026 (RGC §R52, decisión por consumo): antes 3 lentes + 3 verificadores en Opus (27-85 min). Ahora 3 lentes en
// Opus (8-dic: nunca Sonnet) sin verificador aparte; la imagen arranca con detectores de ffmpeg y no repite la revisión de promesas (ya se hizo
// antes del render); solo 'bloquea'/'importante', máximo 12 por lente.
// 4-dic (tiempo): audio y publicación no necesitan el MASTER → se adelantan durante el render; tras el MASTER solo queda
// la imagen (≈ 1/3 del flujo) en el camino a la subida.
const A = args || {}
if (!A.video) throw new Error('Falta args.video')
const PARTE = A.parte || 'todo'
if (!['todo', 'adelantado', 'imagen'].includes(PARTE)) throw new Error('args.parte = adelantado | imagen (o nada)')
const R = 'C:/FabricaAnimaciones'
const V = `${R}/videos/${A.video}`
const BASE = `Proyecto ${R} (escribe en español). Video ${V}: MASTER en salida/*_MASTER.mp4 (+ .srt), guion.py, efectos.py, youtube.json, ESTADO.md, audio/.
No edites guion.py, efectos.py ni el MASTER; puedes escribir en ${V}/previews/ (cuadros, mp3 de revisión, notas). No mates procesos python, no hagas commits, no subas nada. Imágenes a 320-640 px.
CRITERIO DEL USUARIO (4-dic): «no hay que ser tan perfeccionistas con errores básicos». Reporta SOLO lo que el espectador notaría o lo que haría fallar la subida. Compruébalo tú mismo antes de reportarlo. NO reportes: negros < 0,3 s, fundidos de décimas, acabados de modelos/árboles/rótulos, niveles finos, archivos o registros internos desactualizados, gustos.
Máximo 12 hallazgos, los más graves primero. Cada uno: segundo, regla (RGC §Rnn), evidencia (cuadro, medición, comando) y arreglo.`

const HALL = { type: 'object', properties: { hallazgos: { type: 'array', items: { type: 'object', properties: {
  donde: { type: 'string' }, regla: { type: 'string' }, evidencia: { type: 'string' }, arreglo: { type: 'string' }, gravedad: { type: 'string', enum: ['bloquea', 'importante'] } },
  required: ['donde', 'regla', 'evidencia', 'arreglo', 'gravedad'] } }, revisado: { type: 'string' }, archivos: { type: 'string', description: 'archivos de revisión generados (p. ej. previews/citas_audio.mp3)' } },
  required: ['hallazgos', 'revisado', 'archivos'] }

const TODAS = [
  { k: 'imagen', e: 'medium', p: `IMAGEN DEL MASTER (RGC §R13, §R44, §R04-3): primero los detectores sobre el MASTER a 640 px: \`blackdetect=d=0.3\`, \`freezedetect=n=-60dB:d=1.5\` y \`cropdetect\` muestreado (barras negras o bandas grandes). Mira el cuadro de cada detección. Después saca 1 cuadro cada 10 s (320 px, en hojas) y busca solo: logo o cara de otro youtuber, nombres de jugadores o puntero del ratón, subtítulos del juego legibles, texto o tarjeta encima de la cara de un personaje, cuadros vacíos o rotos. No repitas la revisión de promesas: ya se hizo antes del render.` },
  { k: 'audio', e: 'medium', p: `CITAS Y SONIDOS EN LA MEZCLA FINAL (RGC §R04-10, §R17): busca en el guion las frases que mandan escuchar («escucha», «oye», «dice», «suena así», «grita», cita en otro idioma) o que nombran un sonido. Para cada una extrae ESE tramo del audio del MASTER (ffmpeg, no de la pista suelta; si el MASTER aún no existe, de ${V}/audio/final.wav, que es la misma mezcla), pásalo por Whisper y comprueba que se entiende por encima de la música. Junta los tramos en ${V}/previews/citas_audio.mp3 (0,5 s de silencio entre ellos). Antes lista los procesos python con su línea de comandos (NO mates ninguno): si corre un render o voz de la fábrica, usa faster-whisper en CPU (modelo small, int8) en vez de la GPU, sin esperar.` },
  { k: 'publicacion', e: 'low', p: `PUBLICACIÓN: corre \`python fab.py ${A.video} verificar\` y reporta solo errores reales. youtube.json: título según §R08 (40-55 caracteres, sin paréntesis/corchetes/|/emoji), .srt presente Y enlazado en youtube.json, capítulos dentro de la duración REAL del MASTER (ffprobe) y en orden, promo a otro canal propio al final y en la descripción (§R06), caracteres invisibles en título/descripción, día y hora del hueco según \`horario\` de canales/<alias>.json sin otro video del mismo canal ese día (§R24, comprueba el día de la semana con Python), y si el canal es "monetizado": true, recordar el paso de Studio (§R07). 1080p. Si el MASTER aún no existe, salta lo que dependa de él (duración real, .srt) y dilo en «revisado».` },
]

const LENTES = TODAS.filter(l => PARTE === 'todo' || (PARTE === 'imagen' ? l.k === 'imagen' : l.k !== 'imagen'))
if (PARTE === 'imagen') LENTES[0] = { ...LENTES[0], p: LENTES[0].p + ` Comprueba además que salida/ tenga el .srt junto al MASTER y que youtube.json lo enlace, y que los capítulos de youtube.json quepan en la duración real del MASTER (ffprobe).` }
log(`Parte: ${PARTE} → ${LENTES.map(l => l.k).join(', ')}`)
phase('Lentes')
const todo = (await parallel(LENTES.map(l => () =>
  agent(`Revisa el MASTER desde esta lente. ${l.p}
${BASE}`, { label: `lente:${l.k}`, phase: 'Lentes', schema: HALL, model: 'opus', effort: l.e })
    .then(r => ({ lente: l.k, confirmados: r ? r.hallazgos.slice(0, 12) : [], revisado: r ? r.revisado : 'falló', archivos: r ? r.archivos : '' }))))).filter(Boolean)

const conf = todo.flatMap(l => l.confirmados.map(h => ({ lente: l.lente, ...h })))
conf.sort((a, b) => (a.gravedad === 'bloquea' ? 0 : 1) - (b.gravedad === 'bloquea' ? 0 : 1))
log(`${conf.length} hallazgo(s) · ${conf.filter(h => h.gravedad === 'bloquea').length} bloquean la subida`)
return { confirmados: conf, cobertura: todo.map(l => ({ lente: l.lente, revisado: l.revisado, archivos: l.archivos })) }
