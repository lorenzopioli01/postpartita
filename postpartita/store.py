"""Local storage: config, cached games and analyses, under ~/.postpartita."""

from __future__ import annotations

import json
import os
import shutil
import threading
from typing import Dict, List, Optional

HOME = os.environ.get("POSTPARTITA_HOME", os.path.join(os.path.expanduser("~"), ".postpartita"))
_lock = threading.RLock()

DEFAULT_CONFIG = {
    "chesscom": "",
    "lichess": "",
    "depth": 14,
    "max_time": 0.3,  # seconds per position, caps slow positions
    "stockfish": "",
    "port": 8765,
    "months": 3,       # chess.com months to download
    "lichess_max": 60, # lichess games to download
}


def _path(*parts: str) -> str:
    return os.path.join(HOME, *parts)


def _read(path: str, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def _write(path: str, data) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    os.replace(tmp, path)


def load_config() -> dict:
    cfg = dict(DEFAULT_CONFIG)
    cfg.update(_read(_path("config.json"), {}))
    return cfg


def save_config(cfg: dict) -> None:
    with _lock:
        _write(_path("config.json"), cfg)


def _has_avx2() -> bool:
    """Can this processor run the faster AVX2 build of Stockfish? (Windows only; False if unsure)"""
    import sys
    if sys.platform != "win32":
        return False
    try:
        import ctypes
        return bool(ctypes.windll.kernel32.IsProcessorFeaturePresent(40))  # PF_AVX2_INSTRUCTIONS_AVAILABLE
    except Exception:
        return False


def bundled_stockfish() -> Optional[str]:
    """Stockfish shipped next to the desktop app (PostPartita.exe/stockfish/stockfish.exe)."""
    import sys
    if not getattr(sys, "frozen", False):
        return None
    folder = os.path.join(os.path.dirname(sys.executable), "stockfish")
    names = ["stockfish.exe", "stockfish"]
    if _has_avx2():
        names.insert(0, "stockfish-avx2.exe")
    names.append("stockfish-sse41.exe")   # works on older processors too
    for name in names:
        if os.path.isfile(os.path.join(folder, name)):
            return os.path.join(folder, name)
    return None


def find_stockfish(cfg: dict) -> Optional[str]:
    candidates = [cfg.get("stockfish"), bundled_stockfish(), os.environ.get("STOCKFISH"), shutil.which("stockfish"),
                  "/usr/games/stockfish", "/opt/homebrew/bin/stockfish", "/usr/local/bin/stockfish",
                  shutil.which("stockfish.exe")]
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    return None


# ---------------------------------------------------------------- games


def load_games() -> Dict[str, dict]:
    with _lock:
        return _read(_path("games.json"), {})


def save_games(new: List[dict]) -> Dict[str, dict]:
    with _lock:
        games = load_games()
        for g in new:
            games[g["id"]] = {**games.get(g["id"], {}), **g}
        _write(_path("games.json"), games)
        return games


def get_game(gid: str) -> Optional[dict]:
    return load_games().get(gid)


def _safe(gid: str) -> str:
    return "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in gid)


def load_analysis(gid: str) -> Optional[dict]:
    return _read(_path("analyses", _safe(gid) + ".json"), None)


def save_analysis(gid: str, data: dict) -> None:
    with _lock:
        _write(_path("analyses", _safe(gid) + ".json"), data)


def analysed_ids() -> set:
    d = _path("analyses")
    if not os.path.isdir(d):
        return set()
    out = set()
    for g in load_games().values():
        if os.path.exists(os.path.join(d, _safe(g["id"]) + ".json")):
            out.add(g["id"])
    return out


def load_opening_progress() -> dict:
    return _read(_path("openings.json"), {})


def record_opening_run(line_id: str, errors: int) -> dict:
    import time
    with _lock:
        prog = load_opening_progress()
        p = prog.get(line_id, {"runs": 0, "perfect": 0, "streak": 0, "last": 0})
        p["runs"] += 1
        p["last"] = int(time.time())
        if errors == 0:
            p["perfect"] += 1
            p["streak"] += 1
        else:
            p["streak"] = 0
        p["learned"] = p.get("learned", False) or p["streak"] >= 2
        prog[line_id] = p
        _write(_path("openings.json"), prog)
        return p


def load_puzzle_progress() -> dict:
    return _read(_path("puzzles.json"), {})


def record_puzzle(pid: str, solved: bool, clean: bool) -> dict:
    import time
    with _lock:
        prog = load_puzzle_progress()
        p = prog.get(pid, {"attempts": 0, "solved": False, "clean": False})
        p["attempts"] += 1
        p["solved"] = p["solved"] or solved
        if p["attempts"] == 1:
            p["clean"] = bool(solved and clean)   # solved at first sight, no hints
        p["last"] = int(time.time())
        prog[pid] = p
        _write(_path("puzzles.json"), prog)
        return p


def with_tactics(gid: str, a: Optional[dict]) -> Optional[dict]:
    """Add tactical themes to an analysis saved before they existed (no engine needed)."""
    from .tactics import annotate, needs_update
    if needs_update(a):
        annotate(a)
        a.pop("game", None)
        save_analysis(gid, a)
    return a


def belongs(g: dict, cfg: Optional[dict] = None) -> bool:
    """Is this one of the current accounts' games? Games added by hand (links, PGN, games
    against Stockfish) always count; downloaded ones only for the current usernames, so
    switching account does not mix two people's games (nothing is deleted)."""
    if not g:
        return False
    if g.get("imported"):
        return True
    site = g.get("site")
    if site not in ("chess.com", "lichess"):
        return True
    cfg = cfg or load_config()
    me = ((cfg.get("chesscom") if site == "chess.com" else cfg.get("lichess")) or "").lower()
    return bool(me) and me in ((g.get("white") or "").lower(), (g.get("black") or "").lower())


def all_analyses() -> List[dict]:
    games = load_games()
    cfg = load_config()
    out = []
    for gid in analysed_ids():
        g = games.get(gid)
        if g is not None and not belongs(g, cfg):
            continue
        a = with_tactics(gid, load_analysis(gid))
        if a:
            a["game"] = g if g is not None else a.get("game", {})
            out.append(a)
    return out
