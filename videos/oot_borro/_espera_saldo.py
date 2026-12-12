# -*- coding: utf-8 -*-
"""Espera a que las cuentas de ElevenLabs sumen >= 600 créditos (recarga del usuario, 11-dic) y sale con 0. Tope 6 h."""
import sys, time
sys.path.insert(0, '.'); sys.path.insert(1, '../../nucleo')
import tts_eleven as T
t0 = time.time()
while time.time() - t0 < 6 * 3600:
    s = dict(T.saldos())
    if sum(v or 0 for v in s.values()) >= 600:
        print("saldo", s, flush=True); sys.exit(0)
    time.sleep(60)
print("sin recarga en 6 h", flush=True); sys.exit(1)
