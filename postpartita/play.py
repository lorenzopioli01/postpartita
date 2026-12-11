"""Play against Stockfish, optionally forcing it to follow an opening.

The client sends the full move list every time, so the server can detect
threefold repetition and the 50-move rule, and Stockfish sees the history.
"""

from __future__ import annotations

import datetime
import io
import re
import threading
from typing import List, Optional

import chess
import chess.engine
import chess.pgn

from .engine import open_engine

# Approximate strength levels. Stockfish's UCI_Elo starts at 1320, so the
# weakest levels use "Skill Level" with a very shallow search instead.
LEVELS = {
    "800": {"label": "Principiante (≈800)", "skill": 0, "depth": 1, "time": 0.05},
    "1000": {"label": "Facile (≈1000)", "skill": 2, "depth": 3, "time": 0.1},
    "1200": {"label": "Club (≈1200)", "skill": 5, "depth": 5, "time": 0.15},
    "1400": {"label": "1400", "elo": 1400},
    "1600": {"label": "1600", "elo": 1600},
    "1800": {"label": "1800", "elo": 1800},
    "2000": {"label": "2000", "elo": 2000},
    "2200": {"label": "2200", "elo": 2200},
    "2500": {"label": "2500", "elo": 2500},
    "max": {"label": "Massima forza", "time": 1.0},
}
# Maia-3: plays like a human of that rating. It runs inside the page (see postpartita/maia),
# so the server never computes these moves; the entries give names and labels.
MAIA_ELOS = list(range(600, 2601, 100))
for _e in MAIA_ELOS:
    LEVELS[f"maia:{_e}"] = {"label": f"≈{_e}", "maia": _e}


def engine_name(level: str) -> str:
    return "Maia-3" if str(level).startswith("maia:") else "Stockfish"

REASON_IT = {
    chess.Termination.CHECKMATE: "scacco matto",
    chess.Termination.STALEMATE: "stallo",
    chess.Termination.INSUFFICIENT_MATERIAL: "materiale insufficiente",
    chess.Termination.THREEFOLD_REPETITION: "ripetizione di posizione",
    chess.Termination.FIVEFOLD_REPETITION: "ripetizione di posizione",
    chess.Termination.FIFTY_MOVES: "regola delle 50 mosse",
    chess.Termination.SEVENTYFIVE_MOVES: "regola delle 75 mosse",
}


def board_from(moves: List[str]) -> chess.Board:
    board = chess.Board()
    for u in moves:
        mv = chess.Move.from_uci(u)
        if mv not in board.legal_moves:
            raise ValueError(f"mossa non legale nella partita: {u}")
        board.push(mv)
    return board


def state(board: chess.Board) -> dict:
    outcome = board.outcome(claim_draw=True)
    legal = {}
    if not outcome:
        for mv in board.legal_moves:
            legal.setdefault(chess.square_name(mv.from_square), []).append(mv.uci())
    return {
        "fen": board.fen(),
        "over": outcome is not None,
        "result": outcome.result() if outcome else None,
        "reason": REASON_IT.get(outcome.termination, "fine partita") if outcome else None,
        "check": board.is_check(),
        "legal": legal,
    }


def parse_moves(text: str) -> dict:
    """'1.e4 e5 2.Nf3' (or UCI) -> validated move list."""
    tokens = [t for t in re.split(r"\s+", re.sub(r"\d+\.(\.\.)?", " ", text or "")) if t]
    board = chess.Board()
    ucis, sans, fens = [], [], [board.fen()]
    for t in tokens:
        if t in ("1-0", "0-1", "1/2-1/2", "*"):
            break
        try:
            mv = board.parse_san(t)
        except ValueError:
            try:
                mv = chess.Move.from_uci(t.lower())
                if mv not in board.legal_moves:
                    raise ValueError
            except ValueError:
                raise ValueError(f"mossa non valida: '{t}' (dopo {len(sans)} mosse)")
        sans.append(board.san(mv))
        ucis.append(mv.uci())
        board.push(mv)
        fens.append(board.fen())
    return {"ucis": ucis, "sans": sans, "fens": fens}


class Player:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.engine: Optional[chess.engine.SimpleEngine] = None
        self.path: Optional[str] = None

    def _engine(self, path: str) -> chess.engine.SimpleEngine:
        if self.engine is None or self.path != path:
            self.close()
            self.engine = open_engine(path)
            self.path = path
        return self.engine

    def close(self) -> None:
        if self.engine is not None:
            try:
                self.engine.quit()
            except Exception:  # noqa: BLE001
                pass
            self.engine = None

    def move(self, moves: List[str], level: str, path: str) -> dict:
        board = board_from(moves)
        if board.outcome(claim_draw=True):
            raise ValueError("la partita è già finita")
        cfg = LEVELS.get(level, LEVELS["1400"])
        if "maia" in cfg:
            raise ValueError("le mosse di Maia-3 vengono calcolate nella pagina")
        with self.lock:
            eng = self._engine(path)
            opts = {}
            if "elo" in cfg:
                opts = {"UCI_LimitStrength": True, "UCI_Elo": cfg["elo"], "Skill Level": 20}
            elif "skill" in cfg:
                opts = {"UCI_LimitStrength": False, "Skill Level": cfg["skill"]}
            else:
                opts = {"UCI_LimitStrength": False, "Skill Level": 20}
            for k, v in opts.items():
                try:
                    eng.configure({k: v})
                except chess.engine.EngineError:
                    pass
            limit = chess.engine.Limit(time=cfg.get("time", 0.5), depth=cfg.get("depth"))
            try:
                result = eng.play(board, limit)
            except (chess.engine.EngineTerminatedError, chess.engine.EngineError):
                self.engine = None
                raise
        mv = result.move
        san = board.san(mv)
        board.push(mv)
        return {"uci": mv.uci(), "san": san, **state(board)}

    @staticmethod
    def save_pgn(moves: List[str], user_color: str, user_name: str, level: str,
                 opening: str, result: str, reason: str, imposed: Optional[List[int]] = None) -> str:
        board = board_from(moves)
        game = chess.pgn.Game.from_board(board)
        marks = set(imposed or [])
        for i, node in enumerate(game.mainline()):
            if i in marks:
                note = "Mossa imposta dal giocatore a Stockfish"
                if hasattr(type(node), "comments"):   # python-chess >= 2
                    node.comments = [note]
                else:
                    node.comment = note
        lab = LEVELS.get(level, {}).get("label", level)
        sf = f"{engine_name(level)} {lab}"
        game.headers["Event"] = "PostPartita contro Stockfish"
        game.headers["Site"] = "PostPartita"
        game.headers["Date"] = datetime.date.today().strftime("%Y.%m.%d")
        game.headers["White"] = user_name if user_color == "white" else sf
        game.headers["Black"] = sf if user_color == "white" else user_name
        game.headers["Result"] = result or "*"
        game.headers["TimeControl"] = "-"
        if opening:
            game.headers["Opening"] = opening
        if reason:
            game.headers["Termination"] = reason
        out = io.StringIO()
        print(game, file=out)
        return out.getvalue()


PLAYER = Player()
