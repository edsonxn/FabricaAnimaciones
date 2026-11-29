# -*- coding: utf-8 -*-
"""Escribe busquedas.json (133 beats) a partir de metraje.md. U(id, s) = {url, desde}; lista = búsquedas de respaldo."""
import json
import os


def U(i, s):
    return {"url": f"https://www.youtube.com/watch?v={i}", "desde": s}


SER, MCG, XG, JJ = "SeR7h6tgNVs", "8QskJmmAQME", "96likZ7iyA0", "tTxWKZ4ivik"
CRW, END, ARD, BALL, PN, TEL = "0cqQoIaKqEE", "nR4Apa78alE", "W5ZW0KUfZyI", "0HoPmhMAKSg", "ucOBq_no96o", "lsQebQyORhA"
NBR, KR, KR2, BS, HBC = "e2skhLkgwCU", "uwsBtxZGets", "8ZwRrEQsJK4", "-VOLuhRqsNQ", "0v-_c3ZVR1Y"
CNBC, CNN, HAN, SACKS = "W8zB-YLW1Fg", "BGAUIZm7TjU", "qOv7hG7VLkU", "za31hLuVL_4"
PROF, OXXO, TD, UNO = "ILOHaKRjZYg", "Wxs9Gf6pcPY", "2eNVsltcU5o", "Vi92VfFQXEg"
CBS, ABC, DUR, CBSM, NBC, FOC, DM, CSPC = ("FqrrnL085lg", "61RhtTgVHrU", "ayfi025egJ4", "QLeNb4EDg1g", "YOetJJiu9u0", "4y5pvCqTTy8",
                                          "TjB3dO6hVwc", "9QuE1qUc23s")

B = {
    1: U(SER, 2), 2: U(CRW, 19), 3: U(NBR, 76), 4: U(CNBC, 319), 5: U(TEL, 21), 6: U(KR, 11), 7: U(CBSM, 49), 8: U(CBS, 33),
    9: U(CRW, 57), 10: U(HAN, 5), 11: U(CNBC, 98), 12: U(HAN, 24), 13: U(CNBC, 108), 14: U(SACKS, 20), 15: U(CNBC, 88),
    16: ["Hansen's natural soda commercial 1990s", "Hansen's natural soda vintage"], 17: U(MCG, 22), 18: U(MCG, 0), 19: U(XG, 134),
    20: U(CNBC, 226), 21: U(CBS, 12), 22: U(CNBC, 4), 23: U(CNBC, 44), 24: U(CRW, 3), 25: U(CRW, 40), 26: U(BALL, 38),
    27: U(TEL, 15), 28: U(ARD, 6), 29: U(CRW, 5), 30: U(PN, 49), 31: U(ARD, 15), 32: U(CRW, 12), 33: U(ARD, 22), 34: U(PN, 88),
    35: U(PN, 127), 36: U(BALL, 10), 37: U(CRW, 31), 38: U(CRW, 47), 39: U(TEL, 57), 40: U(CRW, 53), 41: U(END, 14),
    42: U(TEL, 86), 43: U(BALL, 0), 44: U(BALL, 41), 45: U(PROF, 140), 46: U(CBSM, 78), 47: U(BS, 4), 48: U(BS, 131),
    49: U(BS, 160), 50: U(HBC, 47), 51: U(BS, 24), 52: U(KR, 0), 53: U(CBSM, 26), 54: U(KR, 5), 55: U(KR, 17), 56: U(KR2, 152),
    57: U(NBR, 84), 58: U(END, 54), 59: U(END, 79), 60: U(END, 21), 61: U(KR, 59), 62: U(KR, 80), 63: U(CNN, 53), 64: U(KR2, 177),
    65: U(CBS, 51), 66: U(CBS, 19), 67: U(CSPC, 59), 68: U(CSPC, 33), 69: U(CSPC, 15), 70: U(PROF, 0), 71: U(PROF, 20),
    72: U(PROF, 57), 73: U(PROF, 108), 74: U(PROF, 61), 75: U(PROF, 203), 76: U(CBS, 56), 77: U(NBC, 70), 78: U(CBSM, 24),
    79: U(NBC, 74), 80: U(NBC, 48), 81: U(CBSM, 12), 82: U(ABC, 97), 83: U(CBS, 99), 84: U(NBC, 62), 85: U(CBS, 26),
    86: U(ABC, 87), 87: U(DUR, 213), 88: U(TD, 35), 89: U(DUR, 226), 90: U(CBS, 60), 91: U(CNBC, 545), 92: U(CNN, 0),
    93: U(CNN, 21), 94: U(CNBC, 147), 95: U(CNN, 28), 96: U(CNBC, 137), 97: U(CNBC, 403), 98: U(KR2, 280), 99: U(CNN, 50),
    100: U(OXXO, 135), 101: U(CNBC, 299), 102: U(CNBC, 167), 103: U(OXXO, 110), 104: U(PN, 4), 105: U(JJ, 0), 106: U(XG, 190),
    107: U(BS, 209), 108: U(CNBC, 427), 109: U(CNBC, 373), 110: U(CBS, 88), 111: U(BS, 246), 112: U(BS, 63), 113: U(FOC, 23),
    114: U(FOC, 62), 115: U(DM, 10), 116: U(XG, 253), 117: U(BS, 145), 118: U(MCG, 15),
    119: ["Rock Art Brewery Vermont", "Rock Art Brewery Vermonster"], 120: ["Vermonster beer Rock Art Brewery", "Rock Art Brewery Morrisville"],
    121: U(BALL, 57), 122: U(CBS, 81), 123: U(HBC, 51), 124: U(KR2, 93), 125: U(UNO, 83), 126: U(CNBC, 162), 127: U(SER, 7),
    128: U(TEL, 100), 129: U(NBR, 90), 130: ["drip filter coffee pouring cafe close up", "filter coffee pour over slow motion"],
    131: U(CRW, 73), 132: U(TEL, 116), 133: U(XG, 0),
}

aqui = os.path.dirname(os.path.abspath(__file__))
ruta = os.path.join(aqui, "busquedas.json")
d = json.load(open(ruta, encoding="utf-8"))
for k in list(d):
    if k.startswith("scene-"):
        n = int(k.split("-")[1])
        d[k] = B[n]
json.dump(d, open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(1 for k in d if k.startswith("scene-")), "beats escritos")
