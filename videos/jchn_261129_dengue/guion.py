# -*- coding: utf-8 -*-
"""REEL de «Noticias de Juchipila» (alias noticias_jch, E:\\PaginaFace; receta E:\\PaginaFace\\reel_diario.md): el dengue en
Juchipila, semana del 23 al 29 de noviembre de 2026. Vertical 1080x1920, ~60 s, una sesión, directo al MASTER. Sin canal de YouTube.
PÁGINA ANÓNIMA: nada de la voz, música, kits ni arte de los canales de la Fábrica (voz Carlos Corella, kit propio kit_nj.py,
SFX y cama nuevos de ElevenLabs con prefijo nj_).
ESTILO NUEVO (Edson, 29-nov-2026): PAPERCRAFT POP-UP en three.js (como el demo «xikhar/papercraft» que publicó @threejs el
28-nov-2026): el cañón empieza como mapa a lápiz recortado en piezas; una ola de piezas se voltea como páginas y deja ver la cara
de color; detrás de la ola se levantan casas, árboles y objetos como en un libro pop-up. Escena en papel3d/ (render con
papel3d/render.py → papel3d/papel.mp4, FX «video» de cuadro entero debajo de subtítulos, rótulos y logo).
Subtítulos grandes = EXCEPCIÓN a R13 solo para esta página (Edson, 19-nov-2026).

FUENTES (abiertas el 29-nov-2026):
- Imagen Zacatecas, 27-nov-2026 (Perla Garavito, datos de la Secretaría de Salud de Zacatecas, «reporte actualizado al 27 de
  noviembre»): https://imagenzac.com.mx/capital/zacatecas-registra-27-casos-de-dengue-juchipila-concentra-la-mayoria-de-contagios
  · «27 casos de dengue, 23 autóctonos y cuatro importados» · Juchipila 19 · Fresnillo 2 · Apozol 2
  · importados: Zacatecas y Tlaltenango (viaje a Veracruz), un vecino de Juchipila (viaje a Jalisco), Guadalupe (Sonora)
  · todos «recibieron atención médica inmediata y permanecen bajo seguimiento»; sin complicaciones que pidieran hospital
  · «no se transmite de persona a persona», mosquito Aedes aegypti; trabajos de prevención y control en las zonas con
    contagios (personal de Vectores, jurisdicciones de Jalpa, Fresnillo y Tlaltenango)
- Imagen Zacatecas, 18-nov-2026 (nota publicada por la página ese día): Juchipila 17 de 21 autóctonos; brigadas eliminan
  criaderos, aplican larvicida, nebulizan y revisan trampas: https://www.imagenzac.com.mx/capital/disminuyen-casos-de-dengue-en-juchipila-zacatecas-registra-21-contagios-autoctonos
- «Lava, tapa, voltea y tira»: campaña de la Secretaría de Salud contra criaderos del Aedes aegypti (Jornada Nacional de
  Lucha contra el Dengue; p. ej. https://www.excelsior.com.mx/nacional/jornada-nacional-dengue-chikungunya-zika).
- Síntomas (fiebre alta, dolor de cabeza, muscular, articular y detrás de los ojos) y no automedicarse: OMS/CDC
  (https://www.cdc.gov/dengue/es/signs-symptoms/sintomas-del-dengue-y-pruebas-de-deteccion.html) y Secretaría de Salud
  (https://www.unotv.com/salud/dengue-en-mexico-sintomas-y-que-medicamentos-debes-evitar/).
- Mapa: contornos y localidades de OpenStreetMap (© colaboradores de OpenStreetMap, ODbL).
"""

TITULO = "Juchipila concentra casi todo el dengue de Zacatecas"
ARCHIVO = "jchn_261129_dengue"
MOTOR = "secuencia"
ESTILO_VISUAL = "secuencia_flow"
FORMATO = "vertical"
GAP = 0.2
DURACION = None
BPM = 90

# Carlos Corella (mexicano, grave, con autoridad): elegido por Edson el 19-nov-2026 para la página (cuenta 4 de ElevenLabs).
VOZ = dict(motor="elevenlabs", voice_id="LnGOA2SxH2fX1e1iNzEp", modelo="eleven_v4_turbo", idioma="es", tomas=1,
           stability=0.5, style=0.3, sin_etiquetas=("whisper", "excit", "shout"))
FONETICA = {}
CER_MAX_POR_FRASE = {"contexto_3": 0.04}   # Whisper escribe «Aposol» (así suena Apozol); la toma está bien

SECUENCIA = dict(
    video_s=0,          # la imagen la pone la escena 3D (FX «video» de cuadro entero); medios/ = cuadros fijos del render
    clip_s=8,
    img_s=3.6,
    rapido_hasta=300,
    img_s_lento=3.6,
    fundido=0.0,
    ambiente=0.0,
    ambiente_por={},
)
TRANSICIONES = [("continua", 0.1)] * 30
MEZCLA = dict(fx=-6.0)
MUSICA = {}

FICHA = dict(estilo="Papercraft pop-up vertical nueve dieciséis", personajes={}, objeto="", epoca="",
             cierre="Sin texto, sin letras, sin logotipos.")

ESCENAS = [
    {"id": "gancho", "pre": 0.4, "frases": [
        "[serious] Juchipila concentra casi todo el dengue de Zacatecas.",
    ]},
    {"id": "contexto", "frases": [
        "Al veintisiete de noviembre, el estado suma veintisiete casos.",
        "Veintitrés se contagiaron aquí, y cuatro llegaron de fuera.",
        "De esos veintitrés, diecinueve son de Juchipila. A mediados de mes eran diecisiete.",
        "Hay dos más en Apozol, y dos en Fresnillo.",
    ]},
    {"id": "jugoso", "frases": [
        "La buena noticia: todos recibieron atención, y ninguno ha necesitado hospital.",
        "El dengue no se pasa de persona a persona. Lo transmite el mosco Aedes aegypti,",
        "que pone sus huevos en agua quieta: una cubeta, una llanta, el plato de la maceta, el bebedero del perro.",
        "Por eso: lava, tapa, voltea, y tira.",
        "Si tiene fiebre alta, con dolor de huesos o detrás de los ojos, vaya al centro de salud, y no se automedique.",
    ]},
    {"id": "cierre", "post": 3.0, "frases": [
        "Las brigadas siguen trabajando en las zonas con casos.",
        "¿Usted ya revisó su patio esta semana? Cuéntenos en los comentarios.",
    ]},
]
