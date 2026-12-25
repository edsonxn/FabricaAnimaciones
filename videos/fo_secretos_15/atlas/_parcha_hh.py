"""25-dic: quita de la losa de H&H los dos montones que colgaban fuera (sus mallas comparten nombre con otros: `oculta` no los separa)."""
from _parcha_vivos import E
s = E("sec_hh_fabrica")
for n in ("rubblepile02.005", "rubblepile04.003"): del s.J["nodes"][s.nodo(n)]["mesh"]
s.guarda()
