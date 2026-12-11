"""Recognise the tactical theme behind errors, missed chances and good moves.

Works on analyses that are already saved: the opponent's best reply to one
of your moves is simply the engine's best move in the next position, so no
new Stockfish run is needed.

For every move it may add:
  tactic -> your move allows this tactic to the opponent ("subita")
  missed -> the best move was this tactic and you did not play it ("sfuggita")
  found  -> you played this tactic after an opponent's error ("trovata")
"""

from __future__ import annotations

from typing import Dict, List, Optional

import chess

TACTICS_VERSION = 1

P, N, B, R, Q, K = chess.PAWN, chess.KNIGHT, chess.BISHOP, chess.ROOK, chess.QUEEN, chess.KING
VAL = {P: 1, N: 3, B: 3, R: 5, Q: 9, K: 100}
NAME = {P: "pedone", N: "cavallo", B: "alfiere", R: "torre", Q: "donna", K: "re"}
ART = {P: "il pedone", N: "il cavallo", B: "l'alfiere", R: "la torre", Q: "la donna", K: "il re"}
TO_ART = {P: "al pedone", N: "al cavallo", B: "all'alfiere", R: "alla torre", Q: "alla donna", K: "al re"}

SU = {"pedone": "sul pedone", "cavallo": "sul cavallo", "alfiere": "sull'alfiere", "torre": "sulla torre",
      "donna": "sulla donna", "re": "sul re"}
ARTN = {"pedone": "il pedone", "cavallo": "il cavallo", "alfiere": "l'alfiere", "torre": "la torre",
        "donna": "la donna", "re": "il re"}
AN = {"pedone": "al pedone", "cavallo": "al cavallo", "alfiere": "all'alfiere", "torre": "alla torre",
      "donna": "alla donna", "re": "al re"}

THEMES = {
    "matto_traversa": "Matto sulla traversa",
    "matto": "Matto",
    "scacco_doppio": "Scacco doppio",
    "scoperta": "Attacco di scoperta",
    "forchetta": "Forchetta",
    "inchiodatura": "Inchiodatura",
    "infilata": "Infilata",
    "eliminazione": "Eliminazione del difensore",
    "presa": "Pezzo in presa",
    "promozione": "Promozione",
}
ORDER = list(THEMES)

DIAG = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
ORTH = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def _ray_pieces(board: chess.Board, sq: int, df: int, dr: int, limit: int = 2):
    """First `limit` occupied squares from sq (excluded) in direction (df, dr)."""
    out = []
    f, r = chess.square_file(sq) + df, chess.square_rank(sq) + dr
    while 0 <= f < 8 and 0 <= r < 8 and len(out) < limit:
        s = chess.square(f, r)
        if board.piece_at(s):
            out.append(s)
        f, r = f + df, r + dr
    return out


def _min_attacker(board: chess.Board, color: bool, sq: int) -> Optional[int]:
    vals = [VAL[board.piece_type_at(s)] for s in board.attackers(color, sq)]
    return min(vals) if vals else None


def detect(board: chess.Board, move: chess.Move, mate_in: Optional[int] = None) -> Optional[dict]:
    """Theme of `move` for the side to move in `board`, or None."""
    if move is None or move not in board.legal_moves:
        return None
    a, d = board.turn, not board.turn
    moved = board.piece_at(move.from_square)
    pt = move.promotion or moved.piece_type
    san = board.san(move)
    to = move.to_square
    captured = None
    if board.is_en_passant(move):
        captured = P
    elif board.is_capture(move):
        captured = board.piece_type_at(to)
    after = board.copy(stack=False)
    after.push(move)

    def res(theme, **kw):
        return {"theme": theme, "san": san, "piece": NAME[pt], **kw}

    # --- mates
    if after.is_checkmate():
        k = after.king(d)
        if (chess.square_rank(k) in (0, 7) and pt in (R, Q)
                and chess.square_rank(to) == chess.square_rank(k)):
            return res("matto_traversa")
        return res("matto", mate_in=1)
    if mate_in is not None and 0 < mate_in <= 5:
        return res("matto", mate_in=mate_in)

    checkers = after.checkers()
    if len(checkers) >= 2:
        return res("scacco_doppio")

    # is the moving piece safe where it lands?
    att = _min_attacker(after, d, to)
    safe = att is None or (att >= VAL[pt]) or (len(checkers) > 0 and to in checkers and att is None)

    # --- discovered check / attack (a piece other than the mover)
    disc = [s for s in checkers if s != to]
    if disc:
        return res("scoperta", by=NAME[after.piece_type_at(disc[0])], check=True)

    # --- hanging piece won
    if captured is not None and VAL[captured] >= 3:
        defenders = board.attackers(d, to)
        if not defenders or VAL[captured] > VAL[moved.piece_type]:
            # was it also defending something else? -> removal of the defender
            for t in board.attacks(to):
                p = board.piece_at(t)
                if (p and p.color == d and t != to and VAL[p.piece_type] >= 3 and p.piece_type != K
                        and after.is_attacked_by(a, t) and not after.attackers(d, t)
                        and to in board.attackers(d, t)):
                    return res("eliminazione", target=NAME[p.piece_type], captured=NAME[captured])
            return res("presa", captured=NAME[captured], undefended=not defenders)

    # --- fork / double attack
    targets = []
    for s in after.attacks(to):
        p = after.piece_at(s)
        if p and p.color == d and (p.piece_type == K or (VAL[p.piece_type] >= 3 and (
                VAL[p.piece_type] > VAL[pt] or not after.attackers(d, s)))):
            targets.append(p.piece_type)
    if len(targets) >= 2 and (safe or K in targets and att is None):
        targets.sort(key=lambda t: -VAL[t])
        return res("forchetta", targets=[NAME[t] for t in targets[:2]])

    # --- pin / skewer by a slider
    if pt in (B, R, Q):
        dirs = (DIAG if pt == B else ORTH if pt == R else DIAG + ORTH)
        for df, dr in dirs:
            seq = _ray_pieces(after, to, df, dr)
            if len(seq) < 2:
                continue
            p1, p2 = after.piece_at(seq[0]), after.piece_at(seq[1])
            if p1.color != d or p2.color != d:
                continue
            v1, v2 = VAL[p1.piece_type], VAL[p2.piece_type]
            if v1 >= 3 and v2 > v1 and v2 >= 5 and v1 < VAL[pt] + (100 if p2.piece_type == K else 0):
                return res("inchiodatura", pinned=NAME[p1.piece_type], to=NAME[p2.piece_type])
            if p1.piece_type in (K, Q) and v1 > v2 and v2 >= 3 and safe:
                return res("infilata", front=NAME[p1.piece_type], back=NAME[p2.piece_type])

    # --- discovered attack without check
    for s in after.pieces(B, a) | after.pieces(R, a) | after.pieces(Q, a):
        if s == to:
            continue
        new = after.attacks(s) & ~board.attacks(s)
        for t in new:
            p = after.piece_at(t)
            if p and p.color == d and VAL[p.piece_type] >= 3 and p.piece_type != K and (
                    VAL[p.piece_type] > VAL[after.piece_type_at(s)] or not after.attackers(d, t)):
                return res("scoperta", by=NAME[after.piece_type_at(s)], target=NAME[p.piece_type], check=False)

    if move.promotion:
        return res("promozione")
    return None


def _np(t: dict) -> str:
    """Italian noun phrase for a detected tactic."""
    th = t["theme"]
    if th == "forchetta":
        kind = {"cavallo": "una forchetta di cavallo", "pedone": "una forchetta di pedone"}.get(
            t["piece"], f"un attacco doppio di {t['piece']}")
        return f"{kind} {SU[t['targets'][0]]} e {SU[t['targets'][1]]}"
    if th == "inchiodatura":
        g = "a" if t["pinned"] in ("torre", "donna") else "o"
        return f"un'inchiodatura ({ARTN[t['pinned']]} resta inchiodat{g} {AN[t['to']]})"
    if th == "infilata":
        return f"un'infilata {SU[t['front']]} e {SU[t['back']]}"
    if th == "scoperta":
        return "uno scacco di scoperta" if t.get("check") else f"un attacco di scoperta {SU.get(t.get('target'), '')}".strip()
    if th == "presa":
        return f"la cattura di {t['captured']}" + (" lasciato senza difesa" if t.get("undefended") else "")
    if th == "eliminazione":
        return f"l'eliminazione del difensore (cade {ARTN[t['captured']]}, poi resta indifeso {ARTN[t['target']]})"
    if th == "matto":
        return f"un matto in {t['mate_in']}" if t.get("mate_in", 1) > 1 else "lo scacco matto"
    if th == "matto_traversa":
        return "il matto sulla traversa"
    if th == "scacco_doppio":
        return "uno scacco doppio"
    if th == "promozione":
        return "la promozione"
    return THEMES[th].lower()


def phrase(t: dict, kind: str) -> dict:
    np = _np(t)
    if t["theme"] == "presa":
        piece = ARTN[t["captured"]]
        free = " senza difesa" if t.get("undefended") else ""
        pron = "la" if t["captured"] in ("torre", "donna") else "lo"
        text = {"subita": f"Lasci {piece}{free}: l'avversario {pron} prende con {t['san']}.",
                "sfuggita": f"Potevi prendere {piece}{free} con {t['san']}.",
                "trovata": f"Hai preso {piece}{free} con {t['san']}."}[kind]
    elif kind == "subita":
        text = f"Permetti {np}: {t['san']}."
    elif kind == "sfuggita":
        fem = np.startswith(("una ", "un'", "la ", "l'eliminazione"))
        text = f"Ti è sfuggit{'a' if fem else 'o'} {np}: {t['san']}."
    else:
        text = f"Hai trovato {np}: {t['san']}."
    return {"theme": t["theme"], "label": THEMES[t["theme"]], "move": t["san"], "text": text}


def _mate_for(mate_white: Optional[int], color: str) -> Optional[int]:
    if mate_white is None:
        return None
    m = mate_white if color == "white" else -mate_white
    return m if m > 0 else None


def annotate(a: dict) -> dict:
    moves: List[dict] = a.get("moves", [])
    fens: List[str] = a.get("fens", [])
    n = len(moves)
    for i, m in enumerate(moves):
        for k in ("tactic", "missed", "found"):
            m.pop(k, None)
        other = "black" if m["color"] == "white" else "white"
        try:
            # your move allows a tactic: the opponent's best reply
            if m["cls"] in ("mistake", "blunder", "miss") and i + 1 < n and moves[i + 1].get("best_uci"):
                r = chess.Move.from_uci(moves[i + 1]["best_uci"])
                t = detect(chess.Board(fens[i + 1]), r, _mate_for(m.get("mate"), other))
                if t:
                    m["tactic"] = phrase(t, "subita")
                    m["tactic"]["punished"] = moves[i + 1]["uci"] == r.uci()
            mate_before = _mate_for(moves[i - 1].get("mate"), m["color"]) if i > 0 else None
            # the best move was a tactic and you missed it
            if m["cls"] in ("miss", "mistake", "blunder") and m.get("best_uci") and m["best_uci"] != m["uci"]:
                t = detect(chess.Board(fens[i]), chess.Move.from_uci(m["best_uci"]), mate_before)
                if t:
                    m["missed"] = phrase(t, "sfuggita")
            # you punished an error with a tactic
            if (m["cls"] in ("brilliant", "great", "best", "excellent") and i > 0
                    and moves[i - 1]["cls"] in ("mistake", "blunder", "miss")):
                t = detect(chess.Board(fens[i]), chess.Move.from_uci(m["uci"]), mate_before)
                if t:
                    m["found"] = phrase(t, "trovata")
        except (ValueError, IndexError, AttributeError):
            continue
    a["tactics_v"] = TACTICS_VERSION
    return a


def needs_update(a: Optional[dict]) -> bool:
    return bool(a) and a.get("tactics_v") != TACTICS_VERSION


def summarize(analyses: List[dict]) -> dict:
    """Per-theme counts for the user's moves across games."""
    rows: Dict[str, Dict[str, int]] = {th: {"allowed": 0, "punished": 0, "missed": 0, "found": 0} for th in ORDER}
    for a in analyses:
        me = a.get("game", {}).get("my_color")
        if not me:
            continue
        for m in a["moves"]:
            if m["color"] != me:
                continue
            if m.get("tactic"):
                rows[m["tactic"]["theme"]]["allowed"] += 1
                rows[m["tactic"]["theme"]]["punished"] += int(bool(m["tactic"].get("punished")))
            if m.get("missed"):
                rows[m["missed"]["theme"]]["missed"] += 1
            if m.get("found"):
                rows[m["found"]["theme"]]["found"] += 1
    out = []
    for th in ORDER:
        r = rows[th]
        if not any(r.values()):
            continue
        seen = r["found"] + r["missed"]
        out.append({"theme": th, "label": THEMES[th], **r,
                    "found_rate": round(100 * r["found"] / seen) if seen else None})
    return {"rows": out,
            "allowed": sum(r["allowed"] for r in out), "missed": sum(r["missed"] for r in out),
            "found": sum(r["found"] for r in out)}
