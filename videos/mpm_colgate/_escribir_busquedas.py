# -*- coding: utf-8 -*-
"""busquedas.json de mpm_colgate: cada beat fijado a mano a un tramo REVISADO de investigacion.md §8 (hojas de cuadros mirados).
Recortes (rótulos TNECD abajo, logo CNN, marcas de agua) → _recortes.py después de `bajar`."""
import json, os
T = {  # beat: (video, desde)
 1: ("brYwwjtVslI", 14.5), 2: ("Tqm4cZ3xbJI", 24), 3: ("k3p7R280caw", 125), 4: ("AhoyvJKUp1g", 64), 5: ("YEM5eG7w8pc", 48),
 6: ("YEM5eG7w8pc", 6), 7: ("KX5rhK3yyuE", 42), 8: ("gsa_Q-7MIdc", 6), 9: ("gsa_Q-7MIdc", 11), 10: ("gsa_Q-7MIdc", 21),
 11: ("gsa_Q-7MIdc", 29), 12: ("Rm6HgDpd1VU", 6), 13: ("CUJa0oGZJNc", 5), 14: ("Rm6HgDpd1VU", 22), 15: ("gsa_Q-7MIdc", 37),
 16: ("gsa_Q-7MIdc", 43), 17: ("KX5rhK3yyuE", 100), 18: ("AhoyvJKUp1g", 300), 19: ("dvY-TdqY_4M", 256), 20: ("k3p7R280caw", 60),
 21: ("YEM5eG7w8pc", 15), 22: ("brYwwjtVslI", 22.3), 23: ("6FXS_4Hwdwo", 75), 24: ("YEM5eG7w8pc", 30), 25: ("6FXS_4Hwdwo", 60),
 26: ("k3p7R280caw", 80), 27: ("6FXS_4Hwdwo", 25), 28: ("dvY-TdqY_4M", 368), 29: ("dvY-TdqY_4M", 464), 30: ("s5C6EEghCkQ", 92),
 31: ("AhoyvJKUp1g", 256), 32: ("YEM5eG7w8pc", 24), 33: ("AeljcCFg0L8", 12), 34: ("6FXS_4Hwdwo", 100), 35: ("dvY-TdqY_4M", 474),
 36: ("dvY-TdqY_4M", 0), 37: ("AhoyvJKUp1g", 32), 38: ("dWxrY8pkUXE", 0), 39: ("E4oIQrZ917U", 65), 40: ("dvY-TdqY_4M", 176),
 41: ("AeljcCFg0L8", 0), 42: ("Rm6HgDpd1VU", 32), 43: ("CUJa0oGZJNc", 22), 44: ("Rm6HgDpd1VU", 43), 45: ("KX5rhK3yyuE", 60),
 46: ("AhoyvJKUp1g", 208), 47: ("KX5rhK3yyuE", 66), 48: ("KX5rhK3yyuE", 50), 49: ("3aNyvA1Gjx8", 49), 50: ("k3p7R280caw", 110),
 51: ("k3p7R280caw", 117), 52: ("KX5rhK3yyuE", 84), 53: ("s5C6EEghCkQ", 60), 54: ("TUvwSJpnc2o", 121), 55: ("TUvwSJpnc2o", 220),
 56: ("rB10xxvrsFk", 3), 57: ("AhoyvJKUp1g", 88), 58: ("E4oIQrZ917U", 45), 59: ("dWxrY8pkUXE", 22), 60: ("E4oIQrZ917U", 155),
 61: ("AhoyvJKUp1g", 100), 62: ("AhoyvJKUp1g", 128), 63: ("AhoyvJKUp1g", 192), 64: ("YEM5eG7w8pc", 57), 65: ("YEM5eG7w8pc", 37.5),
 66: ("KX5rhK3yyuE", 126), 67: ("E4oIQrZ917U", 110), 68: ("AhoyvJKUp1g", 160), 69: ("AhoyvJKUp1g", 400), 70: ("3aNyvA1Gjx8", 28),
 71: ("3aNyvA1Gjx8", 40), 72: ("3aNyvA1Gjx8", 112), 73: ("AhoyvJKUp1g", 232), 74: ("dvY-TdqY_4M", 6), 75: ("AhoyvJKUp1g", 344),
 76: ("AhoyvJKUp1g", 480), 77: ("AhoyvJKUp1g", 448), 78: ("AhoyvJKUp1g", 368), 79: ("CUJa0oGZJNc", 31), 80: ("KX5rhK3yyuE", 28),
 81: ("AhoyvJKUp1g", 16), 82: ("brYwwjtVslI", 0), 83: ("ob3bMBRyhBE", 2.6), 84: ("AhoyvJKUp1g", 288), 85: ("AhoyvJKUp1g", 464),
 86: ("YEM5eG7w8pc", 48.5), 87: ("NixqzS9bgu8", 38), 88: ("AhoyvJKUp1g", 320), 89: ("NixqzS9bgu8", 16), 90: ("NixqzS9bgu8", 0),
 91: ("ob3bMBRyhBE", 17), 92: ("KX5rhK3yyuE", 134), 93: ("TUvwSJpnc2o", 55), 94: ("E4oIQrZ917U", 25), 95: ("6FXS_4Hwdwo", 222),
 96: ("6FXS_4Hwdwo", 245), 97: ("dvY-TdqY_4M", 112), 98: ("AhoyvJKUp1g", 330), 99: ("Rm6HgDpd1VU", 60), 100: ("gsa_Q-7MIdc", 53),
 101: ("dvY-TdqY_4M", 128), 102: ("Rm6HgDpd1VU", 14), 103: ("gsa_Q-7MIdc", 63), 104: ("gsa_Q-7MIdc", 72), 105: ("NixqzS9bgu8", 23.6),
 106: ("k3p7R280caw", 15), 107: ("AhoyvJKUp1g", 76), 108: ("E4oIQrZ917U", 80), 109: ("s5C6EEghCkQ", 0.3), 110: ("AeljcCFg0L8", 30),
 111: ("AeljcCFg0L8", 36),
}
aqui = os.path.dirname(os.path.abspath(__file__))
d = {f"scene-{n:03d}": {"url": f"https://youtu.be/{v}", "desde": float(s)} for n, (v, s) in T.items()}
json.dump(d, open(os.path.join(aqui, "busquedas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
# choques: mismo video con tramos que se pisan
bs = {b["id"]: b for b in json.load(open(os.path.join(aqui, "beats.json"), encoding="utf-8"))}
tr = sorted((v, s, s + bs[f"scene-{n:03d}"]["t1"] - bs[f"scene-{n:03d}"]["t0"] + .3, n) for n, (v, s) in T.items())
for a, b in zip(tr, tr[1:]):
    if a[0] == b[0] and b[1] < a[2] - .5:
        print("PISA", a[3], b[3], a[0], a[1], b[1])
print(len(d), "beats")
