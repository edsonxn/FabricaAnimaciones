# -*- coding: utf-8 -*-
"""Planos de «Una más y me duermo» (cap. 3). Una línea = un corte: segundos ; cámara ; qué se ve ; voz o sonido.
Ritmo pedido por Edson (29-dic): «animaciones rapidas o sea energeticas cambios de camara y animacion rapidas para no aburrirnos» (Grim: un corte cada 2,2-3,2 s; Gorak's Guide: 1,2-1,8 s).
Cámara: G general · M medio · P cara · D detalle · R ras del piso · C cenital | zg zoom de golpe · br barrido · sg sigue corriendo · em empuje · gi giro · sc sacudida · Q quieta (el plano del chiste, máx. 1-2 por escena).
python planos.py → mide el ritmo y escribe planos.md"""
import re
P = {}
P["1 EL NOMBRE [4P]"] = """
1.2;G em;Negro, se prende la creación: orco en calzones cae de golpe en pose;golpe de música
1.0;P zg;colmillos, ceja arriba;THRALLDOS: Soy un guerrero de la Horda.
1.0;R gi;bíceps, giro completo;
1.4;M em;mano al cielo;THRALLDOS: Y mi nombre será leyenda.
.9;D;se escribe «Thrall»;clic
.9;D zg;«Ese nombre no está disponible»;error
.7;P;se le cae un brazo;
.8;D zg;«Thrall2» → «Los nombres solo pueden contener letras»;error
.7;M;se le cae el otro brazo;
.9;D zg;«Thralll» → «No puedes usar la misma letra tres veces seguidas»;error
.8;G;ya está encorvado;
1.6;D;«Thralldos». «Personaje creado»;clic
2.4;P Q;voltea despacio a la cámara;THRALLDOS: Dos.
2.0;M sc;le cae al lado otro orco idéntico, misma pose, mismo discurso: «Thralltres»;THRALLTRES: Mi nombre será leyenda.
1.4;P zg;se le cae el brazo;THRALLTRES: Tres.
2.6;G sc;llueven más, de Thrallcuatro a Thrallocho, con el nombre verde encima; a todos se les cae la pose a la vez;caídas"""
P["2 ACEPTAR SIN LEER"] = """
1.5;G br;valle rojo, pasa volando hasta KALTUNK con los brazos abiertos;música de Durotar
1.0;P em;Kaltunk toma aire, solemne;
.5;D zg;ventana de misión, clic;clic
.4;D;otro clic;clic
.4;D;otro clic;clic
1.0;G sg;seis reclutas salen disparados, polvo;
1.5;P Q;Kaltunk con la boca abierta y el dedo en alto;viento
1.2;R sg;pies de orco corriendo;
1.6;M sg;THRALLDOS corre decidido;THRALLDOS: ¿A dónde vamos?
2.0;M sg;VIEJOSABIO a su lado;VIEJOSABIO: No sé. Yo te sigo a ti.
.8;R sc;frenón de los seis, chocan en fila;frenón
1.2;G zg;a lo lejos TOMASGARCIA sigue leyendo;
1.3;P;mueve los labios, dedo en el renglón;murmullo de trol
1.2;M;THRALLDOS entrecierra los ojos;THRALLDOS: ¿Qué hace?
2.2;M Q;los dos lo miran con lástima;VIEJOSABIO: Está leyendo."""
P["3 LA FILA DEL JABALÍ"] = """
1.4;C br;vuela sobre una fila larguísima;
1.0;R br;cuarenta pares de botas en línea;
1.4;M sg;THRALLDOS llega corriendo;THRALLDOS: ¿Es la fila del jabalí?
2.4;M;CURITA sentada, sorbo;CURITA: Sí. Va después del trol.
.8;P zg;el trol saluda;
1.0;D em;pedacito de tierra vacía, tiembla;
.6;R sc;¡plop!, sale el jabalí;gruñido
.8;P zg;ojos del jabalí;
.9;G zg;cuarenta caras encima;
.9;P;el jabalí traga saliva;viento
1.0;R;escarba para volver a meterse;
.5;D sc;¡PUM!;golpe
1.1;M;ORCO DE LA FILA, brazo en alto;ORCO: ¡Siguiente!
.8;R;cuarenta botas dan un paso a la vez;paso
2.8;M;VIEJOSABIO suspira;VIEJOSABIO: Antes hacíamos fila dos días.
1.3;M;THRALLDOS;THRALLDOS: ¿Y valía la pena?
2.82;P Q;lo piensa de verdad;VIEJOSABIO: No. Eran buenos tiempos.
.6;R;sale otro jabalí;gruñido
.5;G br;SINSUEÑO cruza, raya de polvo;golpe
.8;D zg;«¡Felicitaciones, has alcanzado el nivel 2!»;subida de nivel
1.6;G Q;cuarenta cabezas lo siguen a la vez;"""
P["4 YA VENGO"] = """
.6;D zg;«Tomasgarcia se une al grupo»;invitación
.5;D zg;«Miomio…»;invitación
.5;D zg;«Curita…»;invitación
1.2;G zg;marcador enorme: Medallón del Filo Ardiente 0/1;tambor
1.0;R gi;los cinco en formación heroica;música heroica
1.3;P em;THRALLDOS, puño arriba;THRALLDOS: Hoy, juntos…
1.8;P Q;cambia de cara;THRALLDOS: Ya vengo. Dos minutos.
.7;D zg;«Ahora estás Ausente»;música cortada
1.0;M;tieso, puño arriba;
.7;R sc;el jabalí le pega en la espinilla;mordida
.5;D sc;toc;mordida
1.0;G;los cuatro miran al jabalí, miran al orco;
.6;G;el sol cruza el cielo a toda velocidad;
.5;G;sombra que gira, le crece hierba;
.6;G;noche; un pájaro en su puño;
1.0;R Q;el jabalí pega sentado, agotado;mordida
.9;M br;DESCONOCIDO llega corriendo;
2.0;M;se encuentran junto a él;DESCONOCIDO: Te dije que en el orco.
.7;D zg;«Ya no estás ausente»;clic
1.6;P zg;abre los ojos;THRALLDOS: Ya. ¿De qué me perdí?
.5;D sc;toc;mordida
.8;G sc;se desploma;muerte de orco
1.3;R Q;el jabalí festeja y se desmaya;"""
P["5 PEONES VAGOS [4P]"] = """
1.1;R em;ZOG ronca, el pie le tiembla;ronquido del peón
.7;M br;THRALLDOS llega girando la cachiporra;
1.0;P zg;grita;THRALLDOS: ¡Despierta, peón!
.4;D sc;POC;cachiporra
1.6;P;chichón que crece;ZOG: ¡Ay! ¿Por qué me pegas?
1.0;M;encoge los hombros;THRALLDOS: Es la misión.
1.0;P zg;ZOG entrecierra los ojos;ZOG: ¿La leíste?
2.6;M Q;los dos voltean despacio a la cámara;THRALLDOS: Nadie la lee.
.5;D sc;hachazo;hacha
.5;R sc;hachazo;hacha
.5;C;leña que se apila;hacha
1.6;M gi;THRALLDOS da vueltas alrededor;THRALLDOS: ¿Y para qué es tanta madera?
1.2;P;sin voltear;ZOG: Para hacer garrotes.
1.5;P zg;frunce el ceño;THRALLDOS: ¿Y para qué tantos garrotes?
2.0;P Q;lo mira como si fuera obvio;ZOG: Para despertarme.
.5;D;talla;
.5;D;lija;
.6;D;sopla el polvo;soplido
1.4;M;se lo entrega con las dos manos, conmovido;
.7;R sc;cae dormido como tabla;ronquido del peón
1.8;M br;MIOMIO entra;MIOMIO: ¿Ya le pegaste? A mí también me lo piden.
.4;D sc;POC;cachiporra
1.5;G zg;se abre: la fila de cuarenta, todos con cachiporra;"""
P["6 NECESIDAD"] = """
.6;M sc;los cuatro golpean a un diablillo;golpe
.5;R;cae;muerte de diablillo
.9;D em;brilla: una toga delicada;brillo
1.4;P zg;CURITA se levanta, ojos de estrella;CURITA: ¡Es para mí!
.8;D zg;«Miomio ha seleccionado Necesidad»;dados
.9;P;a CURITA se le apaga la cara;
1.0;G br;todos voltean;
1.0;M em;MIOMIO: hacha, bigotes, músculo;
1.0;P;CURITA;CURITA: Es una toga.
1.6;P;MIOMIO, muy tranquilo;MIOMIO: Es para mi otro personaje.
1.2;P zg;CURITA;CURITA: ¿Cuál otro personaje?
2.2;P Q;lo piensa;MIOMIO: El que voy a hacer.
.7;D sc;garra rota;MIOMIO: Necesidad.
.7;D sc;pata de escórpido;MIOMIO: Necesidad.
.6;D sc;una piedra;MIOMIO: Necesidad.
1.2;M;CURITA estira la mano: su agua ya no está;
1.2;P zg;MIOMIO con el agua;MIOMIO: Necesidad.
.8;D zg;gorro rosa ridículo;brillo
.7;M;THRALLDOS se lo pone, serísimo;
1.2;P;CURITA;CURITA: ¿Te lo vas a dejar?
2.2;P Q;mirada de héroe, gorro rosa;THRALLDOS: Tiene dos más de armadura."""
P["7 YO CONOZCO EL CAMINO"] = """
.9;G br;noche, luna, los cinco caminan;grillos
1.4;M sg;TOMASGARCIA, hoja en mano;TOMASGARCIA: Aquí dice que la cueva está…
1.4;P zg;VIEJOSABIO le baja la hoja;VIEJOSABIO: Tranquilo, novato.
1.8;R sg;camina como rey;VIEJOSABIO: Yo este juego me lo sé de memoria.
.8;G br;pasan junto a un árbol torcido;
.7;G br;pasan junto al árbol;
.6;G br;el árbol;
.5;G br;el árbol, ya con un letrero: «AQUÍ NO ES»;
1.8;M Q;VIEJOSABIO lee el letrero;VIEJOSABIO: Lo cambiaron de lugar.
1.0;M gi;THRALLDOS mira alrededor;THRALLDOS: ¿Y el novato?
.9;G br;barrido a una cueva encendida justo atrás;fogata
2.0;M;TOMASGARCIA cocina, con mesa puesta;TOMASGARCIA: ¿Quieren jabalí?
2.2;G Q;entran en fila sin verlo a los ojos;pasos"""
P["8 JALA NADA MÁS UNO"] = """
1.0;C br;veinte familiares de espaldas;eco
1.5;P;THRALLDOS susurra;THRALLDOS: Con calma. Nada más uno.
.9;P br;;THRALLDOS: ¿Todos listos?
1.0;M;CURITA se sienta;CURITA: Me falta agua.
.7;P;MIOMIO;MIOMIO: Listo.
1.1;P;TOMASGARCIA, dedo arriba;TOMASGARCIA: Tengo una duda.
.9;P zg;VIEJOSABIO;VIEJOSABIO: ¡Al ataque!
.4;D sc;le pega a uno;golpe
.6;P zg;ése voltea;aviso
.5;P zg;el de atrás;aviso
.4;P zg;el de atrás;aviso
1.0;G em;veinte pares de ojos en cadena hasta el fondo;aviso
.8;P zg;las cinco caras;
.6;R sg;THRALLDOS corre;música heroica
2.0;M gi;salta en cámara lenta, gorro al viento;THRALLDOS: ¡Por la Hor…!
.7;D zg;«Desconectado»;música cortada
1.0;M Q;colgado en el aire;viento
5.0;G Q;PLANO SIN CORTE: abajo pasan todos a toda velocidad: VIEJOSABIO en llamas, MIOMIO recogiendo cosas, CURITA con su agua, TOMASGARCIA ganándole a uno con los ojos cerrados;VIEJOSABIO: ¡No corran! / MIOMIO: Necesidad. / CURITA: Ya casi.
.5;P sc;zarpazo;golpe
.4;D sc;mordida;golpe
.4;P sc;VIEJOSABIO grita;golpe
.4;D sc;el agua se derrama;golpe
.9;G sc;montaña de diablillos;muertes
1.2;C Q;cuatro muertos;
1.1;P;VIEJOSABIO en el piso;VIEJOSABIO: ¿Quién jaló?
1.0;P;MIOMIO;MIOMIO: Fue el sanador.
1.2;P;CURITA;CURITA: ¿Y la protección?
1.0;P;VIEJOSABIO mira arriba;VIEJOSABIO: Está ahí.
1.8;G em;veinte diablillos sentados en círculo, esperándolo;
1.0;P zg;vuelve;THRALLDOS: …¡da!
1.6;R Q;mira abajo, veinte pares de ojos;THRALLDOS: ¿Ganamos?
.6;G sc;cae;
.9;D;negro. POC, POC, POC;cachiporra"""
P["9 LA ÚLTIMA Y ME VOY [4P]"] = """
1.2;G br;mundo gris, cinco fantasmas corren;ambiente fantasma
2.0;M sg;VIEJOSABIO;VIEJOSABIO: Antes corríamos más lejos.
1.0;M sg;CURITA;CURITA: Ya cállate.
.7;D zg;reloj 1:00;campanada
1.6;P;THRALLDOS;THRALLDOS: La última y me voy.
.9;G;los cinco;TODOS: La última.
.5;R sg;entran corriendo;
.4;D sc;negro, golpes;muerte
.8;G br;fantasmas otra vez;
.6;D zg;reloj 2:40;campanada
1.4;P;;THRALLDOS: Ahora sí, la última.
.4;R sg;entran;
.4;D sc;negro;muerte
.6;G br;fantasmas;
.4;R sg;entran;
.3;D sc;negro;muerte
.7;G br;fantasmas;
.7;D zg;reloj 4:15;campanada
1.9;M sg;MIOMIO;MIOMIO: Yo entro a trabajar en dos horas.
1.0;M sg;CURITA;CURITA: Yo en una.
1.0;G sg;nadie deja de correr;
3.2;P sg;THRALLDOS, fantasma con gorro, mira a la cámara;THRALLDOS: No me vean así. Ustedes también."""
P["10 EL NIVEL 60 QUE AYUDA"] = """
.8;G zg;YARROG se levanta, fuego verde;risa de brujo
.4;D sc;hachazo;golpe
.4;P sc;conjuro esquivado;conjuro
.5;R gi;giro de THRALLDOS;golpe
.5;M sc;CURITA cura DE PIE;conjuro
.4;D sc;golpe doble;golpe
.8;D zg;barra de vida: una rayita;
.8;P em;los cinco levantan el arma;música sube
.4;G br;raya: SINSUEÑO a lomo de lobo;lobo
.4;D sc;PUM;muerte de Yarrog
1.1;G Q;los cinco con el arma en alto;
.9;D zg;«No tienes permiso para despojar ese cuerpo»;error
1.2;P zg;THRALLDOS;THRALLDOS: ¡Ése era nuestro!
1.7;R em;SINSUEÑO, armadura que ciega;SINSUEÑO: Ah. ¿Necesitan ayuda?
.7;G zg;los cinco a la vez;LOS CINCO: No.
1.5;P;;SINSUEÑO: Tranquilos. Tengo tiempo.
1.2;G;esperan sentados; él baila;música de baile
.5;R;aparece Yarrog. PUM;golpe
.8;P;;SINSUEÑO: De nada.
.5;R;aparece. PUM;golpe
.7;P;;SINSUEÑO: De nada.
1.4;R Q;aparece con los brazos arriba, rindiéndose;
.4;D sc;PUM;golpe
1.3;P;CURITA;CURITA: ¿Tú cuándo duermes?
1.8;P Q;confundido de verdad;SINSUEÑO: ¿Cuándo qué?
.8;D zg;marcador: 0/1;tambor"""
P["11 DORMIDO SOBRE EL TECLADO"] = """
.8;G;5:30, los cinco cabecean;grillos
.8;D zg;chat: «gggggggggggg»;tecleo atorado
.6;G br;THRALLDOS sale disparado, ojos cerrados;
1.1;M;VIEJOSABIO;VIEJOSABIO: ¿Qué dijo?
1.6;P;MIOMIO, muy serio;MIOMIO: Creo que es la estrategia.
.7;G br;los cuatro detrás;música heroica
1.0;P sg;ronca y corre;ronquido
.4;R sc;atropella un diablillo;golpe
.4;R sc;otro;golpe
.4;R sc;otro;golpe
.6;P zg;Yarrog apenas aparece;
.5;D sc;atropellado;golpe
.7;G sc;los cuatro le caen encima;golpe
1.4;G zg;1/1 gigante, fuegos;misión completa
.7;G br;no se detiene: sale de la cueva;
.5;G br;desierto;
.5;G br;playa;
1.2;M sg;TOMASGARCIA;TOMASGARCIA: ¿A dónde vamos?
1.0;M sg;VIEJOSABIO, con fe;VIEJOSABIO: Él sabe.
2.4;G Q;mar: entran uno por uno;chapuzón, chapuzón, chapuzón, chapuzón, chapuzón"""
P["12 EL PREMIO [4P]"] = """
1.0;G br;amanecer, 7:00;
1.0;R gi;los cinco empapados, heroicos, un pez en el gorro;música de gloria
.9;D em;se abre la ventana, luz en sus caras;abrir misión
1.4;D zg;«Pantalones rasgados»;la música se desinfla
1.4;P;THRALLDOS;THRALLDOS: Son unos pantalones.
.8;P zg;CURITA;CURITA: Rotos.
1.6;G Q;silencio;viento
1.0;P zg;MIOMIO;MIOMIO: Necesidad.
1.4;M;THRALLDOS;THRALLDOS: Bueno. Me voy a dormir.
.9;P;CURITA;CURITA: Yo también.
1.0;P;VIEJOSABIO;VIEJOSABIO: Buenas noches.
1.4;G Q;nadie se mueve, se miran de reojo;
1.6;P zg;TOMASGARCIA;TOMASGARCIA: Aquí dice que hay otra.
.6;G br;los cuatro ya no están, polvo;
.8;M;TOMASGARCIA se va detrás, leyendo;pasos
1.2;M;queda ZOG;
1.0;R em;camina hacia la cámara, garrote en mano;pasos
1.4;P Q;pega la cara a la pantalla, sonríe;
1.0;P zg;;ZOG: ¡Despierta, peón!
.5;D sc;POC: la pantalla se estrella;cachiporra y vidrio
1.0;D;negro;alarma del reloj
3.0;G;título NADIE LEE LA MISIÓN;música de la Horda
1.0;C br;la fila de cuarenta;
1.0;R br;gorro rosa y pantalones rotos;
2.4;M Q;;THRALLDOS: ¿Es la fila del jabalí?"""
def _lee(b): return [[y.strip() for y in (l + ";;;").split(";")[:3]] + [";".join(l.split(";")[3:]).strip()] for l in b.strip().split("\n")]
def _n(t):
    import unicodedata; t = unicodedata.normalize("NFD", re.sub(r"\[[^\]]*\]", "", t).lower()); return " ".join(re.findall(r"[a-zñ0-9]+", "".join(c for c in t if unicodedata.category(c) != "Mn")))
_U = {}
def grabado(y):
    """«PERSONAJE: texto» → (línea de audio/lineas, segundos) o None; las escenas 1 y 3 tienen las suyas en audio/guia"""
    import json, os
    if not _U:
        for f in ("dur", "dur_resto"):
            q = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audio/lineas", f + ".json"); _U.update({k: (_n(v["texto"]), v["dur"], {"R": "THRALLDOS", "V": "VIEJOSABIO", "Z": "ZOG", "tomas": "TOMASGARCIA", "curita": "CURITA", "mio": "MIOMIO", "sinsu": "SINSUEÑO"}.get(v.get("voz") or k.split("_")[0])) for k, v in json.load(open(q, encoding="utf-8")).items()} if os.path.exists(q) else {})
    m = re.match(r"([A-ZÑ ]+): (.*)", y); c = [k for k, (t, d, w) in _U.items() if m and t == _n(m[2]) and w == m[1]]; return [(k, _U[k][1]) for k in c]
def lee(b, medido=True):
    """Los segundos escritos son la base; aquí cada plano recibe lo que necesita: golpe = tal cual; voz = lo que tarda en decirse + aire; letrero = lo que tarda en leerse; quieto = aguanta la risa."""
    L = _lee(b)
    for x in L:
        d = float(x[0]); v = sum(len(re.sub(r"^[^:]+: ", "", y)) for y in x[3].split(" / ")) if re.match(r"[A-ZÑ ]+: ", x[3]) else 0; t = sum(map(len, re.findall(r"«([^»]+)»", x[2])))
        if "sc" in x[1].split() and not v: n = d
        else: n = d * (1.35 if "Q" in x[1].split() else 1.25)
        if v and d < 4: n = max(n, v / 14 + .45)
        g = [grabado(y) for y in x[3].split(" / ")] if v else []
        if g and all(g) and medido: n = max(d if "sc" in x[1].split() else d * 1.1, sum(q[0][1] for q in g) + .1 * len(g) + .2)   # voz ya grabada: manda lo que dura de verdad
        if t: n = max(n, min(2.6, .6 + t / 26))
        x[0] = f"{n:.1f}"
    return L
if __name__ == "__main__":
    out = ["# PLANOS · «Una más y me duermo» (generado por planos.py; no editar aquí)", ""]; T = N = 0; D = []
    for k, b in P.items():
        L = lee(b, k[:2] not in ("1 ", "3 ")); d = [float(x[0]) for x in L]; ch = sum(len(re.sub(r"^[^:]+: ", "", v)) for *_, x in L if ":" in x for v in x.split(" / ")); q = sum("Q" in x[1].split() for x in L)
        print(f"{sum(d):5.1f}s {len(d):3d} planos  media {sum(d)/len(d):.2f}  max {max(d):.1f}  quietos {q}  voz {ch/16:.0f}s ({ch/16/sum(d)*100:.0f}%)  {k}")
        for x in L:
            v = sum(len(re.sub(r"^[^:]+: ", "", y)) for y in x[3].split(" / ")) if re.match(r"[A-ZÑ ]+: ", x[3]) else 0
            if v / 17 > float(x[0]) + .35 and float(x[0]) < 4: print("      voz no cabe:", x[0], round(v / 17, 1), x[3])
        out += [f"## {k} · {sum(d):.0f} s · {len(d)} planos", "| s | cámara | qué se ve | voz / sonido |", "|---|---|---|---|"] + ["| " + " | ".join(x) + " |" for x in L] + [""]; T += sum(d); N += len(d); D += d
    D.sort(); out[1] = f"**{T/60:.0f} min aprox. ({T:.0f} s) · {N} planos · un corte cada {T/N:.1f} s · mediana {D[N//2]:.1f} s**\n"; print(f"TOTAL {T:.0f}s {N} planos media {T/N:.2f} mediana {D[N//2]}"); open("planos.md", "w", encoding="utf8").write("\n".join(out))
