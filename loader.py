"""BTAOo loader.
Runs the app code straight from CODE_URL (GitHub Pages). Nothing is saved on this PC.
If the link is removed, empty or marked disabled, the app will not start, and a running app stops itself.
"""
import sys
sys.dont_write_bytecode = True
import base64, json, os, threading, time, types, urllib.error, urllib.request, zlib

CODE_URL = 'https://timeofficetimeoffice35-gif.github.io/Btaoo/'     # code repo ka Pages link (Settings > Pages)
FILES = ['lan_messenger.py']
TIMEOUT = 10
CHECK_MIN = 5          # a running app re-checks the link every 5 minutes

# Libraries used by the downloaded code - imported here only so PyInstaller packs them into the exe.
try:
    import hashlib, hmac, io, queue, secrets, shutil, socket, sqlite3, struct, subprocess, traceback, uuid   # noqa: F401
    import ctypes, ctypes.wintypes, winsound, winreg   # noqa: F401
    import tkinter, tkinter.ttk, tkinter.filedialog, tkinter.simpledialog, tkinter.messagebox, tkinter.font   # noqa: F401
    import PIL, PIL.Image, PIL.ImageTk, PIL.ImageGrab, PIL.ImageDraw   # noqa: F401
except ImportError:
    pass

BASE = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, 'frozen', False) else __file__))
G = {}                 # globals of the running app


def fetch():
    """-> ('ok', {file: source}) | ('gone', reason) link removed / disabled / broken | ('offline', reason) no internet."""
    try:
        req = urllib.request.Request(f"{CODE_URL.rstrip('/')}/data.txt?t={int(time.time())}",
                                     headers={'Cache-Control': 'no-cache', 'User-Agent': 'BTAOo'})
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            raw = r.read()
    except urllib.error.HTTPError as ex:
        return ('gone', f'HTTP {ex.code}') if ex.code in (404, 410) else ('offline', f'HTTP {ex.code}')
    except Exception as ex:
        return 'offline', str(ex)
    try:
        d = json.loads(zlib.decompress(base64.b64decode(raw)).decode('utf-8'))
        if '__disabled__' in d:
            return 'gone', 'disabled (' + str(d['__disabled__']) + ')'
        for f in FILES:
            compile(d[f], f, 'exec')            # KeyError = file missing
    except Exception as ex:
        return 'gone', f'invalid or incomplete code ({ex!r})'
    return 'ok', d


def fail(msg):
    import tkinter
    from tkinter import messagebox
    r = tkinter.Tk(); r.withdraw()
    messagebox.showerror('BTAOo', msg)
    sys.exit(1)


def stop_app(reason):
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, f'BTAOo has been disabled.\n{reason}', 'BTAOo', 0x10)
    except Exception:
        pass
    os._exit(1)


def watchdog():
    while True:
        time.sleep(CHECK_MIN * 60)
        st, info = fetch()
        if st == 'gone':
            time.sleep(60)                      # confirm once, in case a deploy was just running
            st, info = fetch()
            if st == 'gone':
                stop_app(info)


def run(code):
    """Run the app from memory (nothing written to disk)."""
    G.update({'__name__': '__main__', '__file__': os.path.join(BASE, 'lan_messenger.py')})
    exec(compile(code['lan_messenger.py'], 'lan_messenger.py', 'exec'), G)


def main():
    st, info = fetch()
    if st == 'gone':
        fail(f'BTAOo is disabled.\n{info}')
    if st != 'ok':
        fail(f'Internet connection is required to start BTAOo.\n{info}')
    threading.Thread(target=watchdog, daemon=True).start()
    run(info)


if __name__ == '__main__':
    main()
