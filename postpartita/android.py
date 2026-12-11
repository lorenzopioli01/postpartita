"""Entry point for the Android app (called from Java through Chaquopy).

The app passes its private files folder and the path of the Stockfish
binary shipped as a native library; we start the same local web server
the desktop version uses and return its port, which the WebView opens.
"""

import os


def start(files_dir: str, stockfish_path: str) -> int:
    home = os.path.join(files_dir, "postpartita")
    os.environ["POSTPARTITA_HOME"] = home
    from . import store
    store.HOME = home                     # in case store was imported earlier
    try:
        os.chmod(stockfish_path, 0o755)
    except OSError:
        pass                              # nativeLibraryDir is read-only but already executable
    cfg = store.load_config()
    cfg["stockfish"] = stockfish_path     # the path changes when the app is updated
    cfg["platform"] = "android"
    store.save_config(cfg)
    from .web import start_background
    return start_background(int(cfg.get("port", 8765)))
