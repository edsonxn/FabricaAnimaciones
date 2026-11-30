# -*- coding: utf-8 -*-
"""Escribe busquedas.json (101 beats) a partir de metraje_fuentes.md. U(id, s) = {url, desde}."""
import json


def U(i, s):
    return {"url": f"https://www.youtube.com/watch?v={i}", "desde": s}


FD, CN, TO, FR, VE, CO, TU, OR = "4G5LcVUcWAg", "piEU2gZaL5Q", "Xn7mQmqvwiY", "UuvYtkUHmOg", "fM05YUb5y-0", "skficNV4xrw", "CODP6l6Rw6c", "BsV74b4ddFk"
RH, EE, HI, DW, MV, MO, AH, SH, J0 = ("LyVevuJG6sA", "AKUruGcYuGA", "ie-prxXbIFY", "ydgfXw2Drr0", "VfCMVWizIbM", "oHJYfUFfneY",
                                      "xgh3kB9r_ug", "SYj2nVdEGfA", "J02AXzcdg6Q")
HL, KR, NF, EV, UK = "19MEPDMmLNY", "KRuau2tOrmY", "1fw6a89NcSI", "_3_BwtiV1xM", "XalLlIaLnVU"
B = {
    1: U(KR, 0), 2: U(EE, 39), 3: U(AH, 126), 4: U(MO, 22), 5: U(EE, 23), 6: U(RH, 191), 7: U(EE, 14), 8: U(NF, 0),
    9: U(AH, 140), 10: U(MO, 6), 11: U(RH, 29), 12: U(MV, 79), 13: U(MO, 37), 14: U(AH, 160), 15: U(HI, 0), 16: U(TO, 0),
    17: U(CO, 39), 18: U(HL, 87), 19: U(SH, 33), 20: U(J0, 167), 21: U(RH, 421), 22: U(EE, 30), 23: U(TO, 99), 24: U(HL, 21),
    25: U(OR, 0), 26: U(RH, 200), 27: U(EE, 5), 28: U(CN, 48), 29: U(FD, 200), 30: U(FD, 75), 31: U(HI, 134), 32: U(HI, 150),
    33: U(EV, 9), 34: U(EV, 12), 35: U(EV, 15), 36: U(EV, 20), 37: U(EV, 25), 38: U(TU, 2), 39: U(VE, 0), 40: U(CN, 140),
    41: U(CN, 198), 42: U(CO, 60), 43: U(FD, 20), 44: U(FD, 40), 45: U(FD, 48), 46: U(FD, 60), 47: U(FD, 68), 48: U(FD, 75),
    49: U(FD, 83), 50: U(FD, 90), 51: U(TO, 37), 52: U(FD, 95), 53: U(FD, 105), 54: U(FD, 115), 55: U(FD, 125), 56: U(TO, 125),
    57: U(FR, 5), 58: U(FD, 130), 59: U(FD, 210), 60: U(FD, 225), 61: U(TO, 10), 62: U(HL, 14), 63: U(HL, 30), 64: U(VE, 14),
    65: U(VE, 86), 66: U(VE, 50), 67: U(TU, 84), 68: U(TU, 50), 69: U(RH, 210), 70: U(MO, 45), 71: U(KR, 5), 72: U(NF, 5),
    73: U(DW, 44), 74: U(FD, 30), 75: U(RH, 205), 76: U(RH, 215), 77: U(HL, 102), 78: U(HL, 161), 79: U(DW, 111), 80: U(FD, 220),
    81: U(FD, 44), 82: U(OR, 120), 83: U(TO, 105), 84: U(DW, 73), 85: U(RH, 195), 86: U(MV, 85), 87: U(AH, 230), 88: U(RH, 14),
    89: U(RH, 50), 90: U(VE, 20), 91: U(TO, 3), 92: U(HL, 0), 93: U(OR, 130), 94: U(KR, 10), 95: U(HI, 440), 96: U(FD, 80),
    97: U(CN, 140), 98: U(CN, 0), 99: U(NF, 8), 100: U(FD, 235), 101: U(FD, 240),
}

# 30-nov: reemplazos tras revisar las hojas medios_01..06 (reporteros a cámara, rótulos, Maxwell, subtítulos en inglés)
TJ, RC, BL = "TjMUT431ino", "47sD06lHBT4", "_j5U-PZQdgI"
B.update({4: U(RH, 500), 7: U(EE, 18), 10: U(AH, 200), 12: U(MV, 92), 13: U(EE, 102), 16: U(TJ, 112), 18: U(CN, 128),
          20: U(TJ, 33), 21: U(MV, 82), 22: U(MV, 135), 23: U(MV, 140), 24: U(HL, 104), 25: U(OR, 152), 28: U(EE, 34),
          31: U(HI, 45), 33: U(HI, 160), 34: U(HI, 175), 35: U(HI, 190), 36: U(EV, 9), 37: U(HI, 205), 40: U(EE, 88),
          41: U(RH, 430), 53: U(FD, 98), 56: U(FD, 140), 57: U(UK, 43), 61: U(CO, 28), 64: U(VE, 108), 69: U(RH, 365),
          70: U(RH, 455), 71: U(TO, 130), 72: U(TO, 208), 76: U(TJ, 102), 77: U(BL, 40), 78: U(BL, 140), 82: U(TO, 175),
          84: U(BL, 60), 86: U(RC, 140), 88: U(HI, 10), 90: U(VE, 140), 92: U(TO, 190), 93: U(HL, 170), 95: U(HI, 450),
          97: U(AH, 250), 98: U(CN, 205), 100: U(UK, 45), 101: U(TO, 332)})

# 30-nov (2.ª revisión, segundos comprobados en el stream): presentadores, banners «SUSCRITO», rótulos en inglés
DW_ = DW
B.update({12: U(AH, 170), 13: U(EE, 100), 18: U(CN, 125), 20: U(AH, 186), 21: U(RC, 134), 24: U(HL, 168), 25: U(OR, 8),
          28: U(CN, 46.5), 31: U(HI, 124), 33: U(HI, 310), 41: U(RH, 442), 53: U(FD, 165), 56: U(CN, 314), 57: U(CN, 321),
          64: U(VE, 9), 69: U(RH, 350), 70: U(RH, 470), 71: U(CN, 32), 72: U(TO, 198), 76: U(RH, 220), 77: U(DW_, 117),
          78: U(HL, 170), 84: U(RH, 379), 86: U(AH, 172), 93: U(HL, 108), 95: U(RH, 376), 98: U(CN, 112), 100: U(TO, 220.5),
          101: U(TO, 163)})
# 22, 23 (comunicado falso) y 34-37 (historia 1937-1945): clips propios hechos con _clips_propios.py (no se bajan)
# 30-nov (3.ª pasada, hoja propia): «3 billion» a los 5 s, logo de Hapag-Lloyd, entrevistado de MOMENTO
B.update({5: U(HI, 0), 28: U(CN, 44), 77: U(CN, 125), 78: U(DW, 117), 100: U(TO, 163), 101: U(CN, 32)})
json.dump({f"scene-{k:03d}": v for k, v in sorted(B.items())}, open("busquedas.json", "w", encoding="utf-8"), indent=1)
print(len(B))
