# -*- coding: utf-8 -*-
"""Capa de EFECTOS de «20 OBJETOS de Skyrim que NUNCA debes vender» (SECUENCIA YT, Crónicas de Tamriel, 1-ene-2027).
MG NUEVOS (R48) en nucleo/mg_tes_tienda.py: etiqueta (firma: una por puesto, se voltea) · fragua (p19) · animales (p9) · cajas (p2) ·
recompra (p1) · recibo (cierre, captura). Tarjetas com_<id> con el id que va JUNTO a cada nombre en el guion (§R74).
Las cifras de las etiquetas son solo las que dice la voz; si la voz no da precio, la etiqueta dice «Unas monedas».
    fx --seco  ·  FAB_FX_FINAL=1 … fx hoja   (dentro de turno.py)
"""
import os

import mg_tes as T
import mg_tes_casos as C
import mg_tes_tienda as K
import peg_estilos as PE

PE.recorte_fallido = lambda im: False      # las pegatinas de aquí ya traen transparencia real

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


def aviso(en, n, titulo, dur=2.6, y=.21):
    return dict(tipo="mg", fn=T.mision(f"Objeto · número {n}", titulo), en=en, dur=dur, y=y, sale=.4,
                nombre="aviso " + titulo, ver=1.4)


def mg(fn, de, a, marcas, nombre, y=.52, x=.5):
    return dict(tipo="mg", fn=fn, de=de, a=a, marcas=list(marcas), x=x, y=y, sale=.4, nombre="MG " + nombre, ver=1.0)



V, R = C.VERDE, C.ROJO
F0 = (.5, .05, 1.3)          # de la cabeza al pecho en las fotos de cuerpo entero de la wiki
# n: (nombre, objeto, foco|None, lo que vale, (rótulo de atrás, texto), (retrato, foco)|None, sello, color)
COSAS = {
    20: ("La escoba", "escoba", None, "1 moneda", ("Servía para", "Invocar un atronach"), ("atronach_tormenta", (.5, .5, 1.0)), "NO SE VENDE", R),
    19: ("Libro estropeado", "libro_estropeado", None, "Ni lo recoges", ("Se convierte en", "Un hechizo nuevo"), ("atronach_llama", (.5, .3, 1.0)), "NO SE TIRA", R),
    18: ("Pieles de oso", "piel_oso", None, "Unas monedas", ("Las esperaba", "Temba, en Paraje de Ivar"), ("temba", F0), "GUARDA DIEZ", R),
    17: ("El pico mellado", "pico_mellado", (.5, .2, 1.0), "Como cualquiera", ("En todo Skyrim", "Solo hay uno"), ("paarthurnax", (.5, .4, 1.0)), "NO SE VENDE", R),
    16: ("Dientes de espectro", "dientes_espectro", None, "Unas monedas", ("Los esperaba", "Marise, en Riften"), ("marise", F0), "GUARDA CINCO", R),
    15: ("Hacha de cazador furtivo", "hacha_furtivo", None, "Casi nada", ("Servía para", "Copiar su encantamiento"), None, "NO SE TIRA", R),
    14: ("Colmillo de mamut", "colmillo_mamut", None, "Unas monedas", ("Los esperaban", "Madesi e Ysolda"), ("ysolda", F0), "GUARDA DOS", R),
    13: ("Sales de fuego", "sales_fuego", None, "Unas monedas", ("Las esperaba", "Balimund, en Riften"), ("balimund", (.45, .12, 1.5)), "GUARDA DIEZ", R),
    12: ("Guanteletes de Mano Férrea", "guantes_hajvarr", None, "Unas monedas", ("Su efecto", "Se pasa a otros guantes"), ("hajvarr", F0), "DESENCÁNTALOS", V),
    11: ("Raíz de nirn", "raiz_nirn", None, "Casi nada", ("La esperaba", "Ingun Espino Negro"), ("ingun", F0), "GUARDA VEINTE", R),
    10: ("Garra de coral", "garra_coral", None, "150, te dan 50", ("Abría", "El Túmulo de Yngol"), ("yelmo_yngol", None), "ERA UNA LLAVE", R),
    9: ("Corazón de daedra", "corazon_daedra", None, "250 monedas", ("Lo esperaban", "Moth, Atub y Neloth"), ("atub", (.5, .08, 1.3)), "NO SE VENDE", R),
    8: ("Corazón de piedra", "corazon_piedra", None, "Unas monedas", ("Era tu seguro", "Para que no te ataque"), ("guardian_ceniza", (.5, .35, 1.0)), "NO SE VENDE", R),
    7: ("Túnica thalmor", "tunica_thalmor", None, "Unas monedas", ("Era tu disfraz", "Para la Embajada"), ("elenwen", F0), "NO SE VENDE", R),
    6: ("Antiguo pico nórdico", "pico_nordico", None, "500 monedas", ("Era el que saca", "El stalhrim"), ("stalhrim", None), "NO SE VENDE", R),
    5: ("Hueso de dragón", "hueso_dragon", None, "500 monedas", ("Lo esperaba", "Esbern, con una poción"), ("esbern", F0), "GUARDA UNO", R),
    4: ("Modelos de perfección", "modelos", None, "2 000 el diamante", ("No eran joyas", "Eran llaves"), ("gelebor", F0), "NO SE VENDE", R),
    3: ("Raíz de jarrin", "raiz_jarrin", None, "10 monedas", ("Era un veneno", "200 puntos de daño"), ("emperador", F0), "NO SE COME", R),
    2: ("Colgante del Imperio Oriental", "colgante_imperio", None, "25 monedas", ("Lo esperaba", "Fethis, por 500"), ("fethis", F0), "VÉNDESELO A ÉL", V),
    1: ("El Pergamino antiguo", "pergamino_lib", None, "0 monedas", ("Recuperarlo", "Cuesta 4 000"), ("urag", F0), "NO SE VENDE", R)}
SELLO = {n: c[6] for n, c in COSAS.items()}


def eti(n, en, voltea, dur=6.4, x=.19, y=.49):
    """Etiqueta del puesto n: entra en `en`, se voltea en `voltea` (ahí suena) y a los .75 s le cae el sello."""
    nom, slug, foco, paga, atras, quien, sello, col = COSAS[n]
    q = (P(quien[0]), quien[1]) if quien else None
    return dict(tipo="mg", fn=K.etiqueta(n, nom, P(slug), paga, atras, q, sello, 0, foco, col), en=en, dur=dur, marcas=[voltea], x=x, y=y, sale=.35,
                nombre=f"etiqueta {n} {nom}", ver=1.0)


# ---------------------------------------------------------------- comentarios (ids copiados del guion, junto a cada nombre)
C_PEQUE, C_YOHUAL, C_HECTOR, C_GATO = "UgyvnvCSTUH4TKyxEQx4AaABAg", "UgyiBQlahmfVKRqRyuZ4AaABAg", "UgxRANSqwdRh2B7DqYF4AaABAg", "UgzxOlg0ZCBCSVpS9zB4AaABAg"
C_MAXI, C_MAFIA, C_JULIET, C_ALESAN = "Ugz9jjzPiYrOBGadDRJ4AaABAg", "Ugy3BYI9IporpXc5HBx4AaABAg", "UgylCLwJ0kvp0z7yM3J4AaABAg", "UgxnTqiHMaXMsWdxzXx4AaABAg"

FX = [
    # ================= GANCHO (Atlas at_gancho 0,5-31,6)
    pv(("la llave de un portal", .0), "modelos", "La llave", dur=2.0, x=.19, y=.54, tam=440, marco="aura", entrada="cae"),
    pv(("el veneno de un emperador, y", .0), "raiz_jarrin", "El veneno", dur=2.0, x=.80, y=.54, tam=440, marco="aura", entrada="deslizar"),
    pv(("y un disfraz para colarte", .1), "tunica_thalmor", "El disfraz", dur=2.8, x=.19, y=.54, tam=460, marco="aura", entrada="volteo"),

    # ================= 20 · ESCOBA (Atlas at_p20 42,7-70,3)
    aviso("Número veinte. La escoba", 20, "La escoba"),
    eti(20, "Vale una moneda, y está", ("Nadie la mira dos veces", -1.3), dur=6.6),
    rel(("Tú la vendiste por una", .1), "escoba", "Escoba", "Valor: 1 · barridos: 0", dur=4.2, x=.80, y=.50, tam=460),

    # ================= 19 · LIBRO ESTROPEADO
    aviso("Número diecinueve. El libro", 19, "El libro estropeado"),
    eti(19, "Está quemado, no se puede", ("Hay casi dos mil", -1.6), dur=7.6),
    mg(K.fragua("La fragua de El Podridero", [(P("libro_estropeado"), "Libro estropeado", 0), (P("sales_fuego"), "Sales de fuego", 1), (P("lengua_dragon"), "Lengua de dragón", 2),
                                             (P("piel_oso"), "Piel de oso", 3)], (P("atronach_llama"), "Tomo: atronach de las llamas", (.5, .3, 1.0)), 4),
       ("Esa misma fragua los", .6), ("Con sal, una gema", -.2),
       [("Libro estropeado, sales", 0), ("Libro estropeado, sales", 1.2), ("lengua de dragón y piel", 0), ("lengua de dragón y piel", .9), ("sale el tomo para", -.5)], "fragua llamas", y=.50),
    rel(("Con sal, una gema", .1), "sal_monton", "Montón de sal", dur=3.2, x=.17, y=.50, tam=380),
    rel(("una gema de alma, y el", .2), "gema_alma", "Gema de alma", dur=3.0, x=.50, y=.50, tam=400),
    rel(("el tórax de una luciérnaga", .0), "luciernaga", "Tórax de luciérnaga", dur=3.4, x=.83, y=.50, tam=380),
    pv(("la biblioteca de Urag", .0), "urag", "Urag, arriba", dur=4.4, x=.80, y=.54, tam=440, marco="pergamino", estancia="flota"),
    mis(("Abajo los están echando", .0), "Lo que pasa abajo", "Quema de libros", dur=3.0, y=.80),

    # ================= 18 · PIELES DE OSO
    aviso("Número dieciocho. Las pieles", 18, "Las pieles de oso"),
    eti(18, "Temba tiene un aserradero", "ella quiere diez pieles", dur=13.0),
    pv(("Arañan los árboles", .0), "oso", "El enemigo", dur=4.0, x=.80, y=.54, tam=470, marco="aura", entrada="cae"),
    ficha("Pero llévale diez justas", "Pieles de oso", "Traes 15 · *se queda con 15*", "Te da las gracias por 10", dur=6.6, rojo=True),
    rel(("Hasta las puedes comprar", -2.6), "piel_oso", "Oso, cueva o polar", "Todas sirven", dur=4.6, x=.80, y=.50, tam=460),
    rel(("casar con ella", -.4), "amuleto_mara", "Amuleto de Mara", "Temba acepta", dur=3.6, x=.80, y=.50, tam=420),
    pv(("le prende fuego al aserradero", -.4), "temba", "La novia", dur=4.6, x=.19, y=.54, tam=450, marco="rasgado", estancia="flota"),

    # ================= 17 · PICO MELLADO (Atlas at_p17 170,3-201,5)
    aviso("Número diecisiete. El pico", 17, "El pico mellado"),
    eti(17, "Es un guiño a Notch", "El juego nunca te lo dice", dur=6.0),
    pv(("la sabiduría de un dragón", -.2), "paarthurnax", "Sabiduría", dur=2.6, x=.80, y=.54, tam=470, marco="museo", estancia="flota"),
    pv(("arriba hay una herramienta", -.1), "pico_mellado", "Trabajo", dur=3.6, x=.19, y=.54, tam=450, marco="museo", entrada="deslizar"),

    # ================= 16 · DIENTES DE ESPECTRO
    aviso("Número dieciséis. Los dientes", 16, "Los dientes de espectro del hielo"),
    eti(16, "Marise vende comida", "los usa de conservante", dur=15.4),
    ficha("Te pide cinco, y te da", "Dientes de espectro", "Entregas 5 · *recibes un tomo de hechizo*", dur=3.6),
    pv(("los aposentos del archimago", -.2), "archimago", "3 en su cuarto", dur=3.0, x=.19, y=.54, tam=450),
    pv(("en el cuarto de Aela", -.3), "aela", "4 en el de Aela", dur=4.8, x=.80, y=.54, tam=450),
    rel(("En la tienda te dan", .1), "dientes_espectro", "Diente de espectro", "Precio: unas monedas", dur=4.0, x=.80, y=.50, tam=440),
    rel(("carne con dientes de monstruo", -.3), "dientes_espectro", "Ingrediente secreto", "Cruje", dur=4.6, x=.19, y=.50, tam=440),

    # ================= 15 · HACHA DE CAZADOR FURTIVO (Atlas at_p15 262,8-305,0)
    aviso("Número quince. El hacha", 15, "El hacha de cazador furtivo"),
    com("Mafia nos resumió", C_MAFIA, dur=7.6, x=.30, y=.30),
    eti(15, ("Dice que le ahorró", .0), ("Con ese método, Skyrim", .2), dur=9.4, x=.81),

    # ================= 14 · COLMILLO DE MAMUT (Atlas at_p14 322,7-361,6)
    aviso("Número catorce. El colmillo", 14, "El colmillo de mamut"),
    com("Pequeño Cuento dice", C_PEQUE, dur=7.4, x=.30, y=.30),
    eti(14, "Con la casa, y con", "Ysolda te avisa que tengas", dur=8.0, x=.81),

    # ================= 13 · SALES DE FUEGO
    aviso("Número trece. Las sales", 13, "Las sales de fuego"),
    eti(13, "La fragua de Balimund", "él te pide diez", dur=9.6),
    ficha("Te advierte que no le", "Sales de fuego", "La fragua *reconoce la diferencia*", "Dato de Balimund", dur=5.0),
    pv(("los atronachs de las llamas también", .0), "atronach_llama", "También las suelta", dur=3.8, x=.80, y=.54, tam=470, marco="aura", entrada="pop"),
    rel(("te puedes casar con él", -.4), "amuleto_mara", "Amuleto de Mara", "Balimund acepta", dur=3.4, x=.19, y=.50, tam=420),
    rel(("que piden las escobas", -.2), "escoba", "La fragua: la escoba", dur=5.4, x=.17, y=.50, tam=400),
    rel(("y los libros quemados", .0), "libro_estropeado", "La fragua: el libro", dur=4.8, x=.50, y=.50, tam=400),
    pv(("pierde por tres lados", -.3), "balimund", "Y Balimund", dur=3.0, x=.83, y=.54, tam=420),
    pv(("Un herrero enamorado", .2), "balimund", "Enamorado", dur=5.6, x=.19, y=.54, tam=450, marco="museo", estancia="flota"),

    # ================= 12 · GUANTELETES (Atlas at_p12 432,2-469,3)
    aviso("Número doce. Los guanteletes", 12, "Los guanteletes de Mano Férrea"),
    eti(12, "Cuando encuentres otros mejores", "Se pueden desencantar", dur=8.4),
    pv(("Un ciego, de vigía", .0), "ulfr", "El vigía", dur=8.2, x=.80, y=.54, tam=460, marco="museo", estancia="kenburns"),

    # ================= 11 · TRES HIERBAS
    aviso("Número once. Tres hierbas", 11, "Las tres hierbas de Riften"),
    rel(("raíz de nirn, belladama", .0), "raiz_nirn", "Raíz de nirn", dur=5.0, x=.17, y=.52, tam=400),
    rel(("belladama, y campanilla", .1), "belladama", "Belladama", dur=4.4, x=.50, y=.58, tam=400),
    rel(("campanilla de la muerte", .1), "campanilla", "Campanilla de la muerte", dur=3.8, x=.83, y=.52, tam=400),
    eti(11, "Las vendes en la primera", "quiere veinte de cada una", dur=10.4),
    pv(("la mujer más temida", -.2), "maven", "Maven, su mamá", dur=4.2, x=.80, y=.54, tam=440, marco="aura", entrada="deslizar"),
    rel(("le gusta son los venenos", -.3), "veneno_jarrin", "Su materia favorita", "Venenos", dur=3.6, x=.19, y=.50, tam=430),
    ficha("Te da la llave de su cofre", "La llave de Ingun", "Su cofre *se vuelve a llenar*", "Ingredientes gratis, toda la partida", dur=9.0),
    rel(("La que más duele vender", .1), "raiz_nirn", "Raíz de nirn", "Una vez que la coges, no vuelve a crecer", dur=8.2, x=.19, y=.50, tam=440),
    com("Yohualfey nos confesó", C_YOHUAL, dur=9.4, x=.30, y=.30),
    pv(("Ingun quiere conocerte", -.3), "ingun", "Ingun", dur=2.6, x=.80, y=.54, tam=440, marco="aura", entrada="pop"),
    pv(("Con esa familia, yo", .0), "maven", "La suegra", dur=3.4, x=.19, y=.54, tam=440, marco="pergamino", estancia="flota"),

    # ================= 10 · GARRA DE CORAL (Atlas at_p10 564,4-597,1)
    aviso("Número diez. La garra", 10, "La garra de dragón de coral"),
    com("Juliet nos escribió", C_JULIET, dur=7.4, x=.30, y=.30),
    eti(10, "Entonces véndela. Es una", ("Birna la llama basura", .8), dur=7.4, x=.81),
    pv(("La vendedora más honrada", .0), "birna", "Birna, honrada", dur=3.8, x=.19, y=.54, tam=450),

    # ================= 9 · CORAZÓN DE DAEDRA
    aviso("Número nueve. El corazón", 9, "El corazón de daedra"),
    eti(9, "Vale doscientas cincuenta, y por", ("lo están esperando tres", -.8), dur=7.0),
    pv(("Moth, herrero en Markarth", .1), "moth", "Moth · Markarth", dur=5.0, x=.80, y=.54, tam=450, marco="museo", estancia="flota"),
    pv(("Atub, en la fortaleza", .1), "atub", "Atub · Largashbur", dur=5.0, x=.19, y=.54, tam=450, marco="rasgado", estancia="flota"),
    pv(("el mago Neloth, en", .0), "neloth", "Neloth · Tel Mithryn", dur=5.0, x=.80, y=.54, tam=450),
    mg(K.animales("¿Quién quiere un corazón?", [(P("moth"), "Moth", F0, 0), (P("atub"), "Atub", (.5, .08, 1.3), 1), (P("neloth"), "Neloth", (.5, .3, 1.0), 2)], chapa="SE LO QUEDA", ancho=1240),
       ("Los tres se lo quedan", -.3), ("Hay dos en el Templo", -.2), [("Los tres se lo quedan", .1), ("Los tres se lo quedan", .5), ("Los tres se lo quedan", .9)], "tres clientes", y=.50),
    ficha("Hay dos en el Templo", "Corazón de daedra", "Visita Nocturna: *2* · Laboratorio de Sinderion: *1*", dur=5.2),
    rel(("Le arrancas el corazón", .1), "corazon_daedra", "Corazón de daedra", "Reseña: «un poco seco»", dur=5.4, x=.19, y=.50, tam=460),

    # ================= 8 · CORAZÓN DE PIEDRA
    aviso("Número ocho. El corazón", 8, "El corazón de piedra"),
    rel(("Este sale de las vetas", .1), "corazon_piedra", "Corazón de piedra", "Sale con cualquier pico", dur=5.2, x=.80, y=.50, tam=460),
    eti(8, "Lo gasta un hechizo", ("Y te ataca a ti", -1.6), dur=12.9),
    pv(("el aprendiz de Neloth", .0), "talvas", "Talvas", dur=4.8, x=.80, y=.54, tam=450, marco="pergamino", estancia="flota"),
    pv(("su maestro lo va a matar", -.6), "neloth", "El maestro", dur=3.2, x=.19, y=.54, tam=450, marco="aura", entrada="cae"),
    ficha("te enseña el hechizo y", "Talvas te da", "El hechizo y *un corazón de piedra*", "Si sabes bastante de conjuración", dur=5.6),
    com("Alesan dice que el", C_ALESAN, dur=8.8, x=.30, y=.30),
    rel(("De piedra, pero corazón", -.2), "corazon_piedra", "Para Alesan", "Con cariño", dur=3.0, x=.80, y=.50, tam=440),
    pv(("Neloth usa a su aprendiz", .0), "neloth", "Jefe del año", dur=5.4, x=.19, y=.54, tam=450, marco="museo", estancia="flota"),

    # ================= 7 · TÚNICA THALMOR (Atlas at_p7 758,1-802,8)
    aviso("Número siete. La túnica", 7, "La túnica thalmor con capucha"),
    eti(7, "Adentro hay otras dos", "nadie se las quita", dur=7.4),
    pv(("Y tú, ofendido porque", -.2), "tunica_thalmor", "Nadie sospechó nada", dur=3.8, x=.80, y=.54, tam=450, marco="museo", estancia="flota"),

    # ================= 6 · ANTIGUO PICO NÓRDICO
    aviso("Número seis. El antiguo", 6, "El antiguo pico nórdico"),
    pv(("Glover Mallory está furioso", .0), "glover", "Glover, furioso", dur=11.4, x=.17, y=.54, tam=430),
    pv(("su vecino Crescio le", .0), "crescio", "Crescio, el vecino", dur=9.8, x=.83, y=.54, tam=430),
    rel(("le volvió a quitar el pico", .1), "pico_nordico", "El pico", dur=5.6, x=.50, y=.50, tam=400),
    eti(6, "Se lo devuelves, y te", "Y es el pico que saca", dur=11.0),
    rel(("todas las vetas de la isla", -.2), "stalhrim", "Stalhrim", "Sin el pico: decoración", dur=4.6, x=.80, y=.50, tam=460),
    ficha("golpea la veta con el pico", "Furia elemental", "El grito *acelera el trabajo*", "Con el pico en la mano", dur=7.6),
    pv(("Crescio manda decir", .0), "crescio", "Crescio, rencoroso", dur=5.0, x=.19, y=.54, tam=450, marco="rasgado", estancia="flota"),

    # ================= 5 · HUESO Y ESCAMA
    aviso("Número cinco. El hueso", 5, "El hueso y la escama de dragón"),
    eti(5, "El hueso vale quinientas", "Guarda uno de cada", dur=13.6),
    rel(("la escama, doscientas cincuenta", .0), "escamas_dragon", "Escama de dragón", "250 monedas", dur=5.6, x=.80, y=.50, tam=460),
    pv(("Esbern te pide justo eso", -.2), "esbern", "Esbern", dur=3.4, x=.80, y=.54, tam=450),
    ficha("Te la tomas una sola vez", "La poción de Esbern", "*-25 %* de daño de dragones, cuerpo a cuerpo", "Para siempre. Del aliento no te salva", dur=9.6),
    rel(("La poción vale doscientas", .0), "pocion", "Poción cualquiera", "250 monedas · no dice nada", dur=5.6, x=.80, y=.50, tam=460),
    com("Héctor nos reclamó", C_HECTOR, dur=8.6, x=.30, y=.30),
    rel(("suelta ese hueso", -.4), "hueso_dragon", "Suéltalo, Héctor", dur=2.4, x=.80, y=.50, tam=440),
    pv(("preparada por un viejo", -.3), "esbern", "El chef", dur=4.6, x=.19, y=.54, tam=450, marco="museo", estancia="flota"),

    # ================= 4 · MODELOS DE PERFECCIÓN
    aviso("Número cuatro. Los modelos", 4, "Los modelos de perfección"),
    rel(("cargan unas gemas enormes", -.2), "modelos", "Modelo de perfección", "Amatista · rubí · zafiro · esmeralda · diamante", dur=7.6, x=.80, y=.50, tam=480),
    eti(4, "Solo el diamante vale", "Parecen joyas caras, y son", dur=9.0),
    ficha("El zafiro te lleva a una", "Zafiro", "Una bóveda con *tres cofres*", dur=4.2),
    ficha("La esmeralda, a un mirador", "Esmeralda", "Un mirador, otro cofre y el *Libro desconocido*", dur=8.0),
    ficha("el diamante abre una zona", "Diamante", "Una zona cerrada de la *Grieta Glacial*", "2 000 monedas, si te ganan las ganas", dur=8.6),
    pv(("Gelebor juró proteger", .0), "gelebor", "Gelebor", dur=6.4, x=.19, y=.54, tam=450, marco="pergamino", estancia="kenburns"),

    # ================= CAMPAÑA
    mis(("Ya pasamos de nueve mil", .1), "Crónicas de Tamriel", "Camino de diez mil", dur=3.4, y=.30),
    dict(tipo="mg", fn=K.etiqueta(0, "Suscribirte", P("canal"), "0 monedas", ("Belethor ofrece", "Nada: no es suyo"), (P("belethor"), F0), "GRATIS", 0, None, V),
         en=("Suscribirte vale cero", -.1), dur=9.0, marcas=[("no le puedes vender a", -.2)], x=.19, y=.49, sale=.35, nombre="etiqueta campaña", ver=1.0),

    # ================= 3 · RAÍZ DE JARRIN
    aviso("Número tres. La raíz", 3, "La raíz de jarrin"),
    eti(3, "Vale diez monedas. Y", "hace doscientos puntos", dur=6.4),
    pv(("Te la da Astrid", .1), "astrid", "Astrid", dur=4.4, x=.80, y=.54, tam=450, marco="pergamino", estancia="flota"),
    rel(("y te da una. Ella", -.2), "raiz_jarrin", "Solo te dan una", "Astrid: ni se te ocurra probarla", dur=5.8, x=.80, y=.50, tam=460),
    pv(("La cocinera, Gianna", .1), "gianna", "Gianna, sin sospechar", dur=13.0, x=.19, y=.54, tam=450),
    rel(("una moneda de oro al guiso", .0), "oro", "Moneda de oro", "«Delicioso»", dur=4.0, x=.80, y=.50, tam=400),
    rel(("polvo de vampiro, y resulta", .0), "polvo_vampiro", "Polvo de vampiro", "Tenía en la cocina", dur=4.2, x=.80, y=.50, tam=440),
    ficha("No eches la raíz", "El guiso del emperador", "Sin la raíz, *la misión sigue igual*", "Y tú te la quedas", dur=5.6),
    rel(("Mezclada con otros venenos", .1), "raiz_jarrin", "Raíz de jarrin", "Con otros venenos, peor", dur=5.6, x=.19, y=.50, tam=460),
    rel(("se la dejas a un boticario", -.2), "oro", "Lo que te dan", "Unas monedas", dur=3.6, x=.80, y=.50, tam=400),
    rel(("en el estante de las especias", -.2), "raiz_jarrin", "Especias surtidas", "Pregunte por la sopa", dur=5.2, x=.80, y=.50, tam=450),

    # ================= 2 · COLGANTE DEL IMPERIO ORIENTAL
    aviso("Número dos. El colgante", 2, "El colgante del Imperio Oriental"),
    rel(("treinta y tres cajas fuertes", -.1), "caja_fuerte", "Caja fuerte", "33 en Solstheim", dur=4.6, x=.80, y=.50, tam=440),
    eti(2, "Vale veinticinco. Parece", "Fethis Alor, un comerciante", dur=12.0),
    mg(K.cajas("Solstheim, caja por caja", 33, P("colgante_imperio"), 500), ("Treinta y tres, por", -.3), ("Hay dos en la mina", -.2),
       [("Treinta y tres, por", -.2), ("Dieciséis mil quinientas", -1.1)], "cajas", y=.50),
    ficha("Hay dos en la mina", "Dónde hay", "Mina *2* · El Baluarte *1* · Morvayn *1* · Herrero *1*", dur=7.0),
    rel(("casa del propio Fethis", -.2), "caja_fuerte", "La caja de Fethis", "Con su colgante adentro", dur=4.4, x=.80, y=.50, tam=440),
    pv(("se lo ofreces, y te da", -.1), "fethis", "Cliente satisfecho", dur=5.0, x=.19, y=.54, tam=450, marco="museo", estancia="flota"),

    # ================= 1 · PERGAMINO ANTIGUO
    mis("Y el número uno. El", "Objeto · número 1", "El Pergamino antiguo", dur=2.8, y=.21),
    eti(1, "Ya contamos que vale cero", ("la humillación que viene", -1.0), dur=9.8),
    pv(("una broma de Enthir", -.3), "enthir", "Enthir, el sospechoso", dur=3.0, x=.80, y=.54, tam=440, marco="rasgado", estancia="flota"),
    rel(("Y un día empiezas Dawnguard", .1), "pergamino_lib", "Pergamino antiguo", "Dawnguard te lo vuelve a pedir", dur=5.2, x=.19, y=.50, tam=560),
    pv(("por fin has entrado en", -.3), "urag", "Urag, victorioso", dur=1.9, x=.80, y=.54, tam=460, marco="aura", entrada="pop"),
    mg(K.recompra("El negocio con Urag", P("urag"), (.5, .17, 2.6), P("pergamino_lib"), ("Se lo vendiste", 2000, 0),
                  [("Lo quieres de vuelta", 4000, 1), ("Si lo convences", 3000, 2), ("Si eres su jefe", 2000, 3)], ("Lo mejor: quedar a mano", 4)),
       ("Te pide cuatro mil", -.9), ("El Gato Andino nos", -.3),
       [("Te pide cuatro mil", -.6), ("Te pide cuatro mil", .2), ("baja a tres mil", .2), ("le puedes ordenar que", .6), ("es quedar a mano", -.2)], "recompra", y=.50),
    com("El Gato Andino nos", C_GATO, dur=9.0, x=.30, y=.30),
    pv(("un mercader dice la", -.6), "urag", "Por una vez", dur=3.4, x=.80, y=.54, tam=440, marco="pergamino", estancia="flota"),

    # ================= CIERRE
    mg(K.recibo("Lo que NUNCA debes vender", [(n, P(c[1]), c[0], {20: "1", 9: "250", 10: "150", 6: "500", 5: "500", 4: "2 000", 3: "10", 2: "25", 1: "0"}.get(n, "—"), c[2]) for n, c in COSAS.items()]),
       ("Cuál de los veinte ya", -.3), ("Maximiliano se acaba de", -.1), [("Los leo todos", .0)], "recibo captura", y=.50),
    com("Maximiliano se acaba de", C_MAXI, dur=9.0, x=.30, y=.30),
    pv(("Es nuestro canal hermano", -.1), "radio_yermo", "Radio Yermo · Fallout", dur=5.8, x=.76, y=.54, tam=430, marco="monitor", estancia="flota"),
    mis("Suscríbete. Y la próxima", "Crónicas de Tamriel", "Suscríbete", dur=2.6, y=.30),
    pv(("Belethor te sonría", -.1), "belethor", "Belethor, sonriendo", dur=3.4, x=.80, y=.54, tam=440, marco="aura", entrada="pop"),
    mis("Nos vemos en Tamriel", "Crónicas de Tamriel", "Nos vemos en Tamriel", dur=2.6, y=.80),
]

# ---- SFX del JUEGO (nucleo/datos/sfx_juego/skyrim)
PISTAS = [dict(sfx="mision_iniciada", en=e, vol=.18) for e in (
    "Número veinte", "Número diecinueve", "Número dieciocho", "Número diecisiete", "Número dieciséis", "Número quince", "Número catorce", "Número trece", "Número doce",
    "Número once", "Número diez", "Número nueve", "Número ocho", "Número siete", "Número seis", "Número cinco", "Número cuatro", "Número tres", "Número dos", "Y el número uno")]
PISTAS += [dict(sfx="mision_completada", en="Nos vemos en Tamriel", vol=.20)]
SFX = {}
# el sello de cada etiqueta cae .75 s después de voltearse (sfx/sello.mp3, de nuestra biblioteca)
_mas = lambda m, s: (m[0], m[1] + s) if isinstance(m, tuple) else (m, s)  # noqa: E731
PISTAS += [dict(sfx="sello", en=_mas(d["marcas"][0], .75), vol=.30) for d in FX if str(d.get("nombre", "")).startswith("etiqueta")]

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
    _TL = [dict(id=_i, de=_v[0], a=_v[1], mp4=f"videos/tes_nunca_vender/atlas/render/{_i}.mp4") for _i, _v in _TL.items()]
_TL.sort(key=lambda x: x["de"])
# U13: VENTANAS de clip real dentro de una toma (atlas/tomas/_ventanas.json, Gavilán): ahí se ve el clip del beat y la toma se
# retoma con `desde`; fundido .3 en cada ventana.
_VENT = os.path.join(_AQUI, "atlas", "tomas", "_ventanas.json")
VENTANAS = _json.load(open(_VENT, encoding="utf-8")) if os.path.exists(_VENT) else {}
# Solo las tomas que el Gavilán avisó como APROBADAS (revisor aparte §R78); un mp4 en render/ sin aviso puede ser de prueba.
APROBADAS = {_x["id"] for _x in _TL if os.path.exists(os.path.join(_RAIZ, _x["mp4"]))}   # sin mp4 tampoco entran sus sonidos

# mis efectos que sobran cuando la toma Atlas de ese tramo está aprobada: {id de la toma: [ancla `en` del efecto]}
_QUITA = {
    "at_gancho": ["la llave de un portal", "el veneno de un emperador, y", "y un disfraz para colarte"],
}
_FUERA = {a for x in _TL if os.path.exists(os.path.join(_RAIZ, x["mp4"])) for a in _QUITA.get(x["id"], [])}   # solo si la toma ya está dibujada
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
_VOL = {"at_cadena": .28, "at_pared_baja": .27, "at_osa_ruge": .27, "at_osa_avisa": .33, "at_spriggan_cura": .35}   # 31-dic: _nivel_fx, a ≥ 7 dB de la voz
# (los wav de atlas/sfx/listo se pasan a sfx/at_<nombre>.mp3 con _sonidos.py)
for _x in _TL:
    _j = os.path.join(_RAIZ, os.path.splitext(_x["mp4"])[0] + "_sfx.json")
    if _x["id"] in APROBADAS and os.path.exists(_j):
        for _s in _json.load(open(_j, encoding="utf-8")):
            _t, _n = _x["de"] + _s["t"], "at_" + os.path.splitext(os.path.basename(_s["sonido"]))[0]
            if any(_a <= _t < _b for _a, _b, *_ in VENTANAS.get(_x["id"], [])):
                continue                     # ahí se ve el clip real, no la toma
            PISTAS.append(dict(sfx=_n, en=round(_t, 3), vol=round(_s["volumen"] * _VOL.get(_n, _VOL_BASE), 3)))

