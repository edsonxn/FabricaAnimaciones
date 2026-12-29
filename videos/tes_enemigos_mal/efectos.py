# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «15 enemigos de Skyrim que llevas AÑOS matando MAL» (SECUENCIA YT, Crónicas de Tamriel, 29-dic-2026).
Receta de tes_seguidores_nunca + 9 MG NUEVOS (R48) en nucleo/mg_tes.py § tes_enemigos_mal: bestiario (firma: una página por puesto) ·
tablon (GANCHO) · una_de_diez (p8) · oido (p7) · vuelve (p4) · escaner (p3) · rebote (p2) · desde_arriba (p1) · cazados (cierre, captura).
Tarjetas com_<id> con el id que va JUNTO a cada nombre en el guion (§R74). Ventanas del Atlas: atlas/_lista.json (Gavilán).
    fx --seco  ·  FAB_FX_FINAL=1 … fx hoja   (dentro de turno.py)
"""
import os

import mg_tes as T
import peg_estilos as PE

# Las reliquias de aquí ya traen transparencia real: el pico es delgado y el filtro de «recorte fallido» lo metía en un cuadro negro.
PE.recorte_fallido = lambda im: False

CAMARA = {}
FUNDIDO = {}

_AQUI = os.path.dirname(os.path.abspath(__file__))
_FX, _FY = .76, .30
_PEG = os.path.join(_AQUI, "pegatinas")
TEMA_PEG = "tes"


def P(slug):
    return os.path.join(_PEG, slug + ".png")


# ---------------------------------------------------------------- helpers (de tes_parejas_nunca)
def pv(en, slug, titulo, dur=4.0, x=.17, y=.62, tam=400, **anim):
    import peg_anim as PA
    fn = PA.variado(P(slug), titulo, tam, tema=TEMA_PEG, **anim)
    return dict(tipo="mg", fn=fn, en=en, dur=dur, x=x, y=y, sale=.06, nombre="pegatina " + slug, ver=1.0)


def ficha(en, nombre, efecto, origen=None, dur=4.5, rojo=False, x=_FX, y=_FY):
    return dict(tipo="mg", fn=T.objeto(nombre, efecto, origen=origen, rojo=rojo), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="ficha " + nombre, ver=1.2)


def rel(en, slug, nombre=None, sub=None, dur=4.0, x=.24, y=.52, tam=460):
    return dict(tipo="mg", fn=PE.reliquia(P(slug), nombre, sub, tam), en=en, dur=dur, x=x, y=y, sale=.35, nombre="pegatina " + slug, ver=1.2)


def cam(en, slug, nombre=None, dur=3.0, x=.16, y=.70, tam=280, foco=(.5, .25, 1.6)):
    return dict(tipo="mg", fn=PE.camafeo(P(slug), nombre, tam, foco), en=en, dur=dur, x=x, y=y, sale=.3, nombre="pegatina " + slug, ver=1.0)


def mis(en, arriba, titulo, dur=3.0, y=.30):
    return dict(tipo="mg", fn=T.mision(arriba, titulo), en=en, dur=dur, y=y, sale=.4, nombre="MG misión " + titulo, ver=1.4)


def com(en, cid, dur=6.0, x=.30, y=.30, tam=760):
    return dict(tipo="mg", fn=T.pegatina(P("com_" + cid), "", tam, giro=-3.0), en=en, dur=dur, x=x, y=y, sale=.3,
                nombre="pegatina com_" + cid, ver=1.0)


def aviso(en, n, titulo, dur=3.0, y=.21):
    return dict(tipo="mg", fn=T.mision(f"Enemigo · número {n}", titulo), en=en, dur=dur, y=y, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)


FOCO = {"guerrero_ebano": (.5, .14, 2.0), "trol": (.5, .2, 1.8), "dragon": (.5, .4, 1.1),      # ilustraciones de la wiki
        "draugr_3d": (.5, .14, 2.0), "atronach_3d": (.52, .16, 2.0), "madre_fatua": (.5, .25, 1.6), "cascarudo_3d": (.82, .25, 1.9),
        "esfera_3d": (.5, .18, 1.9), "vampiro_3d": (.4, .1, 2.6), "gato_sable_3d": (.86, .4, 1.9), "spriggan_3d": (.6, .16, 2.0),
        "falmer_3d": (.62, .13, 2.3), "sacerdote_3d": (.48, .1, 2.4), "centurion_3d": (.5, .2, 1.9), "trol_3d": (.5, .2, 1.8),
        "gargola_3d": (.75, .22, 1.9), "ebano_3d": (.4, .18, 2.0)}
TU = P("tu_3d")


def pag(en, n, nombre, slug, mal, bien, elem=(), dur=6.4, x=.235, y=.745):
    return dict(tipo="mg", fn=T.bestiario(n, nombre, P(slug), mal, bien, elem, FOCO.get(slug, (.5, .3, 1.0)), cuerpo=P(slug) if slug.endswith("_3d") else None), en=en, dur=dur, x=x, y=y, sale=.35,
                nombre="bestiario " + nombre, ver=1.9)


# ---------------------------------------------------------------- comentarios (≤ 10 días, ninguno usado antes; R46 + guion.py)
C_THUNDER, C_MILO, C_GOTIK = "UgxG3yJ8SNW2D8Rg0x54AaABAg", "UgyqL7f4YW8xFNb_njt4AaABAg", "Ugzx-GokQKJufJ8KPFp4AaABAg"
C_GAVY, C_OZZY, C_PIRULO = "Ugzf-5t7M2gX6XeEgvB4AaABAg", "UgwWs6vk3fFawfd5Uf14AaABAg", "Ugy56Ho5m7rJs4L0qP54AaABAg"
C_ANDRES, C_PABLO, C_ZUKO = "UgysZFG_5_8lQ1Ap8jV4AaABAg", "UgyJk8lJOgBB1BwITd94AaABAg", "UgwPoor6ebMbW4ADUmx4AaABAg"

ORDEN = [("draugr_3d", "Draugr", "Pégale mientras sale del ataúd"), ("atronach_3d", "Atronach de llamas", "Hielo, y remátalo de lejos"),
         ("madre_fatua", "Madre fatua", "Apaga primero las luces"), ("cascarudo_3d", "Cascarudo", "De cerca, o con agua en medio"),
         ("esfera_3d", "Esfera enana", "Nada de hielo ni veneno"), ("vampiro_3d", "Vampiro", "Fuego y plata"),
         ("gato_sable_3d", "Gato sable", "Rodéalo, no huyas"), ("spriggan_3d", "Spriggan", "Espera a que se cure, y fuego"),
         ("falmer_3d", "Falmer", "Camina: es ciego, no sordo"), ("sacerdote_3d", "Sacerdote dragón", "Arrincónalo"),
         ("centurion_3d", "Centurión enano", "Pégate a sus piernas"), ("trol_3d", "Trol", "Fuego, y sin soltarlo"),
         ("gargola_3d", "Gárgola", "Trampa de alma a la estatua"), ("ebano_3d", "Guerrero de ébano", "Flechas, no ataques poderosos"),
         ("dragon", "Dragón", "Siempre de lado")]

FX = [
    # ================= GANCHO (Atlas at_gancho en intro_4)
    pv(("completamente ciego", -.2), "falmer_3d", "Ciego", dur=2.7, x=.20, y=.54, tam=470, marco="aura", entrada="cae"),
    pv(("Y tú apagas la antorcha", .0), "antorcha", "Para que no te vea", dur=2.9, x=.80, y=.54, tam=430, marco="aura", entrada="pop"),
    pv(("Hay otro que se cura", .2), "trol_3d", "Se cura mientras descansas", dur=4.4, x=.20, y=.54, tam=490, marco="aura", entrada="deslizar"),
    pv(("tomarte una poción", -.4), "pocion", "Tú, mientras tanto", dur=2.6, x=.80, y=.54, tam=380, marco="aura", entrada="cae"),
    pv(("Y hay un gigante de metal", .2), "centurion_3d", "Se le gana pegado a sus piernas", dur=4.0, x=.20, y=.54, tam=540, marco="aura", entrada="volteo"),
    mis(("Sin mods, y sin subir", .5), "Sin mods · sin subir un nivel", "Solo con saber dónde ponerte", dur=2.7, y=.30),
    mis("Quédate hasta el número uno", "El número uno", "Lo has matado cien veces", dur=3.1, y=.80),

    # ================= 15 · DRAUGR
    aviso("Número quince. El draugr", 15, "El draugr", dur=2.4),
    pag("Y guarda el veneno", 15, "Draugr", "draugr_3d", "Esperar a que salga", "Pegarle mientras sale",
        [("fuego", 0), ("hielo", -1), ("rayo", 0), ("veneno", None)], dur=6.6),
    pv(("Y guarda el veneno", .1), "veneno", "Ya está muerto", dur=4.2, x=.80, y=.52, tam=420),

    # ================= 14 · ATRONACH DE LAS LLAMAS
    aviso("Número catorce. El atronach", 14, "El atronach de las llamas", dur=2.6),
    ficha("No fue mala suerte", "Al morir", "*Explota siempre*, y te quema si estás al lado", "No falla nunca", dur=3.9, rojo=True),
    pag("Hasta para morirse", 14, "Atronach de llamas", "atronach_3d", "Rematarlo de cerca", "Último golpe, de lejos",
        [("fuego", None), ("hielo", 1)], dur=5.0),

    # ================= 13 · MADRE FATUA
    aviso("Número trece. La madre fatua", 13, "La madre fatua", dur=2.4),
    pv(("Ves unas lucecitas flotando", .2), "fuego_fatuo", "Fuego fatuo · pacífico", dur=4.8, x=.80, y=.52, tam=440),
    pag("Les pegaste a las niñas", 13, "Madre fatua", "madre_fatua", "Pegarles a las luces", "No tocarlas, o apagarlas todas",
        ["Sin luces no puede copiarse"], dur=6.8),
    ficha("Con ellas, se copia", "Sus copias", "Con luces: *las que quiera* · Sin luces: *ninguna*", dur=5.6),

    # ================= 12 · CASCARUDO
    aviso("Número doce. El cascarudo", 12, "El cascarudo", dur=2.4),
    ficha("El escupitajo te sigue quemando", "Su escupitajo", "Te quema durante *siete segundos*", "Y para eso necesita distancia", dur=4.8, rojo=True),
    pag("Insecto blindado, veneno mortal", 12, "Cascarudo", "cascarudo_3d", "Alejarte", "De cerca, o con agua en medio",
        ["No cruza ni un charco hondo"], dur=6.6),

    # ================= 11 · ESFERA ENANA
    aviso("Número once. La esfera enana", 11, "La esfera enana", dur=2.4),
    pv(("Todo el mundo te dijo lo mismo", .1), "baston_rayo", "«A los enanos, rayo»", dur=2.3, x=.80, y=.52, tam=440),
    pag("Años cargando un bastón", 11, "Esfera enana", "esfera_3d", "Bastón de rayos", "Cualquier arma, menos hielo",
        [("fuego", -1), ("rayo", -1), ("hielo", None), ("veneno", None)], dur=5.0),
    pv(("Y su prima, la araña enana", .1), "arana_enana", "También explota", dur=5.0, x=.80, y=.52, tam=460),

    # ================= 10 · VAMPIRO
    aviso("Número diez. El vampiro", 10, "El vampiro", dur=2.2),
    rel(("y ajo en el bolsillo", -.3), "ajo", "Ajo", "Contra vampiros: nada", dur=4.4, x=.78, y=.50, tam=440),
    pv(("en Skyrim hay un vampiro que vende", .0), "feran", "Feran Sadri · te vende el ajo", dur=6.0, x=.20, y=.54, tam=480, marco="museo"),
    pag("Lo que funciona es el fuego. Y la plata", 10, "Vampiro", "vampiro_3d", "Veneno y ajo", "Fuego y plata",
        [("fuego", 1), ("veneno", None), "Plata: +20 por golpe"], dur=6.6),
    rel(("Y la plata: cualquier arma", .2), "espada_plata", "Espada de plata", "+20 en cada golpe", dur=5.0, x=.80, y=.48, tam=460),
    com("Thunderking no piensa dejar", C_THUNDER, dur=7.6, x=.30, y=.30),
    pv(("Gracias, Thunderking. Empieza", -.2), "serana", "La única que se salva", dur=4.4, x=.80, y=.56, tam=420),

    # ================= 9 · GATO SABLE
    aviso("Número nueve. El gato sable", 9, "El gato sable", dur=2.2),
    pag("Y si tienes un río cerca", 9, "Gato sable", "gato_sable_3d", "Correr en línea recta", "Rodearlo, y al costado",
        ["Rapidísimo, pero gira fatal"], dur=7.0),
    com("Milo convenció a su novia", C_MILO, dur=8.0, x=.70, y=.30),
    pv(("Esa gallina ha retirado", -.1), "gallina", "Más temida que Alduin", dur=4.6, x=.22, y=.56, tam=440),

    # ================= 8 · SPRIGGAN
    aviso("Número ocho. El spriggan", 8, "El spriggan", dur=2.2, y=.80),
    mg(T.una_de_diez("Mientras se cura", P("spriggan_3d"), "Spriggan", 0, 1, 2, foco=(.55, .25, 1.3)),
       "Y no le estás haciendo casi nada", ("Para. Recupera el aliento", .0), [("Y no le estás haciendo casi nada", .1), ("Mientras se cura", .6)], "una_de_diez spriggan", y=.50),
    pag(("Para. Recupera el aliento", .2), 8, "Spriggan", "spriggan_3d", "Pegarle mientras se cura", "Esperar, y luego fuego",
        [("fuego", 1), "Se cura una sola vez"], dur=8.4),
    com("Gotik nos dice que este guion", C_GOTIK, dur=8.4, x=.30, y=.30),
    pv(("Y si oyes un oso detrás", .1), "oso", "Viene con el spriggan", dur=4.6, x=.80, y=.54, tam=460),

    # ================= 7 · FALMER
    aviso("Número siete. El falmer", 7, "El falmer", dur=2.2),
    mis("No te ve nunca. Es ciego", "La antorcha", "No le importa a nadie", dur=4.4, y=.80),
    mg(T.oido("Lo que oye un falmer", P("falmer_3d"), "Falmer", [("Corriendo, armadura pesada", 1.0, 0), ("Caminando", .55, 1), ("Con Amortiguar", .22, 2)], foco=FOCO["falmer_3d"], tu=TU),
       "Y lo que te delata es correr", ("Gavy escribe que", -.2), [("Y lo que te delata es correr", .2), ("Camina, y consigue", 0), ("encantamiento de Amortiguar", 0)],
       "oido falmer", y=.50),
    com("Gavy escribe que", C_GAVY, dur=7.6, x=.70, y=.30),
    pag("Enciende la antorcha, camina", 7, "Falmer", "falmer_3d", "Apagar la antorcha", "Caminar, y poco peso", ["Es ciego. Pero te oye"], dur=6.2),

    # ================= 6 · SACERDOTE DRAGÓN
    aviso("Número seis. El sacerdote", 6, "El sacerdote dragón", dur=2.4, y=.80),
    pag("Retrocede muy rápido", 6, "Sacerdote dragón", "sacerdote_3d", "Perseguirlo", "Arrinconarlo",
        [("veneno", None), "Retrocede sin parar"], dur=7.0),
    ficha("Y no te asomes al sarcófago", "La tapa", "Sale *volando* en cuanto te acercas", "No te asomes", dur=5.0, rojo=True),
    com("Ozzymandiaz nos pide", C_OZZY, dur=7.6, x=.30, y=.30),
    pv(("yo estaba leyendo cuánto aguanta", -.1), "sacerdote2", "Reacción del público", dur=4.8, x=.80, y=.54, tam=470),

    # ================= 5 · CENTURIÓN ENANO
    aviso("Número cinco. El centurión", 5, "El centurión enano", dur=2.4),
    pag("Hasta mil puntos de salud", 5, "Centurión enano", "centurion_3d", "Dar pasos hacia atrás", "Tocarle las piernas",
        [("fuego", -1), ("rayo", -1), ("hielo", None), ("veneno", None)], dur=6.4),
    ficha("Y si todavía está colgado", "Fuerza implacable", "En su andamio, a veces *se queda apagado*", "Golpes gratis", dur=6.4),
    mis("Hasta mil puntos de salud", "Nadie le enseñó", "A mirar hacia abajo", dur=5.0, y=.30),

    # ================= 4 · TROL
    aviso("Número cuatro. El trol", 4, "El trol", dur=2.2),
    mg(T.vuelve("La salud de un trol", P("trol"), "Trol", 0, 1, 2, 3, ("La frena, no la apaga", 3), foco=FOCO["trol"]),
       "El trol se cura solo", ("Pirulo Tropical lleva a", -.3),
       [("El trol se cura solo", .3), ("Cada descanso que te tomas", .1), ("Fuego. Le duele más", 0), ("Pero ojo: la frena", 0)], "vuelve trol", y=.50),
    com("Pirulo Tropical lleva a", C_PIRULO, dur=7.4, x=.30, y=.30),
    pv(("Pirulo Tropical lleva a", 1.2), "farkas", "Farkas", dur=5.0, x=.80, y=.56, tam=420),
    pag("El trol tiene tres ojos", 4, "Trol", "trol_3d", "Alejarte a descansar", "Fuego, y no soltarlo", [("fuego", 1), "Se cura solo"], dur=5.4),

    # ================= CAMPAÑA
    com("Y Andrés nos escribió", C_ANDRES, dur=7.0, x=.30, y=.30),
    mis("Los demás: vamos a seguir", "Camino de diez mil", "Suscríbete", dur=3.0, y=.80),

    # ================= 3 · GÁRGOLA
    aviso("Número tres. La gárgola", 3, "La gárgola", dur=2.2),
    ficha("Mientras es de piedra", "De piedra", "Daño recibido: *cero*", "Pegues lo que pegues", dur=5.4, rojo=True),
    mg(T.escaner("¿Estatua o gárgola?", P("gargola_piedra_3d"), P("gargola_3d"), 0, 1, 2),
       "El truco es Trampa de alma", ("Y cuando despierte", -.1), [("El truco es Trampa de alma", .1), ("Lánzasela a la estatua", .2)], "escaner gárgola", y=.50),
    pag("Y cuando despierte, nada de veneno", 3, "Gárgola", "gargola_3d", "Pegarle a la estatua", "Trampa de alma primero",
        [("veneno", None), "Tampoco la paralizas"], dur=6.4),

    # ================= 2 · GUERRERO DE ÉBANO
    aviso("Número dos. El guerrero", 2, "El guerrero de ébano", dur=2.4),
    pv(("Te busca cuando llegas al nivel ochenta", .1), "ebano_3d", "Nivel 80", dur=4.8, x=.20, y=.54, tam=520, marco="aura"),
    mg(T.rebote("Tu ataque poderoso", P("guerrero_ebano"), "Guerrero de ébano", 0, 1, 2, foco=FOCO["guerrero_ebano"], arma=P("mandoble"), tu=TU),
       "Y el que se muere eres tú", ("Así que escóndete", .1), [("Y el que se muere eres tú", 0), ("de tu propio golpe", 0), ("Las flechas no las devuelve", 0)],
       "rebote ébano", y=.50),
    pag(("Así que escóndete", .3), 2, "Guerrero de ébano", "ebano_3d", "Ataques poderosos", "Escondido, y con arco", ["Devuelve los ataques poderosos"], dur=4.6),
    rel(("la Cuchilla de Mehrunes", .1), "cuchilla", "Cuchilla de Mehrunes", "Alrededor de 2 % · muerte al instante", dur=7.0, x=.77, y=.40, tam=460),

    # ================= 1 · DRAGÓN
    mis("Y el número uno. El dragón", "Enemigo · número 1", "El dragón", dur=2.8, y=.80),
    mg(T.desde_arriba("Un dragón, visto desde arriba", 0, 1, 2, cenital=P("dragon_cenital"), tu=TU),
       "Ahí es donde te escupe", ("Y fíjate en lo que escupe", 2.9), [("Ahí es donde te escupe", .1), ("ahí es donde muerde", .1), ("Ponte a un lado", 0)],
       "desde_arriba dragón", y=.50),
    pag(("Y fíjate en lo que escupe", 3.0), 1, "Dragón", "dragon", "Ponerte en su boca", "Siempre de lado", ["Al de fuego, hielo. Al de hielo, fuego"], dur=5.6),
    ficha("Cuando le quitas la mitad", "A media vida", "Baja, y casi siempre *ya no vuela*", "Ahí se gana la pelea", dur=6.0),
    mis("Los dragones reciben la mitad", "Tu compañero", "Le hace la mitad de daño", dur=4.4, y=.80),
    com("Pablo nos pidió los enemigos", C_PABLO, dur=8.0, x=.30, y=.30),
    pv(("el dragón legendario lo aterró", -.1), "dragon_legendario", "Dragón legendario", dur=5.0, x=.79, y=.56, tam=470),

    # ================= CIERRE
    mg(T.cazados("Quince enemigos y cómo se les gana", [(P(s), FOCO[s], n, c) for s, n, c in ORDEN]),
       "Quince enemigos, y a casi todos", ("Zuko dice que nos faltó", -.1), [("Quince enemigos, y a casi todos", 0)], "cazados captura", y=.50),
    com("Zuko dice que nos faltó", C_ZUKO, dur=7.4, x=.23, y=.24, tam=700),
    mis("Suscríbete, que vamos camino", "Camino de diez mil", "Suscríbete", dur=2.8, y=.30),
    pv(("Radio Yermo, nuestro canal", -.1), "radio_yermo", "Radio Yermo · Fallout", dur=5.0, x=.74, y=.52, tam=420, marco="monitor"),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=3.0, y=.80),
]

# ---- SFX del JUEGO (nucleo/datos/sfx_juego/skyrim; lo que la voz cuenta que pasa, §R17)
PISTAS = [dict(sfx="mision_completada", en=e, vol=.20) for e in (
    "Número quince", "Número catorce", "Número trece", "Número doce", "Número once", "Número diez", "Número nueve", "Número ocho", "Número siete",
    "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos")]
PISTAS += [dict(sfx="mision_iniciada", en="Y el número uno", vol=.22),
           dict(sfx="mision_completada", en="Nos vemos en Tamriel", vol=.20)]
# lo que la voz nombra, se oye (§R17), en las pausas de su frase: el oso y el grito de Fuerza implacable
PISTAS += [dict(sfx="oso", en=("Y si oyes un oso detrás", .9), vol=.28), dict(sfx="fuerza", en=("A veces se queda apagado", -.7), vol=.38)]
SFX = {}

import json as _json  # noqa: E402

_AJ = os.path.join(_AQUI, "_ajustes.json")
if os.path.exists(_AJ) and not os.environ.get("FAB_SIN_AJUSTES"):
    for _k, _v in sorted(_json.load(open(_AJ, encoding="utf-8")).items(), key=lambda kv: -int(kv[0])):
        _d = FX[int(_k)]
        if _v.get("quitar"):
            FX.pop(int(_k))
            continue
        if "retraso" in _v:
            _e = _d["en"]
            _d["en"] = (_e[0], _e[1] + _v["retraso"]) if isinstance(_e, tuple) else (_e, _v["retraso"])
        if "dur" in _v:
            _d["dur"] = _v["dur"]

# ---- TOMAS ATLAS 3D (atlas/_lista.json, Gavilán): capa de video ABAJO de todos los FX. Cada mp4 dura exacto su ventana;
# fundido .4 s salvo que toque otra toma.
_RAIZ = os.path.dirname(os.path.dirname(_AQUI))
_LA = os.path.join(_AQUI, "atlas", "_lista.json")
_TL = _json.load(open(_LA, encoding="utf-8")) if os.path.exists(_LA) else []
if isinstance(_TL, dict):   # {id: [de, a]} → lista con su mp4
    _TL = [dict(id=_i, de=_v[0], a=_v[1], mp4=f"videos/tes_enemigos_mal/atlas/render/{_i}.mp4") for _i, _v in _TL.items()]
_TL.sort(key=lambda x: x["de"])
# U13: VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, Gavilán): ahí se ve el clip del beat y la toma se
# retoma con `desde`; fundido .3 en cada ventana.
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = _json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
# Solo las tomas que el Gavilán avisó como APROBADAS (revisor aparte §R78); un mp4 en render/ sin aviso puede ser de prueba.
APROBADAS = {_x["id"] for _x in _TL}   # se llena con los avisos del Gavilán y el ✔ del revisor
# mis efectos que sobran cuando la toma Atlas de ese tramo está aprobada (python _choques.py)
_QUITA = {"at_p13": ["Ves unas lucecitas flotando", "Con ellas, se copia"], "at_p12": ["El escupitajo te sigue quemando"],
          "at_p8": ["Y no le estás haciendo casi nada"], "at_p7": ["Y lo que te delata es correr"]}
_FUERA = {a for t in APROBADAS for a in _QUITA.get(t, [])}
_an = lambda f: (lambda e: e[0] if isinstance(e, tuple) else e)(f.get("en", f.get("de")))  # noqa: E731
FX = [f for f in FX if _an(f) not in _FUERA]
TOMAS = []
for _i, _x in enumerate(_TL):
    if _x["id"] not in APROBADAS or not os.path.exists(os.path.join(_RAIZ, _x["mp4"])):
        continue
    _t0, _t1 = _x["de"], _x["a"]
    _en = 0.0 if _i and _TL[_i - 1]["a"] > _t0 - .05 else .4
    _sa = 0.0 if _i + 1 < len(_TL) and _TL[_i + 1]["de"] < _t1 + .05 else .4
    _pz, _p0 = [], _t0
    for _va, _vb, *_ in sorted(VENTANAS.get(_x["id"], [])):
        if _va > _p0 + .05:
            _pz.append([_p0, _va])
        _p0 = max(_p0, _vb)
    if _t1 > _p0 + .05:
        _pz.append([_p0, _t1])
    for _k, (_a, _b) in enumerate(_pz):
        TOMAS.append(dict(tipo="video", ruta=os.path.join(_RAIZ, _x["mp4"]), de=_a, a=_b, desde=round(_a - _t0, 3),
                          entra=_en if abs(_a - _t0) < 1e-6 else .3, sale=_sa if abs(_b - _t1) < 1e-6 else .3,
                          nombre="toma 3D " + _x["id"] + ("" if _k == 0 else f" (sigue {_k})")))
FX = TOMAS + FX
# Sonido de las tomas 3D: atlas/salida/<id>_sfx.json del Gavilán, solo de las aprobadas (volúmenes medidos con _nivel_fx.py)
_VOL_BASE = .45   # medido con _nivel_fx.py (29-dic): los golpes llegaban al nivel de la voz; así quedan ≥ 7 dB debajo
_VOL = {"at_atronach_muere": .38, "at_explota": .40, "at_falmer_avisa": .36, "at_falmer_ataca_1": .38, "at_esfera_burla": .36}
# (los wav de atlas/sfx/listo se pasan a sfx/at_<nombre>.mp3 con _sonidos.py)
for _x in _TL:
    _j = os.path.join(_RAIZ, os.path.splitext(_x["mp4"])[0] + "_sfx.json")
    if _x["id"] in APROBADAS and os.path.exists(_j):
        for _s in _json.load(open(_j, encoding="utf-8")):
            _t, _n = _x["de"] + _s["t"], "at_" + os.path.splitext(os.path.basename(_s["sonido"]))[0]
            if any(_a <= _t < _b for _a, _b, *_ in VENTANAS.get(_x["id"], [])):
                continue                     # ahí se ve el clip real, no la toma
            PISTAS.append(dict(sfx=_n, en=round(_t, 3), vol=round(_s["volumen"] * _VOL.get(_n, _VOL_BASE), 3)))

