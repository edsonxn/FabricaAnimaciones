export const meta = {
  name: 'revisar-antes-de-render',
  description: 'Revisión LIGERA antes del render del MASTER (4-dic): 3 lentes en Sonnet, solo lo que notaría el espectador (dato/imagen/clip equivocado, cara tapada, protagonista que no sale, sonido nombrado, comentario repetido); sin acabados ni papeleo',
  whenToUse: 'APAGADO 4-dic-2026 (RGC §R52): NO lanzar por tu cuenta; solo si el usuario lo pide por nombre. En su lugar: `fab.py <v> chequeo` (con detectores de negro/congelado/franjas + hoja). Antes: Con efectos.py listo y antes de `fab.py <v> video`/`final`, cualquier canal; args = {video}',
  phases: [
    { title: 'Lentes', detail: '3 revisiones en Sonnet; cada una comprueba su evidencia antes de reportar', model: 'sonnet' },
  ],
}

// Uso: Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/revisar-antes-de-render.js', args: {video: 'wow_bandas_9dic'}})
// Devuelve los hallazgos con su arreglo; el hilo principal arregla.
// 4-dic-2026 (RGC §R52, decisión por consumo): antes eran 6 lentes + 6 verificadores en Opus (≈ 12 agentes, 45-55 min,
// 40-66 hallazgos por video, más de la mitad acabados finos o papeleo). Ahora: 3 lentes en Sonnet, sin verificador aparte,
// solo 'bloquea'/'importante' y como máximo 12 por lente.
const A = args || {}
if (!A.video) throw new Error('Falta args.video')
const R = 'C:/FabricaAnimaciones'
const V = `${R}/videos/${A.video}`
const BASE = `Proyecto ${R} (escribe en español). Video ${V}: guion.py, efectos.py, ESTADO.md, previews/ (fx_NN.jpg de \`FAB_FX_FINAL=1 fab.py ${A.video} fx hoja\`, pegatinas_check*.jpg), pegatinas/ (+ _fuentes), medios/ (+ fuentes.json), youtube.json, voz/ (tiempos). El canal y su estilo salen de ESTADO.md y de la tabla de CLAUDE.md.
SOLO LECTURA: no edites nada del video ni del núcleo; puedes escribir recortes en ${V}/previews/revision/. No corras render/video/final/fx hoja, ni nada con GPU (voz, whisper, navegador), no mates procesos python, no hagas commits. Imágenes a 320-640 px.
CRITERIO DEL USUARIO (4-dic): «no hay que ser tan perfeccionistas con errores básicos». Reporta SOLO lo que un espectador del canal notaría o le haría desconfiar del video. Antes de reportar algo, ábrelo tú mismo (cuadro, archivo, fuente): si no lo puedes demostrar, no lo reportes.
NO REPORTES (aunque rompa una regla al pie de la letra): desfases de imagen menores de ~1,5 s, fundidos o rótulos que entran/salen unas décimas antes o después, negros < 0,3 s, tamaños/colores/acabados de árboles, modelos o rótulos, niveles finos de audio, hojas de revisión o promesas.md desactualizadas, ESTADO.md o logs desactualizados, gustos.
Máximo 12 hallazgos, los más graves primero. Cada uno: segundo o escena, regla (RGC §Rnn), evidencia concreta y el arreglo propuesto.`

const HALL = { type: 'object', properties: { hallazgos: { type: 'array', items: { type: 'object', properties: {
  donde: { type: 'string' }, regla: { type: 'string' }, evidencia: { type: 'string' }, arreglo: { type: 'string' }, gravedad: { type: 'string', enum: ['bloquea', 'importante'] } },
  required: ['donde', 'regla', 'evidencia', 'arreglo', 'gravedad'] } }, revisado: { type: 'string', description: 'qué se revisó y qué no se pudo revisar' } },
  required: ['hallazgos', 'revisado'] }

const LENTES = [
  { k: 'material', e: 'medium', p: 'MATERIAL EQUIVOCADO (RGC §R32, §R44, §R04-3): (1) cada pegatina/foto/cara es de QUIEN o LO QUE se nombra, comprobado contra su fuente (_fuentes, infobox de la wiki): persona, versión (juego vs serie, beta vs final), lugar, fecha o cifra escrita en la imagen; (2) ningún clip de OTRO juego, otra entrega u otro momento distinto del que cuenta la voz (mira el título del video de origen en fuentes.json y un cuadro); (3) personajes en tarjeta con la CARA visible y sin rótulos o tarjetas encima de la cara (revisa previews/fx_*.jpg).' },
  { k: 'se_ve', e: 'medium', p: 'LO PRINCIPAL SE VE (RGC §R34, §R35, versión ligera): por cada punto/puesto del guion, el PROTAGONISTA (personaje, jefe, lugar u objeto central) aparece reconocible, con la cara si es personaje, en algún momento de su tramo, y el SUCESO CENTRAL del punto se ve (clip, captura o Flow marcado RECREACIÓN), no solo texto. NO revises cada frase ni la sincronía al segundo: solo protagonistas y sucesos centrales que no aparecen en todo su tramo.' },
  { k: 'oido_y_reglas', e: 'low', p: `AUTOMÁTICOS Y OÍDO: corre \`python fab.py ${A.video} chequeo\`, \`python fab.py yt repetidos ${A.video}\` y, si hay voz, \`python nucleo/idioma_voz.py ${A.video}\`. Reporta solo: comentario o persona ya usados en otro video (§R46), frase en otro idioma (§R21), la voz manda escuchar una cita o nombra un sonido y no hay SFX/ambiente_por/pausa que lo haga sonar (§R17, §R04-10), bloque de comentarios > 30 s o pegado a Overgear (§R50), clip con subtítulos del juego legibles o barras negras que el chequeo marque (§R13), y tomas 3D de atlas/tomas/_lista.json sin su mp4 legible en atlas/render/ (ffprobe). ADEMÁS, para no re-renderizar después: corre sobre CADA medios/scene-*.mp4 (a 320 px) \`blackdetect=d=0.3\`, \`freezedetect=n=-60dB:d=1.5\` y \`cropdetect\` en 3 puntos, y reporta los clips con negro, imagen congelada, barras o banda negra grande DENTRO del tramo que se usa (clip_s/desde de fuentes.json o efectos.py); mira 2 cuadros de cada clip marcado antes de reportarlo. Ignora el resto de avisos del chequeo.` },
]

phase('Lentes')
const todo = (await parallel(LENTES.map(l => () =>
  agent(`Revisa el video desde esta lente. ${l.p}
${BASE}`, { label: `lente:${l.k}`, phase: 'Lentes', schema: HALL, model: 'sonnet', effort: l.e })
    .then(r => ({ lente: l.k, confirmados: r ? r.hallazgos.slice(0, 12) : [], revisado: r ? r.revisado : 'falló' }))))).filter(Boolean)

const conf = todo.flatMap(l => l.confirmados.map(h => ({ lente: l.lente, ...h })))
conf.sort((a, b) => (a.gravedad === 'bloquea' ? 0 : 1) - (b.gravedad === 'bloquea' ? 0 : 1))
log(`${conf.length} hallazgo(s) · ${conf.filter(h => h.gravedad === 'bloquea').length} bloquean`)
return { confirmados: conf, cobertura: todo.map(l => ({ lente: l.lente, revisado: l.revisado })) }
