"""Start Stockfish the same way everywhere."""

from __future__ import annotations

import subprocess
import sys

import chess.engine


def open_engine(path: str) -> chess.engine.SimpleEngine:
    """Like SimpleEngine.popen_uci, but on Windows without the black console window
    that would otherwise pop up when the desktop app (which has no console) starts it."""
    kwargs = {}
    if sys.platform == "win32":
        kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
    return chess.engine.SimpleEngine.popen_uci(path, **kwargs)
