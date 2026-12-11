"""Preparation: scout an opponent from their public games, or see how you do
against a rating range (from your own games). No engine needed: it is fast."""

from __future__ import annotations

import io
import time
from collections import Counter, defaultdict
from typing import Dict, List, Optional, Tuple

import chess
import chess.pgn

from . import fetch, store
from .stats import opening_family

LINE_PLIES = 12
_CACHE: Dict[Tuple[str, str], Tuple[float, List[dict]]] = {}
CACHE_SECONDS = 20 * 60
TC_IT = {"bullet": "Bullet", "blitz": "Blitz", "rapid": "Rapid", "daily": "Per corrispondenza", "classical": "Classica"}


# ---------------------------------------------------------------- helpers


def _elo(v) -> Optional[int]:
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def _opp(color: str) -> str:
    return "black" if color == "white" else "white"


def _moves(g: dict) -> Tuple[List[str], List[str]]:
    """First LINE_PLIES moves of a game as (ucis, sans), cached on the dict."""
    if "_ucis" not in g:
        ucis, sans = [], []
        try:
            game = chess.pgn.read_game(io.StringIO(g.get("pgn") or ""))
            board = game.board() if game else chess.Board()
            if game and board.fen() == chess.STARTING_FEN:
                for mv in game.mainline_moves():
                    if len(ucis) >= LINE_PLIES:
                        break
                    sans.append(board.san(mv))
                    ucis.append(mv.uci())
                    board.push(mv)
        except Exception:
            pass
        g["_ucis"], g["_sans"] = ucis, sans
    return g["_ucis"], g["_sans"]


def _score(results: List[str]) -> Optional[int]:
    if not results:
        return None
    pts = sum(1 if r == "win" else 0.5 if r == "draw" else 0 for r in results)
    return round(pts / len(results) * 100)


def _record(results: List[str]) -> dict:
    c = Counter(results)
    return {"games": len(results), "win": c["win"], "draw": c["draw"], "loss": c["loss"], "score": _score(results)}


def _move_table(games: List[dict], ply: int, prefix: List[str] = ()) -> List[dict]:
    """Distribution of the move at index `ply` among games that start with `prefix`."""
    rows: Dict[str, List[str]] = defaultdict(list)
    san_of: Dict[str, str] = {}
    for g in games:
        ucis, sans = _moves(g)
        if len(ucis) > ply and ucis[:len(prefix)] == list(prefix):
            rows[ucis[ply]].append(g["my_result"])
            san_of[ucis[ply]] = sans[ply]
    total = sum(len(v) for v in rows.values())
    out = [{"uci": u, "san": san_of[u], "games": len(r), "share": round(len(r) / total * 100), "score": _score(r)}
           for u, r in rows.items()]
    return sorted(out, key=lambda x: -x["games"])


def _typical_line(games: List[dict], min_games: int = 2) -> dict:
    """Follow the most played move at every step while at least `min_games` games agree."""
    prefix: List[str] = []
    sans: List[str] = []
    pool = games
    while len(prefix) < LINE_PLIES:
        table = _move_table(pool, len(prefix), prefix)
        if not table or table[0]["games"] < min_games:
            break
        prefix.append(table[0]["uci"])
        sans.append(table[0]["san"])
        pool = [g for g in pool if _moves(g)[0][:len(prefix)] == prefix]
    return {"ucis": prefix, "sans": sans, "games": len(pool) if prefix else 0}


def _openings(games: List[dict], limit: int = 8) -> List[dict]:
    by: Dict[str, List[str]] = defaultdict(list)
    for g in games:
        by[opening_family(g.get("opening")) or "Altre aperture"].append(g["my_result"])
    out = [{"opening": k, **_record(v)} for k, v in by.items()]
    return sorted(out, key=lambda x: -x["games"])[:limit]


def nearest_level(elo: Optional[int]) -> str:
    """Training opponent for that rating: Maia-3 (human-like) from 600 to 2600, Stockfish above."""
    from .play import LEVELS, MAIA_ELOS
    if not elo:
        return "maia:1400"
    if elo <= MAIA_ELOS[-1] + 50:
        return f"maia:{min(MAIA_ELOS, key=lambda n: (abs(n - elo), n))}"
    nums = [int(k) for k in LEVELS if k.isdigit()]
    return str(min(nums, key=lambda n: abs(n - elo)))


def level_label(level: str) -> str:
    from .play import LEVELS, engine_name
    lab = LEVELS.get(level, {}).get("label", level)
    return f"{engine_name(level)} {lab}"


def _my_first_moves() -> Dict[str, str]:
    """Your most played first move as White (uci) and your most frequent replies as Black."""
    mine = [g for g in store.load_games().values() if g.get("my_color")]
    whites = Counter(_moves(g)[0][0] for g in mine if g["my_color"] == "white" and _moves(g)[0])
    return {"white_first": whites.most_common(1)[0][0] if whites else None}


# ---------------------------------------------------------------- opponent


def _opponent_games(site: str, user: str) -> List[dict]:
    key = (site, user.lower())
    hit = _CACHE.get(key)
    if hit and time.time() - hit[0] < CACHE_SECONDS:
        return hit[1]
    if site == "lichess":
        games = fetch.lichess_games(user, 120)
    else:
        games = fetch.chesscom_games(user, 3)
    games = [g for g in games if g.get("my_color") and g.get("my_result")]
    _CACHE[key] = (time.time(), games)
    return games


def opponent_report(site: str, user: str, time_class: str = "") -> dict:
    user = (user or "").strip().lstrip("@")
    if not user:
        raise ValueError("scrivi lo username dell'avversario")
    games = _opponent_games(site, user)
    classes = Counter(g.get("time_class") for g in games if g.get("time_class"))
    if time_class:
        games = [g for g in games if g.get("time_class") == time_class]
    if not games:
        return {"user": user, "site": site, "games": 0, "time_classes": [{"id": k, "label": TC_IT.get(k, k), "games": n}
                                                                         for k, n in classes.most_common()]}
    games.sort(key=lambda g: g.get("end_time") or 0, reverse=True)
    name = games[0]["white"] if games[0]["my_color"] == "white" else games[0]["black"]

    ratings = {}
    for g in games:  # newest first: keep the latest rating per time class
        tc = g.get("time_class") or "?"
        if tc not in ratings:
            ratings[tc] = _elo(g["white_elo"] if g["my_color"] == "white" else g["black_elo"])
    rating = ratings.get(time_class) if time_class else max((r for r in ratings.values() if r), default=None)

    sides = {}
    for color in ("white", "black"):
        gs = [g for g in games if g["my_color"] == color]
        side = {"record": _record([g["my_result"] for g in gs]), "openings": _openings(gs),
                "line": _typical_line(gs, max(2, round(len(gs) * 0.12)))}
        if color == "white":
            side["first"] = _move_table(gs, 0)
        else:
            side["replies"] = [{"vs": row["san"], "uci": row["uci"], "games": row["games"],
                                "moves": _move_table(gs, 1, [row["uci"]])[:4]}
                               for row in _move_table(gs, 0)[:3]]
        sides[color] = side

    # where they struggle
    weak = []
    for color in ("white", "black"):
        for o in sides[color]["openings"]:
            if o["games"] >= 3 and o["score"] is not None and o["score"] <= 40:
                weak.append(f"Con il {'bianco' if color == 'white' else 'nero'} nella {o['opening']} fa solo "
                            f"il {o['score']}% ({o['games']} partite).")
    sw, sb = sides["white"]["record"]["score"], sides["black"]["record"]["score"]
    if sw is not None and sb is not None and abs(sw - sb) >= 15:
        worse = "nero" if sb < sw else "bianco"
        weak.append(f"Rende molto meno con il {worse} ({min(sw, sb)}% contro {max(sw, sb)}%).")
    short = [g for g in games if len(_moves(g)[0]) < 12 and g["my_result"] == "loss"]
    if len(short) >= 3:
        weak.append(f"Ha perso {len(short)} partite entro le prime 6 mosse: attenzione alle trappole d'apertura.")

    # head to head, from your own games
    cfg = store.load_config()
    me = {n.lower() for n in (cfg.get("chesscom"), cfg.get("lichess")) if n}
    flip = {"win": "loss", "loss": "win", "draw": "draw"}
    seen, h2h_res = set(), []
    for g in games:  # their games against you
        other = (g["black"] if g["my_color"] == "white" else g["white"]).lower()
        if other in me:
            seen.add(g["id"])
            h2h_res.append(flip[g["my_result"]])
    for g in store.load_games().values():  # your own games against them
        if g.get("my_result") and g["id"] not in seen and user.lower() in ((g.get("white") or "").lower(), (g.get("black") or "").lower()):
            h2h_res.append(g["my_result"])
    h2h = _record(h2h_res) if h2h_res else None

    return {
        "user": name, "site": site, "games": len(games), "time_class": time_class,
        "time_classes": [{"id": k, "label": TC_IT.get(k, k), "games": n} for k, n in classes.most_common()],
        "rating": rating, "ratings": [{"tc": k, "label": TC_IT.get(k, k), "rating": v} for k, v in ratings.items()],
        "record": _record([g["my_result"] for g in games]),
        "white": sides["white"], "black": sides["black"], "weak": weak,
        "h2h": h2h, "level": nearest_level(rating), "level_label": level_label(nearest_level(rating)), "you": _my_first_moves(),
        "since": min(g.get("end_time") or 0 for g in games),
    }


# ---------------------------------------------------------------- simulated opponent

BOOK_PLIES = 24


def position_key(board: chess.Board) -> str:
    """Position without move counters, so transpositions meet (same as the page computes)."""
    return " ".join(board.fen().split()[:4])


def repertoire(games: List[dict]) -> Dict[str, Dict[str, Dict[str, int]]]:
    """For each colour the opponent played: position -> {move: times they played it}."""
    book: Dict[str, Dict[str, Dict[str, int]]] = {"white": {}, "black": {}}
    for g in games:
        me = g.get("my_color")
        if me not in book:
            continue
        try:
            game = chess.pgn.read_game(io.StringIO(g.get("pgn") or ""))
        except Exception:
            continue
        if not game:
            continue
        board = game.board()
        if board.fen() != chess.STARTING_FEN:
            continue
        for i, mv in enumerate(game.mainline_moves()):
            if i >= BOOK_PLIES:
                break
            if (board.turn == chess.WHITE) == (me == "white"):
                slot = book[me].setdefault(position_key(board), {})
                slot[mv.uci()] = slot.get(mv.uci(), 0) + 1
            board.push(mv)
    return book


def opponent_book(site: str, user: str) -> dict:
    user = (user or "").strip().lstrip("@")
    games = _opponent_games(site, user)
    if not games:
        raise ValueError(f"nessuna partita recente di {user}")
    games = sorted(games, key=lambda g: g.get("end_time") or 0, reverse=True)
    name = games[0]["white"] if games[0]["my_color"] == "white" else games[0]["black"]
    ratings = [r for r in (_elo(g["white_elo"] if g["my_color"] == "white" else g["black_elo"]) for g in games[:20]) if r]
    rating = round(sum(ratings) / len(ratings)) if ratings else None
    book = repertoire(games)
    return {"user": name, "site": site, "rating": rating, "level": nearest_level(rating), "games": len(games),
            "positions": {c: len(v) for c, v in book.items()}, "book": book}


# ---------------------------------------------------------------- rating range


def _opp_elo(g: dict) -> Optional[int]:
    return _elo(g["black_elo"] if g["my_color"] == "white" else g["white_elo"])


def level_report(lo: Optional[int] = None, hi: Optional[int] = None, site: str = "", time_class: str = "") -> dict:
    from .tactics import summarize

    cfg = store.load_config()
    games = [g for g in store.load_games().values()
             if g.get("my_color") and g.get("my_result") and store_belongs(g, cfg)
             and g.get("site") != "stockfish" and _opp_elo(g)]
    if site:
        games = [g for g in games if g.get("site") == site]
    if time_class:
        games = [g for g in games if g.get("time_class") == time_class]

    analyses = {a["id"]: a for a in store.all_analyses()}

    def acc(g):
        a = analyses.get(g["id"])
        return a["summary"][g["my_color"]]["accuracy"] if a else None

    bands: Dict[int, List[dict]] = defaultdict(list)
    for g in games:
        bands[_opp_elo(g) // 100 * 100].append(g)
    overview = []
    for b in sorted(bands):
        gs = bands[b]
        accs = [x for x in (acc(g) for g in gs) if x is not None]
        overview.append({"lo": b, "hi": b + 100, **_record([g["my_result"] for g in gs]),
                         "acc": round(sum(accs) / len(accs), 1) if accs else None})

    out = {"overview": overview, "total": len(games),
           "sites": sorted({g.get("site") for g in store.load_games().values() if g.get("site") in ("chess.com", "lichess")})}
    if lo is None or hi is None:
        return out

    sel = [g for g in games if lo <= _opp_elo(g) < hi]
    out["range"] = {"lo": lo, "hi": hi}
    out["record"] = _record([g["my_result"] for g in sel])
    out["level"] = nearest_level((lo + hi) // 2)
    out["level_label"] = level_label(out["level"])
    if not sel:
        return out
    accs = [x for x in (acc(g) for g in sel) if x is not None]
    out["acc"] = round(sum(accs) / len(accs), 1) if accs else None
    sel_an = [analyses[g["id"]] for g in sel if g["id"] in analyses]
    if sel_an:
        per = defaultdict(int)
        for a in sel_an:
            me = a["game"]["my_color"]
            for k in ("blunder", "mistake", "miss"):
                per[k] += a["summary"][me]["counts"].get(k, 0)
        out["errors"] = {k: round(v / len(sel_an), 1) for k, v in per.items()}
        out["analysed"] = len(sel_an)
        tac = summarize(sel_an)
        out["tactics"] = [r for r in tac.get("rows", []) if r["missed"] or r["allowed"]][:4]

    sides = {}
    for color in ("white", "black"):
        gs = [g for g in sel if g["my_color"] == color]
        sides[color] = {"record": _record([g["my_result"] for g in gs]), "openings": _openings(gs, 6)}
    # what players at this level answer: as White to your first move, as Black their first move
    w = [g for g in sel if g["my_color"] == "white"]
    b = [g for g in sel if g["my_color"] == "black"]
    first = _move_table(w, 0)
    if first:
        mine = first[0]
        sides["white"]["vs"] = {"your": mine["san"], "uci": mine["uci"], "replies": _move_table(w, 1, [mine["uci"]])[:5]}
    sides["black"]["first"] = _move_table(b, 0)[:5]
    out["white"], out["black"] = sides["white"], sides["black"]

    tips = []
    s = out["record"]["score"]
    if s is not None:
        tips.append(f"Contro {lo}–{hi} fai il {s}% su {len(sel)} partite.")
    for color in ("white", "black"):
        ops = [o for o in sides[color]["openings"] if o["games"] >= 2]
        if ops:
            worst = min(ops, key=lambda o: o["score"])
            if worst["score"] is not None and worst["score"] < 50:
                tips.append(f"Con il {'bianco' if color == 'white' else 'nero'} soffri nella {worst['opening']} "
                            f"({worst['score']}% in {worst['games']} partite).")
    if out.get("tactics"):
        t = max(out["tactics"], key=lambda r: r["missed"])
        if t["missed"]:
            tips.append(f"A questo livello ti sfugge soprattutto: {t['label'].lower()}.")
    out["tips"] = tips
    return out


def store_belongs(g: dict, cfg: dict) -> bool:
    """Downloaded games count only for the current usernames (others may be left from an old account)."""
    site = g.get("site")
    if site == "chess.com":
        me = (cfg.get("chesscom") or "").lower()
    elif site == "lichess":
        me = (cfg.get("lichess") or "").lower()
    else:
        return True
    return bool(me) and me in ((g.get("white") or "").lower(), (g.get("black") or "").lower())
