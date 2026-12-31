# -*- coding: utf-8 -*-
"""Frases con clip repetido o sin clip, y qué capa 2D/3D las tapa:  python _huecos.py"""
import re, json, sys, io, contextlib, os
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, '../../nucleo'); sys.path.insert(0, '.')
sys.stdout.reconfigure(encoding="utf-8")
import efectos as E
fr = {f['key']: f for e in json.load(open('timeline.json', encoding='utf8'))['escenas'] for f in e['frases']}
for l in open('_colocar.log', encoding='utf8'):
    m = re.match(r'(\w+_\d+)\s+([\d.]+)s (.*)', l.strip())
    if not m or not re.search('repetido|TAPAR', l): continue
    k = m[1]; f = fr[k]; at = [n for n, (a, z) in E.PLAN.items() if a < f['t1'] - .3 and z > f['t0'] + .3]
    v = [f"{d['nombre'][:24]}@{d['en'] - f['t0']:.1f}+{d['dur']:.1f}" for d in E.FX if d['en'] < f['t1'] and d['en'] + d['dur'] > f['t0']]
    print(k, m[2], re.findall(r'(?:repetido|TAPAR) [\d.]+s', l), at, '|', f['texto'][:135], '|', v)
