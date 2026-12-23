# -*- coding: utf-8 -*-
"""Mide cada baile (cuántos rebotes trae la vuelta y en qué momento baja el cuerpo) y saca vistas del lugar."""
import json, sys, numpy as np
import render_baile as M
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b, pg, s = M.pagina(p); print(pg.evaluate("info"))
    for k in "orco murky murky2 tauren taurena elfa enano nomuerto trol gnomo ogro pirata humana".split():
        d = pg.evaluate("k=>medir(k)", k); n = 240
        def arm(v): v = np.array(v[1:]); F = np.fft.rfft(v - v.mean()) / n; o = np.argsort(-abs(F[:33]))[:4]; return [(int(i), round(float(abs(F[i])) * 1000, 1), round(float((np.angle(F[i]) - np.pi) / (-2 * np.pi * i) % (1 / i)), 3)) for i in o if i]
        print(k, "%.3f s" % d["dur"], "alto %.2f" % (d["caja"][1][1] - d["caja"][2]), "| Y", arm(d["Y"]), "| X", arm(d["X"])[:3], "| vel", arm(d["V"])[:3], flush=True)
    b.close()
