"""Revisa TODAS las anclas de texto de efectos.py contra timeline.json sin importar efectos (rápido)."""
import ast, json, re, sys
sys.path.insert(0, '../../nucleo')
from secuencia_fx import _norm
tl = json.load(open('timeline.json', encoding='utf-8'))
pal = [_norm(w["w"]) for e in tl["escenas"] for fr in e["frases"] for w in fr["words"]]
pal = [p for p in pal if p]
src = open('efectos.py', encoding='utf-8').read()
tree = ast.parse(src)
malos = []
def ok(s):
    m = re.fullmatch(r"(.*?)(?:#(\d+))?(\|fin)?", s, re.S)
    ag = [w for w in (_norm(x) for x in m.group(1).split()) if w]
    vez = int(m.group(2) or 1); n = 0
    for i in range(len(pal) - len(ag) + 1):
        if pal[i:i + len(ag)] == ag:
            n += 1
    return n >= vez
consts = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
        for t in node.targets:
            if isinstance(t, ast.Name): consts[t.id] = node.value.value
def anclas(n):
    if isinstance(n, ast.Constant) and isinstance(n.value, str): yield n.value, n.lineno
    elif isinstance(n, ast.Name) and n.id in consts: yield consts[n.id], n.lineno
    elif isinstance(n, ast.Tuple) and n.elts: yield from anclas(n.elts[0])
    elif isinstance(n, ast.List):
        for e in n.elts: yield from anclas(e)
POS = {'ban_p': (0, 1), 'top': (0, 1), 'mg': (1, 2, 3), 'mapa': (2, 3, 4), 'aba': (1, 2, 3), 'carr': (1, 2, 3), '_pres': (1, 2, 3),
       'peg': (0,), 'grande': (0,), 'com': (0,), 'rel': (0,), 'cam': (0,), 'ficha': (0,), 'puesto': (0,)}
for node in ast.walk(tree):
    if isinstance(node, ast.Call):
        f = node.func.id if isinstance(node.func, ast.Name) else None
        args = []
        if f in POS:
            args += [node.args[i] for i in POS[f] if i < len(node.args)]
        for kw in node.keywords:
            if kw.arg in ('en', 'de', 'a', 'marcas') and f in POS or (f == 'dict' and kw.arg in ('en', 'de', 'a')):
                args.append(kw.value)
        for a in args:
            for s, ln in anclas(a):
                if not ok(s): malos.append((ln, s))
for ln, s in sorted(set(malos)): print(ln, s)
print('malos:', len(set(malos)))
