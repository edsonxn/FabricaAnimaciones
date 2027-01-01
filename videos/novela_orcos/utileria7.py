# -*- coding: utf-8 -*-
"""Escena 7: letrero «AQUÍ NO ES», árbol torcido, boca de la cueva y valle con hueco para ella. python utileria7.py"""
import os, sys, math, numpy as np
s = open("utileria_o.py", encoding="utf-8").read(); exec(compile(s[:s.index("\nS = Set()")].replace("__file__", repr(os.path.abspath("utileria_o.py"))), "util", "exec")); os.chdir(A); sys.path.insert(0, A)
import lugar_o as LO; from lugar_o import L, CAS; from glb_corta import corta; from PIL import ImageDraw, ImageFont
def caja(x0, x1, y0, y1, z0, z1):
    V, N, U, I = [], [], [], []
    for ax, sg in ((0, 1), (0, -1), (1, 1), (1, -1), (2, 1), (2, -1)):
        lo, hi = np.array([x0, y0, z0], float), np.array([x1, y1, z1], float); o = [k for k in range(3) if k != ax]; b = len(V)
        for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
            p = lo.copy(); p[ax] = hi[ax] if sg > 0 else lo[ax]; p[o[0]] = lo[o[0]] + u * (hi - lo)[o[0]]; p[o[1]] = lo[o[1]] + v * (hi - lo)[o[1]]; V.append(p); n = [0, 0, 0]; n[ax] = sg; N.append(n); U.append([u, 1 - v] if ax != 0 else [v, 1 - u])
        I += [b, b + 1, b + 2, b, b + 2, b + 3]
    return np.array(V), np.array(N, float), np.array(U, float), np.array(I)
def aviso():
    "poste con tabla; lo escrito mira a +z; 0,0,0 = pie"
    S = Set(); w = doble(S, S.textura(mad((122, 82, 48)), "palo", .95)); im = mad((186, 138, 84), 512).resize((1024, 384)); d = ImageDraw.Draw(im); f = ImageFont.truetype("C:/Windows/Fonts/segoeprb.ttf", 168)
    for (x, y), t in (((150, -30), "AQUÍ"), ((110, 140), "NO ES")): d.text((x, y), t, font=f, fill=(70, 14, 8), stroke_width=5, stroke_fill=(70, 14, 8))
    d.line([(690, 190), (930, 190)], fill=(70, 14, 8), width=26); d.line([(860, 110), (940, 190), (860, 270)], fill=(70, 14, 8), width=26, joint="curve")
    t = doble(S, S.textura(im, "tabla", .9)); c = doble(S, S.textura(mad((150, 106, 62)), "canto", .95)); S.malla(*caja(-.06, .06, -.3, 1.75, -.06, .04), w, "poste"); S.malla(*caja(-.88, .88, 1.02, 1.66, .04, .10), c, "canto")
    V = np.array([[-.88, 1.02, .104], [.88, 1.02, .104], [.88, 1.66, .104], [-.88, 1.66, .104]]); S.malla(V, np.array([[0, 0, 1.]] * 4), np.array([[0, 1], [1, 1], [1, 0], [0, 0.]]), np.array([0, 1, 2, 0, 2, 3]), t, "letra"); sal(S, "aviso")
def arbol():
    M = {}
    for t in CAS:
        for w in L.filas(t): M.setdefault(os.path.basename(w["ModelFile"].replace("\\", "/"))[:-4], w)
    print([k for k in M if "tree" in k])
    for i, (n, e) in enumerate((("durotartree03", .34), ("durotartree04", .8), ("durotartree05", .34))):
        S, v = L.nuevo(); B_ = L.Bolsa((0, 0, 0), 400); B_.mete(L.ruta(L.ADT, M[n]), L.C @ L.C.T * e, np.zeros(3)); B_.cierra(S); S.guarda(f"{A}/set/o_arbol{i}.glb")
BOCA = dict(mueve=(18, -1.7, 46), esc=.42)
def boca(): corta("C:/FabricaPesados/wowexport/world/wmo/dungeon/md_mountaincave/md_warmcave.glb", "set/o_boca.glb", lambda C: C[..., 0].mean(1) > -22, tinte=lambda im: LO.menos_rojo(im, .55, 1.05), **BOCA)
if __name__ == "__main__": LO.destine(); aviso(); arbol(); boca()
