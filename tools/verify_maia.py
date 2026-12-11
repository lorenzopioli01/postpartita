"""Checks that the Maia-3 model shipped with PostPartita behaves like the official one.

Plays the same positions at several ratings through:
  - the official Maia-3 engine (github.com/CSSLab/maia3, PyTorch checkpoint UofTCSSLab/Maia3-5M);
  - the ONNX model in postpartita/maia, run by maia3-js (tools/maia_js_predict.mjs).
Both use no move history and temperature 0 (always the most probable move).
Fails if they choose a different move too often. Used by .github/workflows/verify-maia.yml.
"""

import json
import os
import random
import subprocess
import sys

import chess
import chess.engine

ELOS = [800, 1400, 2000, 2600]
N_POSITIONS = 60
MIN_AGREEMENT = 0.97


def positions(seed: int = 7):
    rnd = random.Random(seed)
    out = [chess.Board()]
    while len(out) < N_POSITIONS:
        b = chess.Board()
        for _ in range(rnd.randint(4, 40)):
            moves = list(b.legal_moves)
            if not moves:
                break
            b.push(rnd.choice(moves))
        if not b.is_game_over():
            out.append(b)
    return out


def official(boards, cmd):
    eng = chess.engine.SimpleEngine.popen_uci(cmd)
    eng.configure({"Temperature": "0"})
    res = []
    for elo in ELOS:
        eng.configure({"Elo": elo})
        for b in boards:
            res.append(eng.play(chess.Board(b.fen()), chess.engine.Limit(time=5)).move.uci())
    eng.quit()
    return res


def shipped(boards, node_dir, model):
    items = [{"fen": b.fen(), "elo": elo} for elo in ELOS for b in boards]
    r = subprocess.run(["node", "maia_js_predict.mjs", os.path.abspath(model)], input=json.dumps(items),
                       text=True, capture_output=True, cwd=node_dir)
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-4000:], sep="\n", file=sys.stderr)
        raise SystemExit(f"maia3-js failed (exit code {r.returncode})")
    return [x["best"] for x in json.loads(r.stdout)], items


def main():
    node_dir, model = sys.argv[1], sys.argv[2]
    official_cmd = sys.argv[3:] or [sys.executable, "-m", "maia3.uci", "--model", "maia3-5m", "--device", "cpu"]
    boards = positions()
    a = official(boards, official_cmd)
    b, items = shipped(boards, node_dir, model)
    same = sum(x == y for x, y in zip(a, b))
    rate = same / len(a)
    print(f"Positions: {len(boards)} x Elo {ELOS} = {len(a)} moves")
    print(f"Same move as the official Maia-3: {same}/{len(a)} ({rate:.1%})")
    for (x, y, it) in [(x, y, it) for x, y, it in zip(a, b, items) if x != y][:10]:
        print(f"  differs  Elo {it['elo']}  {it['fen']}  official {x}  shipped {y}")
    if rate < MIN_AGREEMENT:
        print(f"FAILED: agreement below {MIN_AGREEMENT:.0%}")
        sys.exit(1)
    print("OK: the shipped model matches the official one.")


if __name__ == "__main__":
    main()
