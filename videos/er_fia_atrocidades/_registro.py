"""Registro de cierre (28-dic): canal, BITACORA, tabla A/B, ESTADO y control de calidad. Una sola vez."""
import json, re, io
def lee(p): return io.open(p, encoding='utf-8', newline='').read()
def pon(p, t): io.open(p, 'w', encoding='utf-8', newline='').write(t)
ID = 'IpSzh3UTXOY'
# canal
p = 'canales/runa_caida.json'; crudo = lee(p); d = json.loads(crudo)
if not any(x.get('id') == ID for x in d['publicados']):
    e = {"titulo": "5 atrocidades de FIA que ABRAZASTE sin saberlo", "id": ID, "programado": "2026-12-31T18:01:00Z",
         "publicado": "2026-12-31T18:01:00Z", "video": "er_fia_atrocidades", "fecha": None, "visibilidad": "private",
         "formato": "5 atrocidades en 2.ª persona (19:13), Kit Atlas 10 tomas (23 %, 21,2 % a la vista), clips reales, OST oficial, 5 MG nuevos · pedido en comentarios",
         "nota": "subido 28-dic ~22:50; anuncios + MID-ROLL + cuestionario «Adecuado» ✔; 0 reclamaciones; miniaturas en 5 idiomas ✔; pantalla final ✔; A/B de 3 miniaturas guardada (arranca al ser público); pendiente: comentario fijado el 31-dic"}
    d['publicados'].append(e)
    nl = '\r\n' if '\r\n' in crudo else '\n'
    t = json.dumps(d, ensure_ascii=False, indent=2).replace('\n', nl)
    pon(p, t + (nl if crudo.endswith('\n') else ''))
# bitácora
p = 'BITACORA.md'; t = lee(p)
if ID not in t:
    nl = '\r\n' if '\r\n' in t else '\n'
    pon(p, t.rstrip('\r\n') + nl + "- 28-dic-2026 22:50 · Runa Caída · `er_fia_atrocidades` «5 atrocidades de FIA que ABRAZASTE sin saberlo» (19:13, Atlas 23 % / 21,2 % a la vista, 10 tomas del Gavilán con revisor aparte, Profeta plano) SUBIDO y PROGRAMADO jue 31-dic 12:01 CDMX (18:01Z): https://youtu.be/IpSzh3UTXOY · Studio completo: anuncios + mid-roll + cuestionario («Adecuado»), 0 reclamaciones, miniatura en en-US/pt-BR/ar/id/ru, pantalla final (último, mejor opción, suscribirse) y A/B de 3 miniaturas; al salir público: comentario fijado y ver que arranque la A/B" + nl)
# A/B
p = 'docs/pruebas_ab_miniaturas.md'; t = lee(p)
if ID not in t:
    nl = '\r\n' if '\r\n' in t else '\n'
    fila = "| Runa Caída | er_fia_atrocidades | IpSzh3UTXOY | N Fia abraza al Sinluz junto a la chimenea · A Fia sobre el castillo en losa · A Fia con la brasa sobre el mapa (las tres «NO ERA CARIÑO») | 31-dic 12:01, armada el 28 | |"
    L = t.split(nl); i = max(k for k, l in enumerate(L) if l.startswith('| Radio Yermo | fo_malvados_15') or l.startswith('| Runa Caída | er_sellen'))
    L.insert(i + 1, fila); pon(p, nl.join(L))
# estado
p = 'videos/er_fia_atrocidades/ESTADO.md'; t = lee(p); nl = '\r\n' if '\r\n' in t else '\n'
t = re.sub(r'^- etapa:.*?(?=\r?$)', '- etapa: SUBIDO y PROGRAMADO jue 31-dic-2026 12:01 CDMX → https://youtu.be/IpSzh3UTXOY · Studio completo', t, 1, re.M)
t = re.sub(r'^- siguiente:.*?(?=\r?$)', '- siguiente: 31-dic, ya público: comentario fijado como @RunaCaída y ver que la A/B diga «En curso» · 2-ene: medir la hipótesis (≥ 4 200 interesadas, día 0 + día 1) · 29/30-dic: cerrar la de Sellen en la fórmula', t, 1, re.M)
t = t.replace('## Decisiones sin el usuario (§R79)' + nl, '## Decisiones sin el usuario (§R79)' + nl + '- [28-dic] FECHA: jue 31-dic 12:01 y no mié 30: el Atlas acabó de renderizarse a las 21:40 y el MASTER a las 22:35; el jueves deja margen de revisión y no compite el mismo día con Radio Yermo (mié 12:07).' + nl, 1)
t = t.replace('## En curso' + nl, '## En curso' + nl + '- [28-dic ~23:10] ✅ STUDIO COMPLETO, comprobado al recargar: anuncios + mid-roll + cuestionario, 0 reclamaciones, 5 miniaturas por idioma, pantalla final 18:53-19:13 (último vídeo, mejor opción, suscribirse), A/B de 3 miniaturas guardada. ✅ Registrado en canal, BITACORA y tabla A/B. No correr `yt aplicar` ni cambiar la miniatura mientras corra la A/B.' + nl, 1)
pon(p, t)
# control
p = 'videos/er_fia_atrocidades/control_calidad.md'; t = lee(p); nl = '\r\n' if '\r\n' in t else '\n'
t = t.replace('◐ repetir en el MASTER', '✔ medida en el MASTER (1088,5-1093,5 s: −15 dB sobre música a −33)')
t = t.replace('◐ `candados_entrega.comentarios` en `chequeo`', '✔ candado OK en `verificar`')
t = t.replace('◐ 23 % / 21,2 %', '✔ 23 % / 21,2 %').replace('; faltan renders', '; las diez renderizadas y miradas')
t = t.replace('| ◐ revisor aparte |', '| ✔ revisor aparte, diez de diez |')
t = t.rstrip('\r\n') + nl + '| MASTER | ✔ 19:13, CER 0,0044, mirado entero cada 3,5 s; un clip corregido (Lionel, 5:51) |' + nl + '| Subida, Studio y registros | ✔ IpSzh3UTXOY, jue 31-dic 12:01 CDMX; falta solo el comentario fijado cuando sea público |' + nl
pon(p, t)
