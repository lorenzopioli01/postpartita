"""PostPartita command line.

  postpartita                       avvia l'app (si apre nel browser)
  postpartita --chesscom NOME --lichess NOME   imposta gli account
  postpartita analizza LINK|FILE.pgn|ultima    analisi nel terminale
  postpartita statistiche           le statistiche nel terminale
"""

from __future__ import annotations

import argparse
import os
import sys

from . import __version__, fetch, stats, store
from .analysis import CLASSES, analyse_game

LABEL = {"brilliant": "!! Brillante", "great": "!  Grande mossa", "best": "★  Migliore",
         "excellent": "👍 Eccellente", "good": "✓  Buona", "book": "📖 Teoria",
         "inaccuracy": "?! Imprecisione", "mistake": "?  Errore", "miss": "✗  Occasione persa",
         "blunder": "?? Errore grave"}


def _need_stockfish(cfg) -> str:
    sf = store.find_stockfish(cfg)
    if not sf:
        print("Stockfish non trovato. Installalo:\n"
              "  macOS:   brew install stockfish\n"
              "  Linux:   sudo apt install stockfish\n"
              "  Windows: winget install stockfish  (oppure scaricalo da stockfishchess.org)\n"
              "e, se serve, indica il percorso con: postpartita --stockfish /percorso/stockfish",
              file=sys.stderr)
        sys.exit(2)
    return sf


def cmd_analyse(target: str, cfg: dict) -> int:
    from .web import latest_game_id, resolve
    sf = _need_stockfish(cfg)
    try:
        if target in ("ultima", "last"):
            gid = latest_game_id()
        elif os.path.isfile(target):
            with open(target, encoding="utf-8", errors="replace") as f:
                gid = resolve(f.read())
        else:
            gid = resolve(target)
    except fetch.FetchError as e:
        print(f"Errore: {e}", file=sys.stderr)
        return 1
    game = store.get_game(gid)
    print(f"♟  {game['white']} – {game['black']}  {game['result']}   {game.get('opening') or ''}")

    def prog(i, n):
        sys.stderr.write(f"\r   analisi {i}/{n}…")
        sys.stderr.flush()

    a = analyse_game(game, sf, int(cfg["depth"]), float(cfg.get("max_time", 0.3)), prog)
    sys.stderr.write("\r" + " " * 30 + "\r")
    store.save_analysis(gid, a)
    sw, sb = a["summary"]["white"], a["summary"]["black"]
    print(f"\n   Accuratezza   Bianco {sw['accuracy']}   Nero {sb['accuracy']}\n")
    for k in CLASSES:
        print(f"   {LABEL[k]:<20} {sw['counts'][k]:>3}   {sb['counts'][k]:>3}")
    me = game.get("my_color")
    print("\n   Momenti chiave")
    for i in a["key"][:8]:
        m = a["moves"][i]
        who = "tu" if m["color"] == me else "avv."
        num = f"{(m['ply'] + 1) // 2}{'.' if m['color'] == 'white' else '...'}"
        print(f"   {LABEL[m['cls']].split()[0]:<3} {num:>5} {m['san']:<8} ({who})  {m['explain']}")
    print("\n   Per la scacchiera interattiva apri l'app con: postpartita\n")
    return 0


def cmd_stats() -> int:
    s = stats.compute(store.all_analyses())
    if not s.get("games"):
        print("Nessuna partita analizzata. Avvia l'app e premi “Analizza le ultime 20”.")
        return 0
    r = s["record"]
    print(f"\n♟  {s['games']} partite · {r['win']}V {r['draw']}P {r['loss']}S · "
          f"accuratezza {s['acc']} · errori gravi a partita {s['blunders_per_game']}\n")
    for t in s["insights"]:
        print(f"   • {t}")
    print()
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="postpartita", description="Revisione post-partita gratuita e locale, con Stockfish.")
    ap.add_argument("comando", nargs="?", choices=["app", "analizza", "statistiche"], default="app")
    ap.add_argument("obiettivo", nargs="?", help="per 'analizza': link, file .pgn oppure 'ultima'")
    ap.add_argument("--chesscom", help="il tuo nome utente chess.com")
    ap.add_argument("--lichess", help="il tuo nome utente Lichess")
    ap.add_argument("--profondita", type=int, help="profondità di Stockfish (default 14)")
    ap.add_argument("--stockfish", help="percorso dell'eseguibile Stockfish")
    ap.add_argument("--porta", type=int, help="porta dell'app (default 8765)")
    ap.add_argument("--no-browser", action="store_true", help="non aprire il browser")
    ap.add_argument("-V", "--version", action="version", version=f"postpartita {__version__}")
    args = ap.parse_args(argv)

    cfg = store.load_config()
    changed = False
    for key, val in (("chesscom", args.chesscom), ("lichess", args.lichess),
                     ("stockfish", args.stockfish), ("depth", args.profondita), ("port", args.porta)):
        if val is not None:
            cfg[key] = val
            changed = True
    if changed:
        store.save_config(cfg)

    if args.comando == "analizza":
        if not args.obiettivo:
            ap.error("indica cosa analizzare: un link, un file .pgn oppure 'ultima'")
        return cmd_analyse(args.obiettivo, cfg)
    if args.comando == "statistiche":
        return cmd_stats()

    if not store.find_stockfish(cfg):
        print("Attenzione: Stockfish non trovato, l'app partirà ma non potrà analizzare.", file=sys.stderr)
    from .web import serve
    serve(int(cfg["port"]), open_browser=not args.no_browser)
    return 0


def entry() -> int:
    try:
        return main()
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(entry())
