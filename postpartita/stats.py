"""Statistics across all analysed games: where, when and how you go wrong."""

from __future__ import annotations

import re
from collections import Counter, defaultdict
from typing import Dict, List

ERR = ("mistake", "blunder", "miss")
PHASE_IT = {"opening": "apertura", "middlegame": "mediogioco", "endgame": "finale"}
PIECE_IT = {"pedone": "il pedone", "cavallo": "il cavallo", "alfiere": "l'alfiere",
            "torre": "la torre", "donna": "la donna", "re": "il re"}
COLOR_IT = {"white": "Bianco", "black": "Nero"}


def opening_family(name: str) -> str:
    if not name:
        return "Sconosciuta"
    name = name.split(":")[0].strip()
    m = re.match(r"^(.*?\b(Defense|Defence|Game|Opening|Attack|Gambit|System|Countergambit))\b", name)
    return m.group(1) if m else " ".join(name.split()[:3])


def _avg(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 1) if xs else None


def _rate(n, d):
    return round(100 * n / d, 1) if d else None


def _score(results):
    if not results:
        return None
    pts = sum(1 if r == "win" else 0.5 if r == "draw" else 0 for r in results)
    return round(100 * pts / len(results))


def compute(analyses: List[dict]) -> dict:
    games = [a for a in analyses if a.get("game", {}).get("my_color")]
    games.sort(key=lambda a: a["game"].get("end_time") or 0)
    if not games:
        return {"games": 0}

    my_moves, trend = [], []
    by_open: Dict[tuple, list] = defaultdict(list)
    by_tc: Dict[str, list] = defaultdict(list)
    by_color: Dict[str, list] = defaultdict(list)
    results = []
    for a in games:
        g = a["game"]
        c = g["my_color"]
        opp = "black" if c == "white" else "white"
        acc = a["summary"][c]["accuracy"]
        mine = [m for m in a["moves"] if m["color"] == c]
        for m in mine:
            m = dict(m)
            m["_gid"] = g["id"]
            my_moves.append(m)
        res = g.get("my_result")
        results.append(res)
        row = {"acc": acc, "opp_acc": a["summary"][opp]["accuracy"], "res": res,
               "blunders": sum(1 for m in mine if m["cls"] == "blunder"),
               "errors": sum(1 for m in mine if m["cls"] in ERR),
               "misses": sum(1 for m in mine if m["cls"] == "miss")}
        trend.append({"id": g["id"], "t": g.get("end_time"), "acc": acc, "res": res,
                      "label": f"{g.get('white')} – {g.get('black')}",
                      "opening": g.get("opening"), "site": g.get("site")})
        by_open[(opening_family(g.get("opening")), c)].append(row)
        by_tc[g.get("time_class") or "?"].append(row)
        by_color[c].append(row)

    all_rows = [r for rows in by_color.values() for r in rows]
    overall_acc = _avg(r["acc"] for r in all_rows)

    def group(rows):
        return {"games": len(rows), "score": _score([r["res"] for r in rows]),
                "acc": _avg(r["acc"] for r in rows),
                "blunders_per_game": round(sum(r["blunders"] for r in rows) / len(rows), 2)}

    openings = sorted(
        ({"opening": k[0], "color": k[1], **group(v)} for k, v in by_open.items()),
        key=lambda x: (-x["games"], x["acc"] or 0))
    time_classes = sorted(({"time_class": k, **group(v)} for k, v in by_tc.items()),
                          key=lambda x: -x["games"])
    colors = {k: group(v) for k, v in by_color.items()}

    rated = [m for m in my_moves if m["cls"] != "book"]
    phases = []
    for p in ("opening", "middlegame", "endgame"):
        ms = [m for m in rated if m["phase"] == p]
        phases.append({"phase": p, "moves": len(ms), "acc": _avg(m["acc"] for m in ms),
                       "errors_per_100": _rate(sum(1 for m in ms if m["cls"] in ERR), len(ms)),
                       "blunders_per_100": _rate(sum(1 for m in ms if m["cls"] == "blunder"), len(ms))})

    with_clock = [m for m in rated if m.get("spent") is not None]
    press = [m for m in with_clock if m["pressure"]]
    calm = [m for m in with_clock if not m["pressure"]]
    pressure = {
        "moves_pressure": len(press), "moves_calm": len(calm),
        "acc_pressure": _avg(m["acc"] for m in press), "acc_calm": _avg(m["acc"] for m in calm),
        "err_pressure": _rate(sum(1 for m in press if m["cls"] in ERR), len(press)),
        "err_calm": _rate(sum(1 for m in calm if m["cls"] in ERR), len(calm)),
    }
    fast = [m for m in with_clock if m["spent"] < 3]
    err_clock = [m for m in with_clock if m["cls"] in ERR]
    speed = {
        "share_fast_moves": _rate(len(fast), len(with_clock)),
        "share_fast_errors": _rate(sum(1 for m in err_clock if m["spent"] < 3), len(err_clock)),
        "errors_with_clock": len(err_clock),
        "avg_time_errors": _avg(m["spent"] for m in err_clock),
        "avg_time_all": _avg(m["spent"] for m in with_clock),
    }

    buckets = [(1, 10), (11, 20), (21, 30), (31, 40), (41, 999)]
    errors = [m for m in rated if m["cls"] in ERR]
    hist = []
    for lo, hi in buckets:
        ms = [m for m in rated if lo <= (m["ply"] + 1) // 2 <= hi]
        e = [m for m in ms if m["cls"] in ERR]
        hist.append({"range": f"{lo}–{hi}" if hi < 999 else f"{lo}+", "lo": lo, "hi": hi,
                     "errors": len(e), "moves": len(ms), "rate": _rate(len(e), len(ms)),
                     "share": _rate(len(e), len(errors))})

    pieces = Counter(m["piece"] for m in errors)
    piece_rows = [{"piece": p, "errors": n, "share": _rate(n, len(errors)),
                   "rate": _rate(n, sum(1 for m in rated if m["piece"] == p))}
                  for p, n in pieces.most_common()]

    wins = [r["acc"] for r in all_rows if r["res"] == "win"]
    losses = [r["acc"] for r in all_rows if r["res"] == "loss"]

    out = {
        "games": len(games),
        "record": {"win": results.count("win"), "draw": results.count("draw"), "loss": results.count("loss")},
        "score": _score(results),
        "acc": overall_acc, "opp_acc": _avg(r["opp_acc"] for r in all_rows),
        "blunders_per_game": round(sum(r["blunders"] for r in all_rows) / len(all_rows), 2),
        "misses_per_game": round(sum(r["misses"] for r in all_rows) / len(all_rows), 2),
        "acc_wins": _avg(wins), "acc_losses": _avg(losses),
        "trend": trend, "openings": openings, "time_classes": time_classes, "colors": colors,
        "phases": phases, "pressure": pressure, "speed": speed, "move_hist": hist,
        "pieces": piece_rows, "total_moves": len(rated), "total_errors": len(errors),
    }
    from .tactics import summarize
    out["tactics"] = summarize(games)
    out["insights"] = insights(out)
    return out


def _fmt(x):
    return f"{x:.1f}".replace(".", ",") if isinstance(x, float) else str(x)


def insights(s: dict) -> List[str]:
    tips = []
    p = s["pressure"]
    if p["moves_pressure"] >= 15 and p["err_pressure"] and p["err_calm"]:
        ratio = p["err_pressure"] / max(p["err_calm"], 0.1)
        if ratio >= 1.5:
            tips.append(f"Con poco tempo sul cronometro fai {_fmt(round(ratio, 1))} volte più errori "
                        f"({_fmt(p['err_pressure'])} ogni 100 mosse contro {_fmt(p['err_calm'])}). "
                        f"Gestisci meglio il tempo nella prima parte della partita.")

    sp = s["speed"]
    if sp["errors_with_clock"] >= 6 and sp["share_fast_errors"] and sp["share_fast_moves"] is not None \
            and sp["share_fast_errors"] >= sp["share_fast_moves"] + 15:
        tips.append(f"Il {round(sp['share_fast_errors'])}% dei tuoi errori lo giochi in meno di 3 secondi, "
                    f"anche se solo il {round(sp['share_fast_moves'])}% delle tue mosse è così veloce. "
                    f"Prima di muovere, controlla cosa minaccia l'avversario.")

    ops = [o for o in s["openings"] if o["games"] >= 3 and o["acc"] is not None]
    if ops and s["acc"]:
        worst = min(ops, key=lambda o: o["acc"])
        if worst["acc"] <= s["acc"] - 4:
            tips.append(f"Con il {COLOR_IT[worst['color']]} nella {worst['opening']} hai accuratezza "
                        f"{_fmt(worst['acc'])} (media {_fmt(s['acc'])}) e fai {_fmt(worst['score'])}% "
                        f"dei punti: è la tua apertura più debole, vale la pena studiarla.")
        best = max(ops, key=lambda o: (o["score"] or 0, o["acc"]))
        if best is not worst and (best["score"] or 0) >= 60:
            tips.append(f"La tua arma migliore: {best['opening']} con il {COLOR_IT[best['color']]}, "
                        f"{best['score']}% dei punti in {best['games']} partite.")

    ph = [x for x in s["phases"] if x["moves"] >= 20 and x["errors_per_100"] is not None]
    if len(ph) >= 2:
        worst = max(ph, key=lambda x: x["errors_per_100"])
        others = [x for x in ph if x is not worst]
        rest = sum(x["errors_per_100"] * x["moves"] for x in others) / max(1, sum(x["moves"] for x in others))
        if worst["errors_per_100"] >= rest * 1.3 and worst["errors_per_100"] >= 3:
            tips.append(f"La fase in cui sbagli di più è il {PHASE_IT[worst['phase']]}: "
                        f"{_fmt(worst['errors_per_100'])} errori ogni 100 mosse, contro "
                        f"{_fmt(round(rest, 1))} nel resto della partita.")

    if s["total_errors"] >= 8:
        top = max(s["move_hist"], key=lambda h: h["share"] or 0)
        if (top["share"] or 0) >= 35:
            rng = f"tra la mossa {top['lo']} e la {top['hi']}" if top["hi"] < 999 else f"dopo la mossa {top['lo']}"
            tips.append(f"Il {round(top['share'])}% dei tuoi errori arriva {rng}.")

    if s["pieces"] and s["total_errors"] >= 8 and (s["pieces"][0]["share"] or 0) >= 30:
        pc = s["pieces"][0]
        tips.append(f"Il pezzo con cui sbagli più spesso è {PIECE_IT[pc['piece']]} "
                    f"({round(pc['share'])}% degli errori).")

    cols = s["colors"]
    if "white" in cols and "black" in cols and cols["white"]["games"] >= 3 and cols["black"]["games"] >= 3:
        w, b = cols["white"]["acc"] or 0, cols["black"]["acc"] or 0
        if abs(w - b) >= 4:
            good, bad = ("Bianco", "Nero") if w > b else ("Nero", "Bianco")
            tips.append(f"Giochi meglio con il {good} (accuratezza {_fmt(max(w, b))} contro "
                        f"{_fmt(min(w, b))} con il {bad}).")

    if s["games"] >= 5 and s["misses_per_game"] >= 0.5:
        tips.append(f"Ti sfuggono gli errori dell'avversario: in media {_fmt(s['misses_per_game'])} "
                    f"occasioni mancate a partita. Gli esercizi di tattica aiutano proprio qui.")

    tac = s.get("tactics") or {}
    rows = tac.get("rows", [])
    missed = max(rows, key=lambda r: r["missed"], default=None)
    if missed and missed["missed"] >= 3:
        tips.append(f"La tattica che ti sfugge più spesso: {missed['label'].lower()} "
                    f"({missed['missed']} volte). Allenala nella sezione Puzzle.")
    allowed = max(rows, key=lambda r: r["allowed"], default=None)
    if allowed and allowed["allowed"] >= 3 and allowed is not missed:
        tips.append(f"Il tema che concedi più spesso all'avversario: {allowed['label'].lower()} "
                    f"({allowed['allowed']} volte, punito {allowed['punished']}).")

    if not tips and s["games"] < 5:
        tips.append("Analizza almeno 10 partite per avere statistiche affidabili.")
    return tips
