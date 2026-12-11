"""PostPartita as a desktop app: the same local server, shown in its own window.

Run with `python -m postpartita.desktop` or through the PostPartita.exe built by
"Crea o aggiorna app.bat". Needs pywebview for the window (falls back to the browser).
"""

from __future__ import annotations

import json
import sys
import threading
import urllib.request
import webbrowser

PORT = 8765


def _running_instance(port: int) -> bool:
    """Is this same version of PostPartita already answering on this port? (second double click)
    An older copy left running (for example from the terminal) is not reused: the app then
    starts its own server on the next free port, so you always see the version you opened."""
    from . import __version__
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/ping", timeout=1.5) as r:
            info = json.loads(r.read().decode())
        return info.get("app") == "postpartita" and info.get("version") == __version__
    except Exception:
        return False


def main() -> int:
    from . import web

    web.DESKTOP = True
    from . import update
    update.cleanup()   # leftover installer of the previous update
    if _running_instance(PORT):
        port, ours = PORT, False
    else:
        port, ours = web.start_background(PORT), True
    url = f"http://127.0.0.1:{port}/"

    try:
        import webview  # pywebview
    except ImportError:
        webview = None

    if webview is None:
        # No window library: use the browser and keep the server alive.
        print(f"PostPartita è attivo su {url}  (Ctrl+C per chiudere)")
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
        try:
            threading.Event().wait()
        except KeyboardInterrupt:
            pass
    else:
        try:
            webview.settings["ALLOW_DOWNLOADS"] = True   # "Esporta i miei dati"
        except Exception:
            pass
        window = webview.create_window("PostPartita", url, width=1360, height=900, min_size=(380, 600),
                                       background_color="#171B22", text_select=True)
        from . import update
        update.on_exit = window.destroy   # the updater closes the app before installing
        webview.start(private_mode=False)

    if ours:
        web.EXPLORER.close()
        web.PLAYER.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
