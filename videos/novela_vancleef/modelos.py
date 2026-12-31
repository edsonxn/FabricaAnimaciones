# -*- coding: utf-8 -*-
"""python modelos.py → npc/{edwin,marda,otro,nina}.glb: crudos de wow.export (C:/tmp_gavilan/export/creatures/v_*.glb) con las animaciones de la escena y texturas retocadas.
niña: vestido café remendado (aspecto 257) con el pelo negro de Edwin · marda: armadura del 5446 sin los colores ni el león de Ventormenta."""
import io, json, os, struct, sys, colorsys, numpy as np, cv2
from PIL import Image
A = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(A, "../../nucleo/atlas3d")); from adelgazar import adelgazar, leer, base
C = "C:/tmp_gavilan/export/creatures/v_%s.glb"; N = os.path.join(A, "npc/%s.glb")
H = "Stand Walk Run EmoteTalk EmoteTalkSubdued EmoteTalkQuestion EmoteTalkExclamation EmoteYes EmoteNo EmotePoint EmoteLaugh BattleRoar HandsClosed Attack1H Attack1HPierce AttackOff Parry1H Ready1H StandWound CombatWound Death Dead WADead01 WADead02 KneelStart KneelLoop KneelEnd Loot Cower UseStandingStart UseStandingLoop UseStandingEnd EmoteUseStanding EmoteWork WAGuardStand01 SitChairMed EmoteEat Special1H CombatFuriousStrikes Whirlwind CombatLeapStart ShieldBash Kick EmoteSalute".split()
def img(j, b, k): v = j["bufferViews"][j["images"][k]["bufferView"]]; o = v.get("byteOffset", 0); return np.asarray(Image.open(io.BytesIO(b[o:o + v["byteLength"]])).convert("RGBA")).astype(np.float32)
def guarda(sal, j, b, nuevas):
    b = bytearray(b)
    for k, a in nuevas.items():
        q = io.BytesIO(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(q, "PNG"); q = q.getvalue(); b += b"\0" * (-len(b) % 4); j["bufferViews"].append(dict(buffer=0, byteOffset=len(b), byteLength=len(q))); b += q; j["images"][k] = dict(mimeType="image/png", bufferView=len(j["bufferViews"]) - 1)
    b += b"\0" * (-len(b) % 4); j["buffers"][0]["byteLength"] = len(b); s = json.dumps(j, separators=(",", ":")).encode(); s += b" " * (-len(s) % 4)
    open(sal, "wb").write(struct.pack("<III", 0x46546C67, 2, 28 + len(s) + len(b)) + struct.pack("<II", len(s), 0x4E4F534A) + s + struct.pack("<II", len(b), 0x4E4942) + bytes(b)); print(os.path.basename(sal), round(len(b) / 1e6, 1), "MB")
def hsv(a): return cv2.cvtColor((a[..., :3] / 255).astype(np.float32), cv2.COLOR_RGB2HSV)      # H 0-360, S y V 0-1
def nina():
    j, b = leer(C % "nina_c"); a = img(j, b, 0); h = hsv(a); k = a.shape[0] / 256
    yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]] / k      # la hoja mide 256; el pelo vive en la cabeza (arriba a la izquierda) y la trenza
    zona = ((yy < 112) & (xx < 124) & (xx > 24)) | ((xx >= 123) & (xx < 159) & ((yy < 42) | ((yy > 54) & (yy < 86))))
    m = (zona & (h[..., 0] < 32) & (h[..., 1] > .62) & (yy < 118)).astype(np.float32); m[(xx < 44) & (yy > 36)] = 0      # cejas, ojo y boca se quedan
    nc, et, st, _ = cv2.connectedComponentsWithStats((m > .5).astype(np.uint8)); m[np.isin(et, [i for i in range(1, nc) if st[i, 4] < 60 * k * k])] = 0      # las pecas no son pelo
    m = cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5))), (0, 0), .9)[..., None]; l = a[..., :3].mean(-1, keepdims=True) / 255; pelo = np.array((14, 10, 10)) + np.array((112, 88, 80)) * l ** 1.25
    # piel: la de Edwin (mejilla con mejilla), sin tocar ojo, boca ni pelo
    je, be = leer(N % "edwin"); E = img(je, be, 0); meta = E[345:400, 1472:1536, :3].mean((0, 1)); hoy = a[int(86 * k):int(94 * k), int(24 * k):int(40 * k), :3].mean((0, 1))
    piel = ((xx < 124) & (yy < 152)) | ((xx < 67) & (yy >= 140)) | ((xx >= 124) & (xx < 159) & (yy >= 96)) | ((xx >= 128) & (xx < 166) & (yy > 212)) | ((xx > 246) & (yy < 40)) | ((xx > 238) & (yy > 200) & (yy < 226))
    ojo = ((xx - 28) / 15) ** 2 + ((yy - 67) / 9) ** 2 < 1; boca = ((xx - 18) / 13) ** 2 + ((yy - 106) / 10) ** 2 < 1; sombra = (xx > 66) & (xx < 124) & (yy > 150)
    p = cv2.GaussianBlur((piel & ~ojo & ~boca & ~sombra & (h[..., 1] > .2)).astype(np.float32), (0, 0), 1.6)[..., None]
    lab = lambda c: cv2.cvtColor((np.clip(c, 0, 255) / 255).astype(np.float32), cv2.COLOR_RGB2LAB); T, M0, M1 = lab(a[..., :3]), lab(hoy[None, None])[0, 0], lab(meta[None, None])[0, 0]      # en LAB: se aclara y se le quita lo tostado (eje a) sin volverla verde
    T[..., 0] += (M1[0] - M0[0]) * .85 * np.clip((96 - T[..., 0]) / 38, 0, 1); T[..., 1] *= .35 + .65 * M1[1] / M0[1]; T[..., 2] *= .25 + .75 * M1[2] / M0[2]; clara = cv2.cvtColor(T, cv2.COLOR_LAB2RGB) * 255
    a[..., :3] = a[..., :3] * (1 - p) + clara * p
    a[..., :3] = a[..., :3] * (1 - m) + pelo * m
    ceja = cv2.GaussianBlur((((xx > 13) & (xx < 41) & (yy > 46) & (yy < 58) & (a[..., :3].mean(-1) < 150))).astype(np.float32), (0, 0), .7)[..., None]; a[..., :3] = a[..., :3] * (1 - ceja) + a[..., :3].mean(-1, keepdims=True) * np.array((.62, .52, .48)) * ceja      # ceja negra, como el pelo
    # gesto de susto (el modelo trae media sonrisa y ceño): sube la punta de adentro de la ceja y baja la comisura
    dy = 3.6 * np.exp(-((xx - 30) / 5.) ** 2 - ((yy - 101) / 6.) ** 2)
    a = cv2.remap(a.astype(np.float32), (xx * k).astype(np.float32), ((yy - dy) * k).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    q = np.clip(a[..., :3], 0, 255).astype(np.uint8); f = cv2.dilate(((ceja[..., 0] > .08) * 255).astype(np.uint8), np.ones((3, 3))); q = cv2.inpaint(q, f, 4, cv2.INPAINT_TELEA).astype(np.float32); a[..., :3] = q      # se borra la ceja y se pinta otra: alta por dentro, caída por fuera
    P = np.array([(15.5, 44.5), (19, 44.6), (24, 46.4), (30, 50.2), (37.5, 55.5)]); u = np.linspace(0, 4, 60); trazo = np.zeros(a.shape[:2], np.float32)
    for x, y, g in zip(np.interp(u, range(5), P[:, 0]), np.interp(u, range(5), P[:, 1]), np.interp(u, [0, .6, 2, 4], [.9, 1.7, 1.5, .5])): trazo = np.maximum(trazo, np.clip(g + .5 - np.hypot(xx + .5 - x, yy + .5 - y), 0, 1).astype(np.float32))
    trazo = cv2.GaussianBlur(trazo, (0, 0), .55)[..., None] * .88; a[..., :3] = a[..., :3] * (1 - trazo) + np.array((38, 28, 26)) * trazo
    # vestido: fuera las flores; tela lavada, manchas, parches y orilla sucia. La blusa y los listones, percudidos
    v = np.s_[:int(204 * k), int(159 * k):]; q = np.clip(a[v][..., :3], 0, 255).astype(np.uint8); f = np.zeros(q.shape[:2], np.uint8)
    for x, y, r in ((195 - 159, 61, 9), (216 - 159, 66, 0), (244 - 159, 69, 19), (252 - 159, 69, 19), (235 - 159, 87, 9), (253 - 159, 47, 7)): cv2.circle(f, (int(x * k), int(y * k)), int(r * k), 255, -1) if r else None
    hq = hsv(q.astype(np.float32)); ruido = np.random.default_rng(7); f[((hq[..., 0] > 190) & (hq[..., 0] < 260) & (hq[..., 1] > .25))] = 255; vivo = (hq[..., 2] > .62) & (hq[..., 1] > .5); vivo[:, :int(70 * k)] |= (hq[..., 2] > .62)[:, :int(70 * k)] & (yy[v] > 48)[:, :int(70 * k)] & (yy[v] < 74)[:, :int(70 * k)] & (hq[..., 1] > .3)[:, :int(70 * k)]; f[vivo & (yy[v] < 96)] = 255
    q = cv2.inpaint(q, cv2.dilate(f, np.ones((3, 3))), 5, cv2.INPAINT_TELEA).astype(np.float32); hq = hsv(q); tela = cv2.GaussianBlur((((hq[..., 0] < 45) & (hq[..., 1] > .38)) | (yy[v] > 104)).astype(np.float32), (0, 0), .8)[..., None]; lu = q.mean(-1, keepdims=True)
    mancha = cv2.resize(ruido.random((9, 7)).astype(np.float32), q.shape[1::-1], interpolation=cv2.INTER_CUBIC)[..., None]; fino = cv2.resize(ruido.random((60, 44)).astype(np.float32), q.shape[1::-1], interpolation=cv2.INTER_CUBIC)[..., None]; bajo = np.clip((yy[v] - 150) / 50, 0, 1)[..., None]
    sucia = (q * .45 + lu * np.array((.62, .54, .44))) * (.62 + .5 * mancha) * (.86 + .28 * fino) * (1 - .45 * bajo * (.5 + fino)); blusa = q * np.array((.80, .73, .60)) * (.72 + .36 * mancha) * (.88 + .2 * fino); q = blusa * (1 - tela) + sucia * tela
    G = 4; Q = cv2.resize(np.clip(q, 0, 255), None, fx=G, fy=G, interpolation=cv2.INTER_CUBIC)      # remiendos cosidos a mano, a 4x
    def parche(x, y, w, al, g, c):
        P = cv2.boxPoints(((x * k * G, y * k * G), (w * k * G, al * k * G), g)); M = np.zeros(Q.shape[:2], np.float32); cv2.fillPoly(M, [P.astype(np.int32)], 1.); M = cv2.GaussianBlur(M, (0, 0), 1.5)[..., None]; hilo = 1 + .10 * np.sin(np.arange(Q.shape[1]) * .9)[None, :, None] + .08 * np.sin(np.arange(Q.shape[0]) * 1.1)[:, None, None]; Q[:] = Q * (1 - M) + np.array(c) * hilo * (.55 + .5 * cv2.resize(mancha, Q.shape[1::-1])[..., None]) * M
        for i in range(4):
            a0, b0 = P[i], P[(i + 1) % 4]; n = max(3, int(np.linalg.norm(b0 - a0) / 13)); d = (b0 - a0) / np.linalg.norm(b0 - a0); t = np.array((-d[1], d[0]))
            for z in range(n): o = a0 + (b0 - a0) * (z + .5) / n; cv2.line(Q, tuple(int(e) for e in o - t * 5), tuple(int(e) for e in o + t * 5 + d * 2), (186, 170, 138), 2, cv2.LINE_AA)
    parche(80, 74, 20, 16, 8, (104, 92, 84)); parche(24, 128, 20, 24, -9, (92, 100, 104)); parche(58, 178, 24, 15, 6, (128, 104, 72))
    Z = cv2.resize(np.clip(a, 0, 255), None, fx=G, fy=G, interpolation=cv2.INTER_CUBIC); Z[:Q.shape[0], int(159 * k) * G:, :3] = Q
    L = np.s_[int(42 * k) * G:int(54 * k) * G, int(124 * k) * G:int(159 * k) * G]; Z[L][..., :3] = Z[L][..., :3] * (.66, .57, .47); L = np.s_[int(84 * k) * G:int(94 * k) * G, int(124 * k) * G:int(159 * k) * G]; Z[L][..., :3] = Z[L][..., :3] * (.66, .57, .47)
    fal = np.s_[int(204 * k) * G:, int(166 * k) * G:int(246 * k) * G]; Z[fal][..., :3] = Z[fal][..., :3].mean(-1, keepdims=True) * np.array((.74, .66, .54))      # manga y fondo: la misma tela percudida
    man = np.s_[int(150 * k) * G:int(196 * k) * G, int(66 * k) * G:int(112 * k) * G]; Z[man][..., :3] = Z[man][..., :3] * (.80, .73, .60)
    guarda(N % "nina", j, b, {0: Z}); print("mejilla Edwin", meta.round(), "niña antes", hoy.round(), "ahora", a[int(86 * k):int(94 * k), int(24 * k):int(40 * k), :3].mean((0, 1)).round()); return Z
def marda(viejo, sal, tela, hoja):
    adelgazar(C % viejo, N % ("_" + sal), H); j, b = leer(N % ("_" + sal)); a = img(j, b, 0); h = hsv(a); l = a[..., :3].mean(-1, keepdims=True) / 255
    if hoja: Image.fromarray(a[..., :3].astype(np.uint8)).save(os.path.join(A, f"previews/_tx_{sal}.png"))
    if tela:
        azul = ((h[..., 0] > 195) & (h[..., 0] < 262) & (h[..., 1] > .38)).astype(np.float32)
        r = np.s_[158:356, 512:676]; oro = ((h[..., 0] < 75) & (h[..., 1] > .3) & (h[..., 2] > .2))[r].astype(np.uint8); oro = cv2.dilate(oro, np.ones((9, 9))); f = cv2.inpaint(np.clip(a[r][..., :3], 0, 255).astype(np.uint8), oro, 9, cv2.INPAINT_TELEA)      # sin el león
        a[r][..., :3] = f; h = hsv(a); l = a[..., :3].mean(-1, keepdims=True) / 255; azul = np.maximum(azul, 0); azul[r] = 1
        m = cv2.GaussianBlur(azul, (0, 0), 1.)[..., None]; a[..., :3] = a[..., :3] * (1 - m) + (np.array(tela[0]) + (np.array(tela[1]) - tela[0]) * np.clip(l * 1.5, 0, 1)) * m
    guarda(N % sal, j, b, {0: a}); os.remove(N % ("_" + sal)); return a
if __name__ == "__main__":
    solo = sys.argv[1:]
    if not solo: adelgazar(C % "edwin", N % "edwin", H)
    x = nina(); Image.fromarray(np.clip(x[..., :3], 0, 255).astype(np.uint8)).resize((768, 768)).save(A + "/previews/_tx_nina.png")
    if solo: raise SystemExit
    x = marda("marda_b", "marda", ((20, 10, 8), (150, 82, 58)), 1); Image.fromarray(np.clip(x[..., :3], 0, 255).astype(np.uint8)).save(A + "/previews/_tx_marda2.png")
    marda("marda_a", "otro", None, 0)
    for q in ("edwin", "marda", "otro", "nina"):
        k, _ = leer(N % q); print(q, os.path.getsize(N % q) // 1000, "kB", sorted({base(z["name"])[0] for z in k["animations"]} ) if q == "nina" else sorted(set(H) - {base(z["name"])[0] for z in k["animations"]}))
