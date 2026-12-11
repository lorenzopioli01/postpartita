"""Analyse one game with Stockfish and classify every move.

Move quality is measured like Lichess does: centipawns are converted to
winning chances (win%), and a move is judged by how much win% it throws
away compared with the engine's best move. Labels follow chess.com's Game
Review vocabulary (Brilliant, Great, Best, ... Miss, Blunder).
"""

from __future__ import annotations

import io
import math
import os
import re
from typing import Callable, List, Optional

import chess
import chess.engine
import chess.pgn

from .engine import open_engine

VERSION = 2

VAL = {chess.PAWN: 1, chess.KNIGHT: 3, chess.BISHOP: 3, chess.ROOK: 5, chess.QUEEN: 9, chess.KING: 0}
NAME_IT = {chess.PAWN: "il pedone", chess.KNIGHT: "il cavallo", chess.BISHOP: "l'alfiere",
           chess.ROOK: "la torre", chess.QUEEN: "la donna", chess.KING: "il re"}
PIECE_KEY = {chess.PAWN: "pedone", chess.KNIGHT: "cavallo", chess.BISHOP: "alfiere",
             chess.ROOK: "torre", chess.QUEEN: "donna", chess.KING: "re"}

CLASSES = ["brilliant", "great", "best", "excellent", "good", "book",
           "inaccuracy", "mistake", "miss", "blunder"]


def win_pct(cp: float) -> float:
    cp = max(-4000.0, min(4000.0, cp))
    return 50 + 50 * (2 / (1 + math.exp(-0.00368208 * cp)) - 1)


def move_accuracy(drop: float) -> float:
    return max(0.0, min(100.0, 103.1668 * math.exp(-0.04354 * drop) - 3.1669))


def game_accuracy(accs: List[float]) -> Optional[float]:
    """Like Lichess: average of the mean and the harmonic mean, so blunders weigh."""
    if not accs:
        return None
    mean = sum(accs) / len(accs)
    harmonic = len(accs) / sum(1 / max(a, 5.0) for a in accs)
    return round((mean + harmonic) / 2, 1)


def parse_tc(tc: str):
    m = re.match(r"(\d+)(?:\+(\d+))?$", tc or "")
    if not m:
        return None, 0
    return int(m.group(1)), int(m.group(2) or 0)


def non_pawn_material(board: chess.Board) -> int:
    return sum(VAL[pt] * (len(board.pieces(pt, chess.WHITE)) + len(board.pieces(pt, chess.BLACK)))
               for pt in (chess.KNIGHT, chess.BISHOP, chess.ROOK, chess.QUEEN))


def sacrifice_value(before: chess.Board, move: chess.Move) -> int:
    """Net material the mover leaves en prise with this move (0 if none)."""
    piece = before.piece_at(move.from_square)
    if not piece or piece.piece_type == chess.KING:
        return 0
    captured = before.piece_at(move.to_square)
    cap_val = VAL[captured.piece_type] if captured else (1 if before.is_en_passant(move) else 0)
    after = before.copy(stack=False)
    after.push(move)
    if after.is_checkmate():
        return 0
    us = piece.color
    sq = move.to_square
    pt = after.piece_type_at(sq)
    if pt is None or pt in (chess.PAWN, chess.KING):
        return 0
    attackers = [a for a in after.attackers(not us, sq)
                 if after.is_legal(chess.Move(a, sq))
                 or after.is_legal(chess.Move(a, sq, promotion=chess.QUEEN))]
    if not attackers:
        return 0
    min_att = min(100 if after.piece_type_at(a) == chess.KING else VAL[after.piece_type_at(a)]
                  for a in attackers)
    defended = bool(after.attackers(us, sq))
    loss = VAL[pt] if not defended else max(0, VAL[pt] - min_att)
    return max(0, loss - cap_val)


def _cp(score: chess.engine.PovScore) -> int:
    return score.white().score(mate_score=10000)


def _mate(score: chess.engine.PovScore) -> Optional[int]:
    return score.white().mate()


def fmt_eval(cp: int, mate: Optional[int]) -> str:
    if mate is not None:
        return f"M{mate}" if mate > 0 else f"-M{-mate}"
    return f"{cp / 100:+.1f}"


def _san_line(board: chess.Board, pv: List[chess.Move], n: int = 4) -> str:
    b = board.copy(stack=False)
    out = []
    for mv in pv[:n]:
        if mv not in b.legal_moves:
            break
        prefix = f"{b.fullmove_number}." if b.turn == chess.WHITE else (f"{b.fullmove_number}..." if not out else "")
        out.append(prefix + b.san(mv))
        b.push(mv)
    return " ".join(out)


def analyse_game(game: dict, engine_path: str, depth: int = 14, max_time: float = 0.3,
                 progress: Optional[Callable[[int, int], None]] = None) -> dict:
    pgn = chess.pgn.read_game(io.StringIO(game["pgn"]))
    if pgn is None:
        raise ValueError("PGN illeggibile")
    board = pgn.board()
    boards = [board.copy()]
    moves, clocks = [], []
    for node in pgn.mainline():
        moves.append(node.move)
        clocks.append(node.clock())
        board.push(node.move)
        boards.append(board.copy())
    n = len(moves)
    initial, inc = parse_tc(game.get("time_control") or pgn.headers.get("TimeControl", ""))

    evals, mates, bests, pvs, seconds = [], [], [], [], []
    engine = open_engine(engine_path)
    try:
        try:
            engine.configure({"Threads": max(1, (os.cpu_count() or 2) - 1), "Hash": 128})
        except chess.engine.EngineError:
            pass
        for i, b in enumerate(boards):
            if progress:
                progress(i, len(boards))
            if b.is_checkmate():
                evals.append(-10000 if b.turn == chess.WHITE else 10000)
                mates.append(0)
                bests.append(None); pvs.append([]); seconds.append(None)
                continue
            if b.is_game_over():
                evals.append(0); mates.append(None)
                bests.append(None); pvs.append([]); seconds.append(None)
                continue
            infos = engine.analyse(b, chess.engine.Limit(depth=depth, time=max_time), multipv=2)
            top = infos[0]
            evals.append(_cp(top["score"]))
            mates.append(_mate(top["score"]))
            pv = top.get("pv", [])
            pvs.append(pv)
            bests.append(pv[0] if pv else None)
            seconds.append(_cp(infos[1]["score"]) if len(infos) > 1 else None)
    finally:
        engine.quit()
    if progress:
        progress(len(boards), len(boards))

    book_plies = int(game.get("book_plies") or 6)
    out_moves = []
    prev_clock = {chess.WHITE: initial, chess.BLACK: initial}
    for i, mv in enumerate(moves):
        before, after = boards[i], boards[i + 1]
        color = before.turn
        sgn = 1 if color == chess.WHITE else -1
        wp_before = win_pct(sgn * evals[i])
        wp_after = win_pct(sgn * evals[i + 1])
        is_best = bests[i] is not None and mv == bests[i]
        drop = 0.0 if is_best else max(0.0, wp_before - wp_after)
        acc = move_accuracy(drop)
        san = before.san(mv)
        best_san = before.san(bests[i]) if bests[i] else None
        piece = before.piece_type_at(mv.from_square)
        sac = sacrifice_value(before, mv)
        recapture = i > 0 and before.is_capture(mv) and mv.to_square == moves[i - 1].to_square
        forced = before.legal_moves.count() <= 2
        only = (seconds[i] is not None and is_best and not recapture and not forced
                and wp_before - win_pct(sgn * seconds[i]) >= 20)
        prev_opp_drop = out_moves[-1]["drop"] if out_moves else 0.0

        if i < book_plies and drop < 3:
            cls = "book"
        elif (is_best or drop < 2) and sac >= 2 and wp_after > 40 and (
                wp_before < 92 or (mates[i] is not None and sgn * mates[i] > 0)):
            cls = "brilliant"
        elif only and wp_before < 95 and wp_after > 30:
            cls = "great"
        elif prev_opp_drop >= 15 and drop >= 10 and wp_after >= 35:
            cls = "miss"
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

        # clocks
        clk = clocks[i]
        spent = None
        start = prev_clock[color]
        if clk is not None and start is not None:
            spent = max(0.0, start - clk + inc)
        pressure = bool(start is not None and initial and start < max(20.0, 0.1 * initial))
        if clk is not None:
            prev_clock[color] = clk

        npm = non_pawn_material(before)
        phase = "endgame" if npm <= 26 else "opening" if (i < 20 and npm >= 50) else "middlegame"

        refut = _san_line(after, pvs[i + 1], 4) if pvs[i + 1] else ""
        best_line = _san_line(before, pvs[i], 4) if pvs[i] else ""
        explain = _explain(cls, san, best_san, best_line, refut, before, after, mv, pvs[i + 1],
                           mates[i], mates[i + 1], sgn, sac)

        out_moves.append({
            "ply": i + 1, "color": "white" if color == chess.WHITE else "black",
            "san": san, "uci": mv.uci(), "best_san": best_san,
            "best_uci": bests[i].uci() if bests[i] else None,
            "eval": max(-1500, min(1500, evals[i + 1])), "mate": mates[i + 1],
            "eval_str": "#" if after.is_checkmate() else fmt_eval(evals[i + 1], mates[i + 1]),
            "wp_white": round(win_pct(evals[i + 1]), 1),
            "drop": round(drop, 1), "acc": round(acc, 1), "cls": cls, "explain": explain,
            "clock": clk, "spent": round(spent, 1) if spent is not None else None,
            "pressure": pressure, "phase": phase, "piece": PIECE_KEY[piece],
        })

    def side(c: str) -> dict:
        ms = [m for m in out_moves if m["color"] == c]
        rated = [m["acc"] for m in ms if m["cls"] != "book"]
        counts = {k: sum(1 for m in ms if m["cls"] == k) for k in CLASSES}
        return {"accuracy": game_accuracy(rated), "counts": counts}

    key = sorted(
        [i for i, m in enumerate(out_moves) if m["cls"] in ("brilliant", "great", "miss", "mistake", "blunder")],
        key=lambda i: ({"brilliant": 0, "blunder": 1, "miss": 2, "great": 3, "mistake": 4}[out_moves[i]["cls"]],
                       -out_moves[i]["drop"]))
    from .tactics import annotate
    return annotate({
        "version": VERSION, "id": game["id"], "depth": depth,
        "fens": [b.fen() for b in boards],
        "start_wp": round(win_pct(evals[0]), 1),
        "moves": out_moves,
        "summary": {"white": side("white"), "black": side("black")},
        "key": key[:12],
        "termination": pgn.headers.get("Termination", ""),
    })


def _explain(cls, san, best_san, best_line, refut, before, after, mv, refut_pv,
             mate_before, mate_after, sgn, sac) -> str:
    better = f" Meglio era {best_san}" + (f" ({best_line})." if best_line else ".") if best_san else ""
    if cls == "book":
        return "Mossa di teoria."
    if cls == "brilliant":
        what = NAME_IT.get(before.piece_type_at(mv.from_square), "materiale")
        return f"Sacrifichi {what}, ed è una mossa fortissima. Brillante!"
    if cls == "great":
        return "L'unica mossa buona: le alternative perdevano gran parte del vantaggio."
    if cls == "best":
        return "La mossa migliore secondo il motore."
    if cls == "excellent":
        return "Ottima mossa, praticamente come quella del motore."
    if cls == "good":
        return f"Buona mossa.{better}"
    parts = []
    if mate_after is not None and sgn * mate_after < 0:
        parts.append(f"Ora l'avversario ha matto in {abs(mate_after)}: {refut}.")
    elif mate_before is not None and sgn * mate_before > 0 and (mate_after is None or sgn * mate_after <= 0):
        parts.append(f"Avevi matto in {abs(mate_before)}!")
    elif refut_pv:
        reply = refut_pv[0]
        victim = after.piece_type_at(reply.to_square) if after.is_capture(reply) else None
        took = before.piece_type_at(mv.to_square) if before.is_capture(mv) else None
        exchange = victim and took and reply.to_square == mv.to_square and VAL[took] >= VAL[victim]
        if victim and VAL[victim] >= 3 and not exchange:
            parts.append(f"Lasci {NAME_IT[victim]} in presa: {refut}.")
        elif refut:
            parts.append(f"L'avversario risponde {refut}.")
    if cls == "miss":
        parts.insert(0, "L'avversario aveva sbagliato, ma non ne hai approfittato.")
    label = {"inaccuracy": "Imprecisione.", "mistake": "Errore.", "blunder": "Grave errore.",
             "miss": ""}[cls]
    return " ".join(p for p in [label, *parts] if p) + better
