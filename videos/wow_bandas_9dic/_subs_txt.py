# -*- coding: utf-8 -*-
"""Convierte los subtítulos automáticos (_subs/*.vtt, bajados con yt-dlp --write-auto-subs --skip-download) a texto con
segundo de inicio: _subs/<id>.<lang>.txt («SSSS  texto», sin las repeticiones del ASR). Para hallar el minuto exacto de
cada ajuste/macro (30-nov-2026, subagente A FASE 1). Uso: python _subs_txt.py ; luego grep -i 'palabra' _subs/*.txt"""
import glob
import os
import re

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_subs"))
for f in glob.glob("*.vtt"):
    t0, out, prev = None, [], ""
    for ln in open(f, encoding="utf-8", errors="replace"):
        m = re.match(r"(\d+):(\d+):(\d+)\.\d+ -->", ln)
        if m:
            t0 = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + int(m.group(3))
            continue
        s = re.sub(r"<[^>]+>", "", ln).strip()
        if not s or t0 is None or s == prev or s.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        if prev and s.startswith(prev):
            s = s[len(prev):].strip()
        prev = re.sub(r"<[^>]+>", "", ln).strip()
        if s:
            out.append(f"{t0:5d}  {s}")
    open(f[:-4] + ".txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(glob.glob("*.vtt")), "vtt -> txt")
