"""Candado: un solo ffmpeg a la vez entre _bodega.py, _hoja_bodega.py, _plan_clips.py y _cortar.py (Edson, 29-dic: sin estorbar a Runa y la novela)."""
import contextlib, os, psutil, time
L = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bodega", "_ffmpeg.lock")


@contextlib.contextmanager
def uno():
    while True:
        try:
            f = os.open(L, os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(f, str(os.getpid()).encode()); os.close(f); break
        except (FileExistsError, PermissionError):
            try:
                p = int(open(L).read() or 0)
                if p and not psutil.pid_exists(p): os.remove(L); continue
            except (OSError, ValueError): pass
            time.sleep(1)
    try: yield
    finally: os.remove(L)
