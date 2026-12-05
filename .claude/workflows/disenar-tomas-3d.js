export const meta = {
  name: 'disenar-tomas-3d',
  description: 'Kit Atlas 3D: un director por cada 2 tomas contiguas dirige la escena frase por frase (estilo Azeroth Mapped Out) y escribe su código; un crítico busca composiciones repetidas; se ajusta lo que rompe reglas',
  whenToUse: 'APAGADO 4-dic-2026 (RGC §R52): NO lanzar por tu cuenta; solo si el usuario lo pide por nombre. En su lugar: el hilo principal en esfuerzo extra. Antes: Al llegar a las tomas 3D de mapa de un video (cualquier canal con mapas de juego); args = {video, tomas:[{id, idea?, actual?}], voz?, previos?, revisor?, porDirector?}',
  phases: [
    { title: 'Diseño', detail: 'un director por cada 2 tomas contiguas: voz → escena + código para atlas/tomas.py' },
    { title: 'Revisión', detail: '(opcional, args.revisor) API del kit, palabras, coordenadas' },
    { title: 'Crítica', detail: 'composiciones repetidas y frases sin imagen' },
    { title: 'Ajuste', detail: 'aplicar las notas «cambiar» del crítico' },
  ],
}

// Uso: Workflow({scriptPath: 'C:/FabricaAnimaciones/.claude/workflows/disenar-tomas-3d.js', args: {
//   video: 'wow_bandas_9dic',
//   tomas: [{id: 'K1', actual: 'K1_kalimdor', idea: 'opcional: idea inicial, el director la mejora o la tira'}, ...],
//   voz: 'opcional: ruta a un .txt con lo que dice la voz en cada toma (segundos)',
//   previos: ['videos/_kit_atlas3d'],   // videos cuyas composiciones NO se repiten
//   revisor: false,                      // true = un revisor por toma (más caro; la integración ya corre chequeo.py y --cuadros)
//   porDirector: 2                       // tomas contiguas por director (4-dic: lee docs y kit UNA vez para las dos; 1 = como antes)
// }})
// Después (hilo principal, NO aquí): pegar el código en videos/<v>/atlas/tomas.py, `PYTHONUTF8=1 python tomas.py`,
// `python nucleo/atlas3d/chequeo.py videos/<v>/atlas/tomas --previos ...`, `render.py ... --cuadros` a 640 px, render una a una.
const A = args || {}
if (!A.video || !Array.isArray(A.tomas) || !A.tomas.length) throw new Error('Faltan args: {video, tomas:[{id, idea?, actual?}]}')
const R = 'C:/FabricaAnimaciones'
const V = `${R}/videos/${A.video}`
const PREVIOS = (A.previos && A.previos.length ? A.previos : ['videos/_kit_atlas3d']).map(p => `${R}/${p.replace(/^\/+/, '')}`)
const SCR = `${V}/atlas/_dirigir`   // carpeta de trabajo de los directores (scripts, recortes, polígonos)

const CONTEXTO = `
LEE PRIMERO (en este orden; son la receta de la calidad que quiere el usuario): ${R}/docs/estilo_atlas3d.md (entrada única del kit: REGLAS DEL USUARIO, MÉTODO DE DIRECCIÓN, DOS MODOS, LISTA DE CONTROL, EJEMPLO TRABAJADO), ${R}/docs/atlas3d_gramatica.md (cómo muestra la referencia cada tipo de frase y variaciones para no repetir), ${R}/docs/atlas3d_capas.md (cada capa y sus parámetros reales), ${R}/docs/atlas3d_flujo.md (mapas originales, preparar.py, helpers de tomas.py, cv2 para contornos reales). Ante cualquier duda manda el código: ${R}/nucleo/atlas3d/atlas.js. Reglas globales: RGC §R51 (kit = base, Claude DIRIGE, nunca reciclar la forma de una escena), §R44 (cara en tarjetas; mapa original con ícono en cada punto), §R34 (todo lo nombrado se ve), §R04-9 (nada de memoria: todo dato visual de su fuente).
VIDEO: ${V} (guion.py, ESTADO.md, atlas/tomas.py con sus helpers y las tomas ya hechas, atlas/papel/, mapas/, efectos.py). ${A.voz ? `Lo que dice la voz en cada toma: ${A.voz}.` : 'Lo que dice la voz en tu tramo: sácalo de los tiempos por palabra del video (mira cómo lo hace atlas/tomas.py con F/E/W y de qué json lee).'} Usa SOLO palabras que existan en esa frase cuando amarres algo a W(frase, palabra).
NO REPETIR composiciones de: las demás tomas de este video y ${PREVIOS.join(', ')}.

TRAMPAS QUE YA PASARON (wow_bandas_9dic, 2-dic; el revisor las encontró, no las repitas):
- ★ OBLIGATORIO: cada toma declara toma(..., estrella="«palabra de la voz» → objeto/acción → principio n.º") (o lista de textos) y la capa improvisada lleva "estrella": True; sin eso chequeo.py da ERROR. Los 8 principios están en docs/estilo_atlas3d.md (sección del ★).
- TIEMPOS: escribe todo en segundos GLOBALES con W()/F(); toma() los pasa a locales (t0, t1, t, abre y las listas de claves). Ninguna clave fuera de [t0, t1] de su toma.
- JS NUEVO: antes de nombrar una capa, \`grep -n "function capa" ${R}/nucleo/atlas3d/atlas.js\`; si el nombre ya existe (u otra toma del mismo lote podría usarlo), ponle un nombre propio de la toma (capaEstandarteK6b…). Solo AGREGAR funciones y su línea de registro; nunca reescribir capas existentes. Sin async si las demás no lo son.
- U14 (3-dic, el usuario): en plano lejano o medio cada losa/zona lleva el MAPA ORIGINAL DE ZONA de la tecla M (mapas/<zona>_4k.jpg, con letras), plano o relieve suave; NUNCA textura de terreno real (minimapa/wow.export, *_3d_alt, ADT) ni relieve real fuerte. El mundo real o el diorama solo al entrar MUY cerca (2-14 s) y de vuelta al mapa M.
- ORDEN DE CAPAS: losas y diorama primero, luego modelos, rutas y banderas, y al final fichas/tarjetas (si no, la losa tapa la ficha).
- NO MENTIR EN PANTALLA: cada cosa va donde de verdad está en el mapa ORIGINAL (mídelo en el mapa, no lo supongas); si la voz dice que algo está en otra zona, no lo dibujes donde cae bonito.
- LETRAS DEL PAPEL: una losa no parte un rótulo original del mapa (mídelo con cv2 sobre el recorte); si lo corta, mueve o recorta el contorno.
- SOMBRAS: un modelo en vuelo lleva su sombra con dy alto y aterriza bajándolo; nunca la mancha pegada al piso mientras vuela.
- DIORAMA: hereda el gris/tinte del papel en ese tramo (si el papel está gris, el diorama también).
- U1/§R48: no más de ~20 s seguidos de 3D sin que la capa 2D o un clip respiren; huecos > 6 s sin nada nuevo = ERROR.
- ANTES DE ENTREGAR: guarda tu toma(...) como JSON de prueba en tu carpeta y córrelo con \`python ${R}/nucleo/atlas3d/chequeo.py <tu.json> --previos ${PREVIOS[0]}\` si puedes armarlo sin tocar el proyecto; si no, repasa a mano su lista (★, huecos, ≤ 3 losas arriba, desenfoque, sin «corte»).

AHORRO DE CONTEXTO: imágenes siempre reducidas (recorte + máx. 640 px); archivos grandes por partes (grep, sed -n). Tu carpeta de trabajo: ${SCR}/<tu_toma>/ (créala; si ya existe, revisa lo que dejó una corrida anterior y reutiliza lo que compruebes).
PROHIBIDO: editar archivos del proyecto (solo tu carpeta de trabajo), correr tomas.py, render.py o cualquier cosa con GPU/navegador, matar procesos python, hacer commits. Responde en español.`

const DISENO = {
  type: 'object',
  properties: {
    tomas_nuevas: { type: 'array', items: { type: 'object', properties: { nombre: { type: 'string' }, t0: { type: 'number' }, t1: { type: 'number' }, modo: { type: 'string' } }, required: ['nombre', 't0', 't1', 'modo'] } },
    direccion: { type: 'array', items: { type: 'object', properties: { segundo: { type: 'number' }, frase: { type: 'string' }, que_se_ve: { type: 'string' } }, required: ['segundo', 'frase', 'que_se_ve'] } },
    improvisaciones: { type: 'array', items: { type: 'string' } },
    codigo_tomas: { type: 'string', description: 'Sección COMPLETA de Python para atlas/tomas.py (de su cabecera # ===== hasta su(s) toma(...)), lista para pegar' },
    codigo_js_nuevo: { type: 'string', description: 'Capas nuevas para atlas.js (function capaXxx(c){...} + línea de registro). Vacío si no hace falta' },
    preparacion: { type: 'string', description: 'Comandos previos (preparar.py diorama ..., descargar mapa de mazmorra, mundo_glb ...). Vacío si nada' },
    efectos_cambios: { type: 'string', description: 'Qué cambiar en efectos.py (_LUGARES, tramos) por nombres/tramos nuevos' },
    borrar: { type: 'array', items: { type: 'string' } },
    riesgos: { type: 'string' },
  },
  required: ['tomas_nuevas', 'direccion', 'improvisaciones', 'codigo_tomas', 'codigo_js_nuevo', 'preparacion', 'efectos_cambios', 'borrar', 'riesgos'],
}
const REVISADO = {
  type: 'object',
  properties: {
    ok: { type: 'boolean' }, problemas: { type: 'array', items: { type: 'string' } },
    codigo_tomas: { type: 'string' }, codigo_js_nuevo: { type: 'string' }, preparacion: { type: 'string' }, efectos_cambios: { type: 'string' },
  },
  required: ['ok', 'problemas', 'codigo_tomas', 'codigo_js_nuevo', 'preparacion', 'efectos_cambios'],
}

// 4-dic-2026 (RGC §R52, consumo): cada director lee docs largos + atlas.js + tomas.py; con un director por cada 2 tomas
// contiguas esa lectura se paga la mitad de veces y las dos tomas vecinas no se repiten entre sí.
const POR = Math.max(1, Math.min(3, A.porDirector || 2))
const grupos = []
for (let i = 0; i < A.tomas.length; i += POR) grupos.push(A.tomas.slice(i, i + POR))
const GRUPO = { type: 'object', properties: { tomas: { type: 'array', items: { type: 'object',
  properties: { id: { type: 'string' }, ...DISENO.properties }, required: ['id', ...DISENO.required] } } }, required: ['tomas'] }
const dirigir = g => agent(`Eres el DIRECTOR de ${g.length > 1 ? `estas ${g.length} tomas contiguas` : 'la toma'} del video ${A.video}: ${g.map(t => `${t.id}${t.actual ? ` (hoy existe como ${t.actual})` : ''}${t.idea ? ` — IDEA INICIAL (tú diriges: mejórala, cámbiala o tírala): ${t.idea}` : ''}`).join(' · ')}. Lee la documentación y el kit UNA vez y dirige cada toma por separado. Diseña cada escena 3D frase por frase según lo que dice la voz y escribe su código, siguiendo el MÉTODO DE DIRECCIÓN de docs/estilo_atlas3d.md: qué debe VER el espectador en cada frase → modo (papel original con letras / diorama del mapa pintado / mundo real de wow.export) → forma REAL desde su fuente (mapa original, contorno con cv2, coordenadas medidas en el mapa) → ≥ 1 improvisación ★ propia nacida de la frase en CADA toma → cámara inclinada y cercana con desenfoque → algo nuevo cada 2-4 s → anclas para la capa 2D.${g.length > 1 ? ' Las tomas de tu grupo NO se repiten entre sí (composición, encuadre, recorrido de cámara, improvisación).' : ''}
${CONTEXTO}
Usa SOLO capas y parámetros que existan en atlas.js; si tu improvisación pide una capa nueva, escríbela completa en codigo_js_nuevo con el patrón de las existentes (sin chocar de nombre con la otra toma de tu grupo). Devuelve en «tomas» un elemento por toma, con su id exacto (${g.map(t => t.id).join(', ')}), su código, preparación, cambios en efectos.py y archivos viejos a borrar.`,
  { label: `dirigir:${g.map(t => t.id).join('+')}`, phase: 'Diseño', schema: GRUPO })
    .then(r => g.map(t => { const d = r && r.tomas.find(x => x.id === t.id); if (!d) return null; const { id, ...resto } = d; return resto }))

const revisar = (d, t) => !d ? null : !A.revisor ? d : agent(`Eres REVISOR del código de la toma ${t.id} de ${A.video}. Abre los archivos reales y comprueba: cada capa/parámetro existe en atlas.js (o en el JS nuevo, que debe ser válido); helpers de tomas.py con su firma real; cada W/F usa claves y palabras que EXISTEN (compruébalo con python); tiempos dentro del tramo; u,v de lo nombrado donde está en su mapa (recorta a 640 px y mira); rutas de archivos existen; reglas (nada de corte lateral genérico, letras del papel intactas, mapa original, ≥ 1 improvisación, todo lo nombrado se ve); nombres no definidos. Devuelve el código corregido completo.
${CONTEXTO}
DISEÑO: ${JSON.stringify(d)}`, { label: `revisar:${t.id}`, phase: 'Revisión', schema: REVISADO }).then(r => r ? { ...d, ...r } : d)   // conserva tomas_nuevas/direccion del director

const porGrupo = await pipeline(grupos, dirigir)
const disenos = porGrupo.flatMap((r, k) => r || grupos[k].map(() => null))
const hechos = A.revisor ? await pipeline(A.tomas, (t, _, i) => revisar(disenos[i], t)) : disenos
const paquete = A.tomas.map((t, i) => ({ id: t.id, v: hechos[i] })).filter(x => x.v)
const faltan = A.tomas.filter((t, i) => !hechos[i]).map(t => t.id)
if (faltan.length) log(`Sin diseño: ${faltan.join(', ')} (repetir solo esas)`)
if (!paquete.length) return { final: [], faltan }

phase('Crítica')
const CRITICA = { type: 'object', properties: {
  notas: { type: 'array', items: { type: 'object', properties: { toma: { type: 'string' }, gravedad: { type: 'string', enum: ['cambiar', 'sugerencia'] }, nota: { type: 'string' } }, required: ['toma', 'gravedad', 'nota'] } },
  resumen: { type: 'string' } }, required: ['notas', 'resumen'] }
const critica = await agent(`Eres el CRÍTICO de dirección de ${A.video}. Con el código de todas las tomas rediseñadas busca: (1) composiciones, encuadres, recorridos de cámara o improvisaciones que se REPITEN entre tomas, con las tomas ya existentes de ${V}/atlas/tomas.py o con ${PREVIOS.join(', ')}; (2) frases de la voz cuyo sujeto no se ve en ese segundo; (3) 3D grande donde no hace falta o papel plano donde la frase pedía 3D; (4) huecos de más de 4 s sin nada nuevo; (5) lo que contradiga docs/estilo_atlas3d.md o docs/atlas3d_gramatica.md. «cambiar» solo si rompe una regla del usuario; lo demás «sugerencia». No edites archivos.
${CONTEXTO}
TOMAS: ${JSON.stringify(paquete.map(x => ({ id: x.id, codigo: x.v.codigo_tomas, js: x.v.codigo_js_nuevo })))}`,
  { label: 'critico', phase: 'Crítica', schema: CRITICA })

const porToma = {}
for (const n of (critica?.notas || []).filter(n => n.gravedad === 'cambiar')) (porToma[n.toma] ||= []).push(n.nota)
const aAjustar = paquete.filter(x => porToma[x.id])
log(`Crítico: ${aAjustar.length} toma(s) a ajustar${aAjustar.length ? ': ' + aAjustar.map(x => x.id).join(', ') : ''}`)

phase('Ajuste')
const GRUPO_AJ = { type: 'object', properties: { tomas: { type: 'array', items: { type: 'object',
  properties: { id: { type: 'string' }, ...REVISADO.properties }, required: ['id', ...REVISADO.required] } } }, required: ['tomas'] }
const gruposAj = []
for (let i = 0; i < aAjustar.length; i += POR) gruposAj.push(aAjustar.slice(i, i + POR))
const ajPorGrupo = await parallel(gruposAj.map(g => () => agent(`Ajusta ${g.length > 1 ? 'estas tomas' : 'la toma'} de ${A.video} según las notas del crítico sin romper lo que ya funciona; vuelve a comprobar que todo lo que uses exista (capas, parámetros, palabras de W, rutas). Devuelve en «tomas» un elemento por toma con su id exacto y su código completo.
${CONTEXTO}
${g.map(x => `TOMA ${x.id}
NOTAS: ${porToma[x.id].join(' | ')}
CÓDIGO ACTUAL: ${JSON.stringify(x.v)}`).join('\n\n')}`, { label: `ajustar:${g.map(x => x.id).join('+')}`, phase: 'Ajuste', schema: GRUPO_AJ })))
const ajustes = aAjustar.map(x => { const k = gruposAj.findIndex(g => g.includes(x)); const r = ajPorGrupo[k]; const d = r && r.tomas.find(t => t.id === x.id); if (!d) return null; const { id, ...resto } = d; return resto })

const final = paquete.map(x => {
  const j = aAjustar.findIndex(a => a.id === x.id)
  const aj = j >= 0 ? ajustes[j] : null
  return { id: x.id, ...x.v, ...(aj || {}), ajustado: !!aj }
})
return { final, critica, faltan }
