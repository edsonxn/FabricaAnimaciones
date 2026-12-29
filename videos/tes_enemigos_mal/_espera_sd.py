"""Espera a que YouTube termine de procesar el video (1 consulta cada 2 min)."""
import sys, time
sys.path.insert(0, 'nucleo')
import youtube as y
cid = 'UCWeCfdm8py6dYKHq7HwUIXw'; vid = 'QHBtibHHAWU'
for _ in range(60):
    try:
        r = y.api(cid, 'GET', '/videos', params=dict(part='processingDetails,status,contentDetails', id=vid))
        v = r['items'][0]; p = v['processingDetails']['processingStatus']
        print(time.strftime('%H:%M'), p, v['status'].get('publishAt'), v['contentDetails'].get('definition'), flush=True)
        if p != 'processing': break
    except Exception as e:
        print('error', repr(e)[:300], flush=True)
        if _ == 0: break
    time.sleep(120)
