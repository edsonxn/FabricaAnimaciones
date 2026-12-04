# -*- coding: utf-8 -*-
"""Capa 2D (U17) y SFX de la demo «Páramos de Poniente»: montaje.py la carga con `cargar(globals())`.
Cada evento: @ev(segundo_global, duración, toma) → función(img, t_local, A, g); A(ancla) = (x, y) en píxeles o None.
Las anclas salen de atlas/tomas.py (las dejaron los directores del flujo disenar-tomas-3d, 3-dic; integrado el 4-dic);
si un ancla no está en cuadro, la pieza no se dibuja o va a su caja fija. SFX: pon(nombre de sfx_biblioteca, segundo,
volumen, duración). Datos en pantalla: _investigacion.md (nada de memoria, R04.9)."""
from PIL import ImageDraw as _ID


def cargar(G):
    M, ev, pon, W_, F, E, LISTA = G["M"], G["ev"], G["pon"], G["W_"], G["F"], G["E"], G["LISTA"]
    _ico, _cara, _tv, Clip, TV = G["_ico"], G["_cara"], G["_tv"], G["Clip"], G["TV"]

    # ================================================================ A_reinos (frases 0-1)
    tv_molinos = _tv("01b_granja_molinos", W_(1, "Molinos", 0, -.1), 3.4, 2.0)

    @ev(W_(1, "Molinos", 0, -.1), 3.4, "A_reinos")
    def _a_tarjeta(img, t, A, g):
        M.tarjeta_video(img, t, tv_molinos.cuadro(g), "Páramos de Poniente", "Molinos y granjas · WoW clásico", dur=3.4)

    @ev(1.4, 11.7, "A_reinos")
    def _a_epoca(img, t, A, g):
        M.pildora_epoca(img, t, "ANTES · PONIENTE PRÓSPERO", "naranja", dur=11.7)

    @ev(W_(0, "Bosque", 0, .35), 1.6, "A_reinos")
    def _a_elwynn(img, t, A, g):
        if A("elwynn"):
            M.rotulo(img, t, A("elwynn"), "BOSQUE DE ELWYNN", "al este · el corazón del reino", dur=1.6)

    @ev(W_(0, "Ventormenta", 0, .2), 2.2, "A_reinos")
    def _a_vent(img, t, A, g):
        if A("ventormenta"):
            M.rotulo(img, t, A("ventormenta"), "VENTORMENTA", "la capital · a un paso", dur=2.2, lado="arriba")

    @ev(W_(0, "Poniente", 0, .1), 2.6, "A_reinos")
    def _a_poniente(img, t, A, g):
        if A("poniente"):
            M.rotulo_zona(img, t, A("poniente"), "PÁRAMOS DE PONIENTE", "EL GRANERO DEL REINO", dur=2.6,
                          color_etiqueta=(176, 120, 24))

    @ev(W_(1, "granjas", 0, .15), 2.2, "A_reinos")
    def _a_granjas(img, t, A, g):
        if A("granjas"):
            M.placa_nombre(img, t, A("granjas"), "Finca de Saldean", "granja de familia", dur=2.2)

    pon("ramses_ii__whoosh_suave_1", .3, .25)                                    # el papel se endereza
    pon("terror_ben_drowned__piedra", W_(0, "Bosque", 0, -.1), .2)               # sube Elwynn
    pon("got_joffrey__campanas", W_(0, "Ventormenta", 0, .05), .1, dur=2.2)      # bandera de la capital
    pon("terror_ben_drowned__piedra", W_(0, "páramos", 0, -.15), .32)            # sube la losa de Poniente
    pon("duo_promo_60__florece", W_(0, "granero", 0, -.05), .14)                 # ★ las parcelas se encienden en oro
    pon("historia_aztecas__whoosh_2", W_(0, "reino", 0, -.1), .2)                # ★ la cosecha va a Ventormenta
    for k in range(3):
        pon("historia_aguascalientes__pop_%d" % (k % 4 + 1), W_(1, "Molinos", 0, -.03) + k * .12, .14)
        pon("historia_aguascalientes__pop_%d" % ((k + 1) % 4 + 1), W_(1, "granjas", 0, -.03) + k * .12, .14)
    for k in range(7):
        pon("historia_aguascalientes__pop_%d" % (k % 4 + 1), W_(1, "campos", 0, -.03) + k * .08, .09)
    pon("tes_cosas_nunca__gallina", W_(1, "familia"), .12)                        # granjas de familia
    pon("wow_estofado_poniente__rafaga", W_(1, "campos", 0, .05), .16, dur=1.4)  # viento en el trigo
    pon("duo_promo_60__brillo_a", W_(1, "campos", 0, .15), .12)                  # parcela de Molsen
    pon("duo_promo_60__brillo_a", W_(1, "mar", 0, -.2), .12)                     # parcela de Alexston
    pon("wow_estofado_poniente__ola", W_(1, "mar", 0, -.05), .18, dur=1.4)       # «hasta el mar»
    pon("duelo_cuerpo__niebla", W_(1, "O", 0, -.05), .35, dur=1.6)               # «O eso eran»: se apaga

    # ================================================================ B_granjas (frases 2-5)
    @ev(W_(2, "granja"), 2.3, "B_granjas")
    def _b_molsen(img, t, A, g):
        if A("molsen"):
            M.rotulo(img, t, A("molsen"), "GRANJA DE MOLSEN", "ocupada por la Hermandad", dur=2.3)

    @ev(W_(3, "Sejade"), 2.4, "B_granjas")
    def _b_cejade(img, t, A, g):
        if A("cejade"):
            M.rotulo(img, t, A("cejade"), "PLANTACIÓN DE CEJADE", "abandonada", dur=2.4)

    @ev(W_(3, "reloj"), 1.6, "B_granjas")
    def _b_reloj(img, t, A, g):
        if A("reloj"):
            M.icono_dato(img, t, A("reloj"), _ico("inv_misc_pocketwatch_01"), "Reloj de bolsillo", dur=1.6)

    @ev(W_(3, "regalo"), 2.6, "B_granjas")
    def _b_regalo(img, t, A, g):
        M.carta(img, t, _ico("inv_misc_pocketwatch_01"), "Reloj de bolsillo", "Regalo de bodas del padre de Verna", dur=2.6)

    @ev(W_(4, "aldean"), 2.8, "B_granjas")
    def _b_saldean(img, t, A, g):
        if A("saldean"):
            M.placa_nombre(img, t, A("saldean"), "Los Saldean", "se quedaron", dur=2.8)

    @ev(W_(4, "Gryan"), 2.9, "B_granjas")
    def _b_gryan(img, t, A, g):                                                  # R44: se ve la CARA
        if A("gryan"):
            M.medallon(img, t, A("gryan"), _cara("gryan"), "Gryan Mantorrecio", "Milicia Popular", dur=2.9, lado="arriba")

    @ev(W_(5, "retiró", 0, 1.45), 1.65, "B_granjas")
    def _b_vent(img, t, A, g):
        if A("ventormenta"):
            M.rotulo(img, t, A("ventormenta"), "VENTORMENTA", "", dur=1.65)

    @ev(W_(5, "caro"), 1.1, "B_granjas")
    def _b_caro(img, t, A, g):
        if A("caro"):
            M.icono_dato(img, t, A("caro"), _ico("inv_misc_coin_01"), "Demasiado caro", dur=1.1)

    pon("wow_estofado_poniente__rafaga", W_(2, "ocupan", 0, -.05), .3)          # el estandarte rojo sube en Molsen
    pon("wow_estofado_poniente__buitre", F(2) + .4, .16)
    for k in range(4):
        pon("historia_aguascalientes__pop_%d" % (k % 4 + 1), W_(2, "Hoy") + k * .15, .12)
    for k in range(6):
        pon("historia_aguascalientes__pop_%d" % (k % 4 + 1), E(2) + .35 + k * .12, .12)
    pon("historia_aguascalientes__pasos_1", W_(3, "huyeron", 0, -.05), .2, dur=1.3)
    pon("duo30_lienzo__madera", W_(3, "huyeron", 0, .1), .2, dur=1.5)               # ★ la carreta de los Cejade (4-dic)
    pon("historia_aguascalientes__clink", W_(3, "reloj", 0, .05), .3)            # el reloj olvidado
    pon("duelo_cuerpo__niebla", W_(4, "Solo", 0, -.05), .18, dur=.8)             # las vecinas se apagan a fantasma
    for k in range(7):
        pon("historia_aguascalientes__pop_%d" % (k % 4 + 1), W_(4, "aldean") + k * .08, .12)
    pon("terror_ben_drowned__piedra", W_(4, "resiste", 0, -.1), .5)              # ★ la torre sube
    pon("ramses_ii__piedra_arrastre_2", W_(4, "resiste", 0, -.05), .3, dur=1.6)
    pon("wow_addons_forever__mision_aceptada", W_(4, "armó", 0, -.05), .32)      # la Milicia Popular
    pon("wow_estofado_poniente__fuego", F(5) - .1, .4, dur=6.0)                  # quemó los campos
    pon("historia_aguascalientes__pasos_2", W_(5, "retiró", 0, -.1), .25, dur=1.6)     # la guardia se retira
    pon("duo_promo_60__whoosh_a", W_(5, "retiró", 0, 1.3), .22)
    pon("historia_aguascalientes__clink", W_(5, "caro", 0, -.05), .22)

    # ================================================================ clip 6 + C_albaniles (frases 6-10)
    @ev(F(7) - .35, E(10) - F(7) + .7, "C_albaniles")
    def _c_epoca(img, t, A, g):
        if g < W_(10, "Así", 0, -.2):
            M.pildora_epoca(img, t, "AÑOS ATRÁS · TRAS LA GUERRA", "naranja", dur=W_(10, "Así", 0, -.2) - (F(7) - .35))
        else:
            M.pildora_epoca(img, g - W_(10, "Así", 0, -.2), "HOY · PONIENTE", "cian", dur=E(10) + .35 - W_(10, "Así", 0, -.2))

    g_vc = W_(7, "Edwin", 0, -.07)
    # 4-dic: tarjeta-FOTO con la CARA (§R44); el clip 08 del camarote lo deja diminuto en la oscuridad, sin cara
    @ev(g_vc, 4.3, "C_albaniles")
    def _c_vancleef(img, t, A, g):                                              # a la derecha de la ciudad, sin tapar la píldora
        M.tarjeta_foto(img, t, A("muro"), _cara("vancleef"), "Edwin VanCleef", "maestro de la Hermandad de los Albañiles",
                       dur=4.3)

    @ev(W_(8, "nobles", 0, .06), 4.0, "C_albaniles")
    def _c_fuente(img, t, A, g):
        M.cintilla_fuente(img, t, "Baros Alexston, misión «Bazil Thredd» (WoW clásico): los nobles se negaron a pagarles",
                          dur=4.0)

    @ev(W_(8, "negaron", 0, .1), 3.0, "C_albaniles")
    def _c_veredicto(img, t, A, g):
        if A("muro"):
            M.placa_veredicto(img, t, A("muro"), "NO LES PAGARON", dur=3.0)

    @ev(W_(8, "reina", 0, .13), 2.4, "C_albaniles")
    def _c_tiffin(img, t, A, g):
        if A("golpe"):
            M.tarjeta_foto(img, t, A("golpe"), _cara("tiffin"), "Reina Tiffin Wrynn", "murió en el motín · 15 ADP", dur=2.4)

    @ev(W_(10, "oro"), 2.6, "C_albaniles")
    def _c_oro(img, t, A, g):
        if A("jango"):
            M.icono_dato(img, t, A("jango"), _ico("inv_misc_coin_02"), "Mina de Jango", dur=2.6, lado="der")
        if t > .12 and A("costa_oro"):
            M.icono_dato(img, t - .12, A("costa_oro"), _ico("inv_misc_coin_02"), "Costa del Oro", dur=2.48, lado="izq")

    @ev(W_(10, "Parrío"), 1.45, "C_albaniles")
    def _c_gnoll(img, t, A, g):
        if A("gnoll"):
            M.placa_nombre(img, t, A("gnoll"), "Minero Zarparrío", "gnoll · Costa del Oro", dur=1.45, color=M.ROJO_PNJ)

    pon("duo_promo_60__whoosh_a", LISTA["C_albaniles"][0] - .12, .26)
    pon("historia_aztecas__tambor_1", W_(7, "Horda", 0, -.05), .3)               # suben los grunts
    pon("historia_aguascalientes__terremoto", W_(7, "arrasó", 0, -.1), .3, dur=2.0)     # la Horda arrasa
    pon("historia_aguascalientes__pop_1", W_(7, "Hermandad", 0, .05), .14)      # se clava la primera estaca
    t0s, t1s = W_(7, "piedra", 0, .12), W_(8, "terminaron", 0, .12)              # ★ un golpe por sillar (44 sillares)
    p0 = W_(7, "piedra", 1) - W_(7, "piedra", 0)
    for i in range(44):
        ts = t0s + i * p0 if i < 2 else t0s + p0 + (t1s - t0s - p0) * ((i - 1) / 42) ** .6
        if i < 2 or i % 3 == 0 or i == 43:
            pon("ramses_ii__cincel_piedra_%d" % (i % 2 + 1), ts - .02, .2 if i < 2 else .1)
    pon("historia_aguascalientes__brillo_2", t1s, .25)                           # la luz dorada recorre el muro
    pon("historia_aguascalientes__multitud", W_(8, "motín", 0, -.2), .3, dur=2.4)
    pon("duo_promo_60__whoosh_b", W_(8, "piedra", 0, -.02), .3)                  # la piedra sale volando
    pon("historia_aguascalientes__impacto_1", W_(8, "mató", 0, .02), .42)        # y cae
    pon("tes_misiones_nunca__sello", W_(8, "negaron", 0, .15), .4)              # placa: no les pagaron
    pon("historia_aguascalientes__pasos_1", W_(9, "sacó", 0, -.05), .28, dur=2.6)      # el éxodo
    pon("terror_ben_drowned__piedra", W_(9, "Hermandad", 0, -.05), .3)           # los sillares se hunden
    pon("terror_ben_drowned__piedra", W_(9, "Poniente", 0, -.2), .3)             # sube la losa de Poniente
    for p_ in ("granjeros", "minas", "contrató"):
        pon("duo_promo_60__tarjeta", W_(10, p_, 0, -.05), .2)
    pon("duo_promo_60__monedas", W_(10, "oro"), .25)
    for k in range(6):
        pon("historia_aguascalientes__pop_%d" % (k % 4 + 1), W_(10, "Nolstar") + k * .1, .12)

    # ================================================================ D_viaje (frase 11)
    @ev(W_(11, "Arroyo", 0, -.05), 2.2, "D_viaje")
    def _d_arroyo(img, t, A, g):
        if A("arroyo"):
            M.rotulo(img, t, A("arroyo"), "ARROYO DE LA LUNA", "pueblo abandonado", dur=2.2)

    @ev(W_(11, "Minas", 0, -.05), 1.2, "D_viaje")
    def _d_minas(img, t, A, g):
        if A("entrada"):
            M.icono_dato(img, t, A("entrada"), _ico("trade_mining"), "MINAS DE LA MUERTE", dur=1.2)

    pon("cohete_crs30__viento", F(11) - .2, .35, dur=5.0)                        # pueblo fantasma: el remolino
    pon("historia_aguascalientes__pop_2", W_(11, "guarida", 0, -.03), .14)       # brota la vagoneta
    pon("duo_promo_60__whoosh_b", W_(11, "pueblo", 0, -.1), .3)                  # arranca el viaje
    pon("duelo_cuerpo__niebla", LISTA["D_viaje"][1] - .2, .4, dur=1.5)           # niebla → clip

    # ================================================================ E1_minas (frase 12)
    e1_0, e1_1 = LISTA["E1_minas"]
    e1_mina, e1_hoy = W_(12, "mina", 0, .1), W_(12, "Hoy", 0, -.15)
    e1_gob, e1_tra, e1_fon = W_(12, "goblins", 0, -.04), W_(12, "trabajan", 0, -.06), W_(12, "fondo", 0, -.05)
    cara_goblin = _cara("gilnid")              # caras/gilnid.jpg: Gilnid <El fundidor> (warcraft.wiki.gg File:Gilnid.jpg), R44
    tv_maquina = _tv("06b_minas_maquina_goblin", e1_tra, 1.6, 3.0)

    @ev(e1_0, e1_1 - e1_0, "E1_minas")
    def _e1_epoca(img, t, A, g):
        if g < e1_hoy:
            M.pildora_epoca(img, t, "ANTES DE LA PRIMERA GUERRA", "naranja", dur=e1_hoy - e1_0)
        else:
            M.pildora_epoca(img, g - e1_hoy, "HOY · LOS DEFIAS", "cian", dur=e1_1 - e1_hoy)

    @ev(e1_0 + .15, 2.6, "E1_minas")
    def _e1_fuente(img, t, A, g):
        M.cintilla_fuente(img, t, "FUENTE · Guía de mazmorras, piso 1 · descripción oficial de las Minas", dur=2.6)

    @ev(e1_mina, e1_hoy - .05 - e1_mina, "E1_minas")
    def _e1_oro(img, t, A, g):     # «Once the greatest gold production center in the human lands» (descripción oficial)
        if A("mina"):
            M.rotulo(img, t, A("mina"), "MINAS DE LA MUERTE", "el mayor centro de oro de las tierras humanas",
                     dur=e1_hoy - .05 - e1_mina, lado="arriba", linea=90)

    @ev(e1_gob, 1.8, "E1_minas")
    def _e1_goblins(img, t, A, g):  # R34/U9: «goblins» SE VE, con línea punteada a la pasarela
        M.tarjeta_foto(img, t, A("goblins"), cara_goblin, "Goblins al servicio de los Defias",
                       "Gilnid <El fundidor>, jefe de la fundición", caja=(34, 86), ancho=556, dur=1.8, giro=-1.5)

    @ev(e1_tra, 1.6, "E1_minas")
    def _e1_maquina(img, t, A, g):  # «trabajan»: la máquina goblin FUNCIONANDO (U9/U13)
        M.tarjeta_video(img, t, tv_maquina.cuadro(g), "Máquina goblin", "en las Minas de la Muerte", dur=1.6, x=1530, y=28,
                        ancho=360)

    @ev(e1_fon, e1_1 - e1_fon, "E1_minas")
    def _e1_fondo(img, t, A, g):
        if A("puerta"):
            M.rotulo(img, t, A("puerta"), "AL FONDO", "tras la fundición: la puerta de la Cala del Acorazado",
                     dur=e1_1 - e1_fon, lado="izq", linea=300, color=(196, 52, 36))

    pon("er_radagon_atrocidades__revela", W_(12, "oro", 0, -.1), .18, dur=2.2)    # ★ se encienden las vetas
    pon("sonic_exe__polvo", W_(12, "Hoy", 0, -.02), .28)                          # y se apagan
    pon("duo30_lienzo__madera", W_(12, "vagonetas", 0, -.05), .3, dur=1.4)        # la vagoneta rueda
    pon("terror_ben_drowned__piedra", W_(12, "goblins", 0, -.12), .2)             # sube la pasarela
    pon("duo_promo_60__tarjeta", e1_gob + .02, .2)                                # tarjeta del goblin
    pon("er_radagon_atrocidades__martillo", W_(12, "trabajan", 0, -.04), .22)     # ★ la fragua
    pon("got_joffrey__copa", W_(12, "trabajan", 0, .48), .28)                     # el ancla cae al pozo
    pon("mods_ia_fusion__golpe2", W_(12, "puerta", 0, -.03), .35)                 # fogonazo al fondo → clip
    pon("caxcan_mixton__canonazo", E(12) - .05, .7)                               # «…que se abre a cañonazos» (R17)
    pon("historia_aztecas__canonazo", W_(13, "puerta", 0, .4), .55)             # tras «puerta» (con .1 la tapaba: Whisper oía «muerte»; 4-dic)

    # ================================================================ E2_cala (frases 14-15)
    @ev(W_(15, "nombre", 0, -.1), 2.6, "E2_cala")
    def _e2_placa(img, t, A, g):                # la placa verde del juego SIN nombre: no se le inventa uno al barco
        if A("barco"):
            M.placa_nombre(img, t, A("barco"), "· · ·", dur=2.6)

    @ev(W_(15, "juego", 0, -.05), 2.9, "E2_cala")
    def _e2_veredicto(img, t, A, g):
        xy = A("barco")
        M.placa_veredicto(img, t, (xy[0], xy[1] + 80) if xy else None, "sin nombre en el juego", dur=2.9)

    @ev(W_(15, "puerta", 0, .12), 3.2, "E2_cala")
    def _e2_puerta(img, t, A, g):               # NO MENTIR: la puerta no está dibujada en el mapa
        if A("puerta"):
            M.rotulo(img, t, A("puerta"), "PUERTA AL MAR", "esquema · el mapa no la dibuja", dur=3.2, lado="abajo", linea=50)

    pon("terror_ben_drowned__agua", F(14) - .2, .3, dur=3.6)                     # la cala
    pon("terror_ben_drowned__piedra", W_(14, "Cala", 0, -.05), .3)               # sube la cala
    for k in range(5):
        pon("historia_aguascalientes__pop_%d" % (k % 4 + 1), W_(14, "Cala", 0, .3) + k * .1, .14)
    pon("wow_estofado_poniente__rafaga", W_(14, "guerra", 0, -.05), .28)         # estandarte
    pon("er_radagon_atrocidades__campana", W_(14, "barco", 0, -.1), .2)
    pon("ramses_ii__piedra_arrastre_2", W_(15, "puerta", 0, -.1), .3, dur=1.2)   # sube la compuerta
    pon("duo30_lienzo__agua", W_(15, "zarpe", 0, -.2), .3, dur=2.0)
    pon("tes_misiones_nunca__sello", W_(15, "juego", 0, .1), .35)                # veredicto

    # ================================================================ clip 16 + F_carta + F_regreso (frases 16-19)
    def _tacha(img, t, xy, tam=78):                       # tachón rojo que crece en .15 s sobre el ícono
        k = min(1.0, max(0.0, t / .15))
        if k <= 0 or xy is None:
            return
        d = _ID.Draw(img)
        x0, y0 = xy[0] - tam * .55, xy[1] - tam * .55
        d.line([(x0, y0), (x0 + tam * 1.1 * k, y0 + tam * 1.1 * k)], fill=(200, 30, 24, 255), width=9)

    @ev(W_(17, "carta", 0, -.05), 3.2, "F_carta")
    def _f_carta(img, t, A, g):                 # su texto no lo transcribe ninguna fuente: solo el destinatario (TT item/2874)
        M.carta(img, t, _ico("inv_letter_15"), "Una carta sin enviar", "Para Baros Alexston, arquitecto de la ciudad. "
                "Inicia la misión «La carta sin enviar».", dur=3.2)

    _d_baros = W_(17, "arquitecto", 0, -.1) - W_(17, "Varos", 0, .05)

    @ev(W_(17, "Varos", 0, .05), _d_baros, "F_carta")
    def _f_baros(img, t, A, g):
        M.tarjeta_foto(img, t, A("baros"), _cara("baros"), "BAROS ALEXSTON", sub="SU VIEJO COMPAÑERO ALBAÑIL", dur=_d_baros)

    @ev(W_(17, "arquitecto"), 2.4, "F_carta")
    def _f_arq(img, t, A, g):
        if A("baros"):
            M.placa_nombre(img, t, A("baros"), "Baros Alexston", "arquitecto de la ciudad", dur=2.4)

    @ev(W_(19, "Poniente"), 3.2, "F_regreso")
    def _f_poniente(img, t, A, g):
        if A("poniente"):
            M.rotulo(img, t, A("poniente"), "PÁRAMOS" if t < .25 else "PÁRAMOS DE PONIENTE", "Campos quemados y tierra salada",
                     dur=3.2)

    for _pal, _ic, _tx, _an in (("dragón", "inv_misc_head_dragon_black", "¿Un dragón?", "dragon"),
                                ("plaga", "inv_misc_bone_humanskull_01", "¿La Plaga?", "plaga")):
        @ev(W_(19, _pal), 1.5, "F_regreso")
        def _f_dato(img, t, A, g, ic=_ic, tx=_tx, an=_an):
            xy = A(an)
            if xy:
                M.icono_dato(img, t, xy, _ico(ic), tx, dur=1.5)
                if .39 <= t <= 1.35:
                    _tacha(img, t - .39, xy)

    pon("wow_estofado_poniente__portazo", F(16) + 1.9, .25)                      # entra al camarote
    pon("wow_estofado_poniente__pergamino", W_(17, "carta", 0, -.1), .45)        # la carta sin enviar
    pon("historia_aztecas__whoosh_2", W_(17, "Varos", 0, -.1), .22)              # sube a Ventormenta
    pon("historia_aguascalientes__pop_1", W_(18, "llevas", 0, .02), .3)          # el «?» sobre la torre
    pon("wow_addons_forever__mision_completada", W_(18, "dice", 0, -.1), .45)    # entrega a Gryan (sonido del juego)
    pon("duo_promo_60__whoosh_a", E(18) + .15, .25)                              # REGRESO: sale del clip
    pon("ramses_ii__piedra_arrastre_2", W_(19, "No", 0, -.05), .18, dur=1.0)     # el diorama se asienta
    pon("duo_promo_60__lapiz", W_(19, "dragón", 0, .39), .3, dur=.5)             # tachones
    pon("duo_promo_60__lapiz", W_(19, "plaga", 0, .39), .3, dur=.5)
    pon("historia_aztecas__papel_2", W_(19, "arruinó", 0, .25), .4, dur=1.2)     # ★ el rollo rueda y se desenrolla
    pon("wow_tres_noches__pluma", W_(19, "sin"), .4, dur=.7)                     # SIN PAGAR a mano
    pon("er_radagon_atrocidades__campana", E(19) + .3, .35)
