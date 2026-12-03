# -*- coding: utf-8 -*-
"""Mapa M de KALIMDOR de Forever EN ESPAÑOL (3-dic-2026, pedido del usuario: «para fondo usa el mapa general de Kalimdor
que ves cuando aprietas M, el original, el de texturas planas»).

Wowhead no tiene el mapa del continente de Forever en español (classicplus/maps/eses/original/-6 da 404); sí tiene:
  - classicplus/maps/enus/original/-6.jpg  = arte de FOREVER (sin las islas de Bruma Azur/Bruma de Sangre de TBC), rótulos en inglés
  - tbc/maps/eses/original/-6.jpg          = el mismo arte + islas de TBC, rótulos en ESPAÑOL («Mar de la Bruma», «Mare Magnum»)
Las dos pinturas coinciden píxel a píxel salvo islas y rótulos, así que se arma el de Forever con los rótulos en español:
  - ESTE: el rectángulo de «The Great Sea» se cambia por el de «Mare Magnum» (mismo fondo) con borde difuminado.
  - OESTE: en TBC «Mar de la Bruma» está corrido por las islas; se borran los trazos de «The Veiled Sea» (inpaint fino) y se
    pegan los trazos de «Mar de la Bruma» centrados donde estaba el rótulo inglés (alfa = cuánto más oscuro que el papel).
«KALIMDOR» es igual en los dos idiomas: se queda el de Forever. Ninguna letra se borra sin reponerla.

  python atlas/papel/kalimdor_es.py → kalimdor_original.jpg (1024x683; la vieja queda como _kalimdor_original_enus.jpg)
"""
import io
import os
import shutil
import urllib.request

import cv2
import numpy as np

AQ = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "Mozilla/5.0 (FabricaAnimaciones)"}
URL_FOREVER = "https://wow.zamimg.com/images/wow/classicplus/maps/enus/original/-6.jpg"
URL_ES = "https://wow.zamimg.com/images/wow/tbc/maps/eses/original/-6.jpg"


def bajar(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return cv2.imdecode(np.frombuffer(r.read(), np.uint8), cv2.IMREAD_COLOR)


def trazos(img, caja, umbral=6.0, rampa=16.0):
    """alfa de las letras dentro de la caja: cuánto más oscuro que el papel de alrededor."""
    x0, y0, x1, y1 = caja
    L = cv2.cvtColor(img, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
    fondo = cv2.medianBlur(img, 21)
    Lf = cv2.cvtColor(fondo, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32)
    a = np.clip((Lf - L - umbral) / rampa, 0, 1)
    m = np.zeros_like(a)
    m[y0:y1, x0:x1] = a[y0:y1, x0:x1]
    return m


def main():
    fo, es = bajar(URL_FOREVER), bajar(URL_ES)
    assert fo.shape == es.shape == (683, 1024, 3), (fo.shape, es.shape)
    out = fo.copy()
    # ESTE: «The Great Sea» → «Mare Magnum» (mismo arte debajo)
    x0, y0, x1, y1 = 722, 362, 870, 448
    m = np.zeros(fo.shape[:2], np.float32)
    m[y0:y1, x0:x1] = 1
    m = cv2.GaussianBlur(m, (0, 0), 3)[..., None]
    out = (out * (1 - m) + es * m).astype(np.uint8)
    # OESTE: borrar «The Veiled Sea»
    ing = (224, 148, 330, 220)
    a_ing = trazos(fo, ing, umbral=2.5, rampa=10.0)
    mask = cv2.dilate((a_ing > .08).astype(np.uint8) * 255, np.ones((3, 3), np.uint8), iterations=3)
    out = cv2.inpaint(out, mask, 5, cv2.INPAINT_TELEA)
    # grano del papel sobre lo rellenado (el inpaint deja manchas lisas): parche de mar limpio de al lado
    par = fo[100:160, 780:850].astype(np.float32)          # mar abierto del NE, sin rayas ni rótulos
    par = par - cv2.GaussianBlur(par, (0, 0), 4)
    gx0, gy0 = ing[0] - 4, ing[1] - 4
    gx1, gy1 = ing[2] + 4, ing[3] + 4
    H, W = gy1 - gy0, gx1 - gx0
    ruido = np.tile(np.concatenate([par, par[:, ::-1]], 1), (H // par.shape[0] + 1, W // (2 * par.shape[1]) + 1, 1))[:H, :W]
    mb = cv2.GaussianBlur(mask, (0, 0), 1.5).astype(np.float32)[gy0:gy1, gx0:gx1, None] / 255
    reg = out[gy0:gy1, gx0:gx1].astype(np.float32)
    out[gy0:gy1, gx0:gx1] = np.clip(reg + ruido * .9 * mb, 0, 255).astype(np.uint8)
    # OESTE: pegar «Mar de la Bruma» (trazos de la pintura en español) centrado donde estaba el rótulo inglés
    esp = (142, 222, 250, 304)
    a_es = trazos(es, esp)
    cx_i, cy_i = (ing[0] + ing[2]) / 2, (ing[1] + ing[3]) / 2
    cx_e, cy_e = (esp[0] + esp[2]) / 2, (esp[1] + esp[3]) / 2
    M = np.float32([[1, 0, cx_i - cx_e], [0, 1, cy_i - cy_e]])
    a_mov = cv2.warpAffine(a_es, M, (1024, 683))[..., None]
    es_mov = cv2.warpAffine(es, M, (1024, 683))
    out = (out * (1 - a_mov) + es_mov * a_mov).astype(np.uint8)

    dst = os.path.join(AQ, "kalimdor_original.jpg")
    vieja = os.path.join(AQ, "_kalimdor_original_enus.jpg")
    if os.path.exists(dst) and not os.path.exists(vieja):
        shutil.copy2(dst, vieja)
    cv2.imwrite(dst, out, [cv2.IMWRITE_JPEG_QUALITY, 97])
    cv2.imwrite(os.path.join(AQ, "_fuente_forever_enus_-6.jpg"), fo, [cv2.IMWRITE_JPEG_QUALITY, 97])
    cv2.imwrite(os.path.join(AQ, "_fuente_tbc_eses_-6.jpg"), es, [cv2.IMWRITE_JPEG_QUALITY, 97])
    print("kalimdor_original.jpg", out.shape[1], "x", out.shape[0])


if __name__ == "__main__":
    main()
