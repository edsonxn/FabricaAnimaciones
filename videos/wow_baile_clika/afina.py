# -*- coding: utf-8 -*-
"""Fase fina de un baile: altura de cada hueso clave y separación de pies en una vuelta. python afina.py orco:4 elfa:6"""
import sys, numpy as np, render_baile as M
from playwright.sync_api import sync_playwright
JS = """k=>{const b=new (window.Bailarin)(k),hs=[];b.obj.traverse(o=>o.isBone&&hs.push(o));const T=[];for(let i=0;i<240;i++){b.mix.setTime(b.clip.duration*i/240);b.raiz.updateMatrixWorld(true);T.push(hs.map(h=>h.matrixWorld.elements.slice(12,15)))}return [hs.map(h=>h.name),T]}"""
with sync_playwright() as p:
    b, pg, s = M.pagina(p)
    for q in sys.argv[1:]:
        k, n = q.split(":"); n = int(n); nom, T = pg.evaluate(JS, k); T = np.array(T); h = T[0, :, 1]
        def ar(v, a): z = np.mean((v - v.mean()) * np.exp(-2j * np.pi * a * np.arange(240) / 240)); return abs(z) * 2000, ((np.pi - np.angle(z) * -1) if 0 else (np.pi + np.angle(-z * 0 + z) * -1 * -1)) if 0 else (((np.pi + np.angle(z)) / (-2 * np.pi * a)) % (1 / a))
        o = np.argsort(h); gr = dict(cabeza=o[-15:], cadera=o[np.abs(h[o] - .5 * h.max()).argsort()[:20]], pies=o[:20])
        for g, ix in gr.items():
            y = T[:, ix, 1].mean(1); print(k, g, "| por golpe: %.0f mm, abajo en %.3f" % ar(y, n), "| cada 2: %.0f mm, %.3f" % ar(y, n // 2))
        an = T[:, o[:30], 0].std(1); print(k, "pies juntos | %.0f mm en %.3f" % ar(an, n), "| cada 2 %.0f mm en %.3f" % ar(an, n // 2))
        vel = np.linalg.norm(np.diff(T, axis=0, append=T[:1]), axis=2).mean(1); print(k, "movimiento por 1/24 de vuelta", np.round(vel.reshape(24, 10).mean(1) * 1000).astype(int).tolist())
