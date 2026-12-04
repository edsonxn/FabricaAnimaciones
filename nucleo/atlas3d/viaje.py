# -*- coding: utf-8 -*-
"""U17 (3-dic-2026): recetas de CÁMARA de la segunda referencia (`p1TG7lQpB7s`, docs/estilo_atlas3d.md U17) para las
tomas del Kit Atlas 3D. Devuelven claves de cámara ({t, u, v, dist, incl, giro}) en tiempos de la toma; se pegan dentro
de la lista `camara` de la escena (con `"curva": true` las claves densas fijan la forma de la curva).

    from viaje import viaje, regreso, endereza, escalonar

- viaje(): EMPUJE QUE ACELERA hacia el destino (la zona crece ~4× en la mitad del tramo) y se INCLINA hacia rasante; es
  la cámara de las DOS pasadas del viaje mapa → escena (papel solo / papel + mundo o diorama) que `mg_atlas.destapa()`
  mezcla con la máscara que nace del destino, y que `mg_atlas.niebla_corte()` cierra contra el clip.
- regreso(): el espejo: sube y retrocede frenando (ease-out); la capa 3D se disuelve con destapa() desde el lado contrario.
- endereza(): retroceso corto que pasa de vista 3D rasante a vista de mapa (~0,6 s, ease-out).
- escalonar(): minis (capas `modelo`, `bandera`…) que entran de una en una, cada `paso` s (0,1 en la referencia).

Medidas (referencia, cuadro a cuadro): viaje ≈ 1 s (14,27-15,3 s), zona ×4 en 0,5 s, vista aérea final ~65° desde la
vertical (= incl ≈ 30-36 en el kit, donde incl es la elevación y 89 es cenital): por debajo de incl 45 SOLO con 3D grande.
"""
import math


def _ease_in(s, p=2.2):
    return max(0.0, min(1.0, s)) ** p


def _ease_out(s, p=2.2):
    s = max(0.0, min(1.0, s))
    return 1 - (1 - s) ** p


def _suave(s):
    s = max(0.0, min(1.0, s))
    return s * s * (3 - 2 * s)


def _mezcla(a, b, k):
    return a + (b - a) * k


def viaje(t0, destino, desde, dist0, dist1, incl0=56, incl1=34, giro0=0.0, giro1=None, dur=1.0, pasos=8):
    """Claves de t0 a t0+dur. `destino`/`desde` = (u, v); la distancia cae en progresión geométrica con ease-in (el zoom
    ACELERA), la inclinación baja hacia rasante con ease-in y el centro se va al destino en la primera mitad."""
    giro1 = giro0 if giro1 is None else giro1
    out = []
    for i in range(pasos + 1):
        s = i / pasos
        kd = _ease_in(s, 2.0)
        out.append(dict(t=round(t0 + s * dur, 3),
                        u=round(_mezcla(desde[0], destino[0], _suave(min(1, s * 1.7))), 4),
                        v=round(_mezcla(desde[1], destino[1], _suave(min(1, s * 1.7))), 4),
                        dist=round(dist0 * (dist1 / dist0) ** kd, 3),
                        incl=round(_mezcla(incl0, incl1, _ease_in(s, 1.6)), 2),
                        giro=round(_mezcla(giro0, giro1, _suave(s)), 2)))
    return out


def regreso(t0, destino, desde, dist0, dist1, incl0=34, incl1=56, giro0=0.0, giro1=None, dur=1.1, pasos=8):
    """Espejo del viaje: de la escena (desde, cerca y rasante) a la vista de mapa (destino, lejos), FRENANDO (ease-out)."""
    giro1 = giro0 if giro1 is None else giro1
    out = []
    for i in range(pasos + 1):
        s = i / pasos
        kd = _ease_out(s, 2.4)
        out.append(dict(t=round(t0 + s * dur, 3),
                        u=round(_mezcla(desde[0], destino[0], _ease_out(s, 2)), 4),
                        v=round(_mezcla(desde[1], destino[1], _ease_out(s, 2)), 4),
                        dist=round(dist0 * (dist1 / dist0) ** kd, 3),
                        incl=round(_mezcla(incl0, incl1, _ease_out(s, 1.8)), 2),
                        giro=round(_mezcla(giro0, giro1, _ease_out(s, 2)), 2)))
    return out


def endereza(t0, uv, dist0, dist1, incl0=40, incl1=54, giro=0.0, dur=.6, pasos=5):
    """Retroceso que ENDEREZA (inicio de la referencia): de una vista 3D más rasante a la vista de mapa en ~0,6 s, ease-out."""
    out = []
    for i in range(pasos + 1):
        s = i / pasos
        k = _ease_out(s, 2.6)
        out.append(dict(t=round(t0 + s * dur, 3), u=uv[0], v=uv[1], dist=round(dist0 * (dist1 / dist0) ** k, 3),
                        incl=round(_mezcla(incl0, incl1, k), 2), giro=giro))
    return out


def escalonar(capas, t0, paso=.1, campo="t0"):
    """Las minis entran de una en una (U17: una cada 0,1 s). Cambia `campo` de cada capa en su sitio y la devuelve."""
    for i, c in enumerate(capas):
        c[campo] = round(t0 + i * paso, 3)
    return capas


def factor_zoom(claves, t_a, t_b):
    """Cuánto crece la zona entre t_a y t_b (dist inversa) en una lista de claves densas: para comprobar el «×4 en 0,5 s»."""
    def d(t):
        ks = sorted(claves, key=lambda c: c["t"])
        for a, b in zip(ks, ks[1:]):
            if a["t"] <= t <= b["t"]:
                k = (t - a["t"]) / max(1e-6, b["t"] - a["t"])
                return math.exp(math.log(a["dist"]) * (1 - k) + math.log(b["dist"]) * k)
        return ks[-1]["dist"]
    return d(t_a) / d(t_b)
