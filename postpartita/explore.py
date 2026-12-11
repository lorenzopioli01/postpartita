"""Free exploration: try your own moves on the analysis board.

python-chess checks legality and produces SAN; a dedicated Stockfish
process (separate from the game-analysis worker) evaluates each position
the user reaches. Results are cached per FEN so stepping back and forth
is instant.
"""

from __future__ import annotations

import os
import threading
from typing import Dict, List, Optional

import chess
import chess.engine

from .engine import open_engine

from .analysis import _san_line, fmt_eval, sacrifice_value, win_pct

LABEL = {"inaccuracy": "Imprecisione.", "mistake": "Errore.", "blunder": "Grave errore."}


class Explorer:
    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.engine: Optional[chess.engine.SimpleEngine] = None
        self.path: Optional[str] = None
        self.cache: Dict[str, dict] = {}

    # ------------------------------------------------------------ engine

    def _engine(self, path: str) -> chess.engine.SimpleEngine:
        if self.engine is None or self.path != path:
            if self.engine is not None:
                try:
                    self.engine.quit()
                except Exception:  # noqa: BLE001
                    pass
            self.engine = open_engine(path)
            try:
                self.engine.configure({"Threads": max(1, (os.cpu_count() or 2) - 1), "Hash": 64})
            except chess.engine.EngineError:
                pass
            self.path = path
        return self.engine

    def analyse(self, fen: str, path: str, seconds: float) -> dict:
        if fen in self.cache:
            return self.cache[fen]
        board = chess.Board(fen)
        if board.is_checkmate():
            res = {"cp": -10000 if board.turn == chess.WHITE else 10000, "mate": None, "pv": []}
        elif board.is_game_over():
            res = {"cp": 0, "mate": None, "pv": []}
        else:
            with self.lock:
                try:
                    info = self._engine(path).analyse(board, chess.engine.Limit(time=seconds, depth=22))
                except (chess.engine.EngineTerminatedError, chess.engine.EngineError):
                    self.engine = None
                    raise
            score = info["score"].white()
            res = {"cp": score.score(mate_score=10000), "mate": score.mate(),
                   "pv": [m.uci() for m in info.get("pv", [])]}
        if len(self.cache) > 5000:
            self.cache.clear()
        self.cache[fen] = res
        return res

    def close(self) -> None:
        with self.lock:
            if self.engine is not None:
                try:
                    self.engine.quit()
                except Exception:  # noqa: BLE001
                    pass
                self.engine = None

    # ------------------------------------------------------------ api

    @staticmethod
    def legal(fen: str) -> Dict[str, List[str]]:
        board = chess.Board(fen)
        moves: Dict[str, List[str]] = {}
        for mv in board.legal_moves:
            moves.setdefault(chess.square_name(mv.from_square), []).append(mv.uci())
        return moves

    @staticmethod
    def play(fen: str, uci: str) -> dict:
        board = chess.Board(fen)
        move = chess.Move.from_uci(uci)
        if move not in board.legal_moves:
            raise ValueError("mossa non legale")
        color = "white" if board.turn == chess.WHITE else "black"
        num = board.fullmove_number
        san = board.san(move)
        board.push(move)
        return {"fen": board.fen(), "san": san, "uci": uci, "color": color, "num": num,
                "over": board.is_game_over(), "legal": Explorer.legal(board.fen())}

    def evaluate(self, fen: str, prev: str, uci: str, path: str, seconds: float) -> dict:
        before = self.analyse(prev, path, seconds)
        after = self.analyse(fen, path, seconds)
        pb, ab = chess.Board(prev), chess.Board(fen)
        move = chess.Move.from_uci(uci)
        sgn = 1 if pb.turn == chess.WHITE else -1
        wb, wa = win_pct(sgn * before["cp"]), win_pct(sgn * after["cp"])
        best = before["pv"][0] if before["pv"] else None
        is_best = best == uci
        drop = 0.0 if is_best else max(0.0, wb - wa)

        if is_best and sacrifice_value(pb, move) >= 2 and wa > 40:
            cls = "brilliant"
        elif is_best:
            cls = "best"
        elif drop < 2:
            cls = "excellent"
        elif drop < 5:
            cls = "good"
        elif drop < 10:
            cls = "inaccuracy"
        elif drop < 20:
            cls = "mistake"
        else:
            cls = "blunder"

        best_san = pb.san(chess.Move.from_uci(best)) if best else None
        next_moves = [chess.Move.from_uci(u) for u in after["pv"]]
        next_line = _san_line(ab, next_moves, 5) if next_moves else ""

        if ab.is_checkmate():
            explain = "Scacco matto!"
        elif ab.is_stalemate():
            explain = "Stallo: patta."
        elif cls == "brilliant":
            explain = "Un sacrificio, ed è la mossa migliore. Brillante!"
        elif cls == "best":
            explain = "La mossa migliore secondo il motore."
        elif cls == "excellent":
            explain = "Ottima mossa, praticamente come quella del motore."
        else:
            parts = [LABEL.get(cls, "Buona mossa.")]
            if wb < 12 and cls in ("good", "inaccuracy"):
                parts.append("La posizione era già persa o quasi: la mossa cambia poco.")
            if after["mate"] is not None and sgn * after["mate"] < 0:
                parts.append(f"Ora l'avversario ha matto in {abs(after['mate'])}.")
            if best_san:
                parts.append(f"Meglio era {best_san}.")
            explain = " ".join(parts)

        return {
            "cls": cls, "explain": explain, "drop": round(drop, 1),
            "eval_str": "#" if ab.is_checkmate() else fmt_eval(after["cp"], after["mate"]),
            "wp_white": round(win_pct(after["cp"]), 1),
            "best_uci": best, "best_san": best_san,
            "next_uci": next_moves[0].uci() if next_moves else None, "next_line": next_line,
        }


EXPLORER = Explorer()
