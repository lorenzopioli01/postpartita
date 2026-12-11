"""Puzzles built from your own games: every position where you made a real
error (or missed the opponent's error) becomes "find the best move"."""

from __future__ import annotations

from typing import List

from . import store

KINDS = ("mistake", "blunder", "miss")


def build(analyses: List[dict]) -> List[dict]:
    prog = store.load_puzzle_progress()
    out = []
    for a in analyses:
        g = a.get("game", {})
        me = g.get("my_color")
        if not me:
            continue
        opp = g.get("black") if me == "white" else g.get("white")
        for i, m in enumerate(a["moves"]):
            if (m["color"] != me or m["cls"] not in KINDS or not m.get("best_uci")
                    or m["best_uci"] == m["uci"] or m.get("drop", 0) < 10):
                continue
            pid = f"{g['id']}:{m['ply']}"
            theme = (m.get("missed") or {}).get("label")
            out.append({
                "id": pid, "fen": a["fens"][i], "side": me,
                "best_uci": m["best_uci"], "best_san": m.get("best_san"),
                "played_san": m["san"], "uci_played": m["uci"], "played_cls": m["cls"], "drop": m.get("drop"),
                "theme": theme, "game_id": g["id"], "ply": m["ply"],
                "label": f"{g.get('white')} – {g.get('black')}", "opponent": opp,
                "date": g.get("end_time"), "opening": g.get("opening"),
                "progress": prog.get(pid),
            })
    out.sort(key=lambda p: (bool(p["progress"] and p["progress"].get("solved")), -(p["date"] or 0), p["ply"]))
    return out
