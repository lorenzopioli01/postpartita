"""Local web app: list your games, one click to analyse, stats page."""

from __future__ import annotations

import json
import os
import queue
import re
import threading
import traceback
import urllib.parse
import webbrowser
from typing import Optional
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import fetch, stats, store
from .analysis import VERSION, analyse_game
from .explore import EXPLORER
from . import openings as op_lib
from .play import LEVELS, PLAYER, board_from, parse_moves, state as play_state
from .pages import GAME_HTML, HOME_HTML, OPENINGS_HTML, PLAY_HTML, PREP_HTML, PUZZLE_HTML, STATS_HTML
from . import prep as prep_lib
from . import update as update_lib
from . import puzzles as puzzle_lib

PIECES_DIR = os.path.join(os.path.dirname(__file__), "pieces")
JOBS: dict = {}            # id -> {"state", "progress", "error"}
QUEUE: "queue.Queue[str]" = queue.Queue()
REFRESH_LOCK = threading.Lock()


# ---------------------------------------------------------------- jobs


def enqueue(gid: str, force: bool = False) -> None:
    cfg = store.load_config()
    a = store.load_analysis(gid)
    if a and not force and a.get("version") == VERSION and a.get("depth", 0) >= cfg["depth"]:
        JOBS[gid] = {"state": "done", "progress": 1}
        return
    if JOBS.get(gid, {}).get("state") in ("queued", "running"):
        return
    JOBS[gid] = {"state": "queued", "progress": 0}
    QUEUE.put(gid)


def worker() -> None:
    while True:
        gid = QUEUE.get()
        job = JOBS.setdefault(gid, {})
        try:
            cfg = store.load_config()
            sf = store.find_stockfish(cfg)
            if not sf:
                raise RuntimeError("Stockfish non trovato. Installalo (vedi README) o imposta il percorso.")
            game = store.get_game(gid)
            if not game:
                raise RuntimeError("partita non trovata nella cache")
            job.update(state="running", progress=0)

            def prog(i, n):
                job["progress"] = round(i / max(n, 1), 3)

            store.save_analysis(gid, analyse_game(game, sf, int(cfg["depth"]), float(cfg.get("max_time", 0.3)), prog))
            job.update(state="done", progress=1)
        except Exception as e:  # noqa: BLE001 - report any failure to the UI
            traceback.print_exc()
            job.update(state="error", error=str(e))
        finally:
            QUEUE.task_done()


def status_of(gid: str) -> dict:
    if gid in JOBS:
        return JOBS[gid]
    return {"state": "done", "progress": 1} if store.load_analysis(gid) else {"state": "none"}


# ---------------------------------------------------------------- games


def refresh(quick: bool = False) -> dict:
    cfg = store.load_config()
    errors = {}
    new = []
    with REFRESH_LOCK:
        if cfg["chesscom"]:
            try:
                new += fetch.chesscom_games(cfg["chesscom"], 1 if quick else int(cfg["months"]))
            except fetch.FetchError as e:
                errors["chess.com"] = str(e)
        if cfg["lichess"]:
            try:
                new += fetch.lichess_games(cfg["lichess"], 15 if quick else int(cfg["lichess_max"]))
            except fetch.FetchError as e:
                errors["lichess"] = str(e)
        store.save_games(new)
    return errors


DESKTOP = False   # set by the desktop app (its own window, no browser)
HIGHLIGHT_KINDS = ("brilliant", "great")


def highlight() -> Optional[dict]:
    """Your best recent move: the latest brilliant move, otherwise the latest great move."""
    best = None
    for a in store.all_analyses():
        g = a.get("game") or {}
        me = g.get("my_color")
        if not me:
            continue
        for i, m in enumerate(a["moves"]):
            if m["color"] != me or m["cls"] not in HIGHLIGHT_KINDS:
                continue
            key = (HIGHLIGHT_KINDS[::-1].index(m["cls"]), g.get("end_time") or 0, -m["ply"])
            if best is None or key > best[0]:
                opp = g.get("black") if me == "white" else g.get("white")
                best = (key, {"game_id": g.get("id") or a["id"], "ply": m["ply"], "fen": a["fens"][i],
                              "uci": m["uci"], "san": m["san"], "cls": m["cls"], "color": me,
                              "opponent": opp, "date": g.get("end_time"), "explain": m.get("explain", ""),
                              "move_no": (m["ply"] + 1) // 2})
    return best[1] if best else None


def games_list() -> list:
    done = store.analysed_ids()
    cfg = store.load_config()
    out = []
    for g in store.load_games().values():
        if not store.belongs(g, cfg):
            continue
        row = {k: v for k, v in g.items() if k != "pgn"}
        row["status"] = status_of(g["id"])["state"] if g["id"] in JOBS else ("done" if g["id"] in done else "none")
        if g["id"] in done and g.get("my_color"):
            a = store.load_analysis(g["id"])
            row["my_acc"] = a["summary"][g["my_color"]]["accuracy"] if a else None
            row["my_counts"] = a["summary"][g["my_color"]]["counts"] if a else None
        out.append(row)
    out.sort(key=lambda r: r.get("end_time") or 0, reverse=True)
    return out


def openings_overview() -> dict:
    lib = op_lib.build()
    prog = store.load_opening_progress()
    analyses = store.all_analyses()
    st = stats.compute(analyses) if analyses else {"games": 0}
    mine = {}
    for o in st.get("openings", []):
        oid = op_lib.match_opening(o["opening"], o["color"], encyclopedia_too=True)
        if oid:
            m = mine.setdefault(oid, {"games": 0, "pts": 0.0, "acc": [], "blunders": 0.0})
            m["games"] += o["games"]
            m["pts"] += (o["score"] or 0) * o["games"] / 100
            if o["acc"] is not None:
                m["acc"].append((o["acc"], o["games"]))
            m["blunders"] += o["blunders_per_game"] * o["games"]
    items = []
    for oid, o in lib.items():
        lines = [{"id": ln["id"], "name": ln["name"], "plies": len(ln["sans"]),
                  "learned": prog.get(ln["id"], {}).get("learned", False)} for ln in o["lines"]]
        m = mine.get(oid)
        my = None
        if m:
            accs = m["acc"]
            my = {"games": m["games"], "score": round(100 * m["pts"] / m["games"]),
                  "acc": round(sum(a * g for a, g in accs) / sum(g for _, g in accs), 1) if accs else None,
                  "blunders_per_game": round(m["blunders"] / m["games"], 2)}
        items.append({"id": oid, "name": o["name"], "en": o["en"], "side": o["side"], "group": o["group"],
                      "summary": o["summary"], "lines": lines, "mine": my})
    enc = op_lib.encyclopedia_summary()
    for fam in enc:
        m = mine.get(fam["id"])
        fam["mine"] = None
        if m:
            accs = m["acc"]
            fam["mine"] = {"games": m["games"], "score": round(100 * m["pts"] / m["games"]),
                           "acc": round(sum(a * g for a, g in accs) / sum(g for _, g in accs), 1) if accs else None,
                           "blunders_per_game": round(m["blunders"] / m["games"], 2)}
    learned = [lid for lid, p in prog.items() if p.get("learned")]
    overall = st.get("acc")
    weak = [i for i in items + enc if i["mine"] and i["mine"]["games"] >= 2 and (
        (i["mine"]["score"] < 45) or (overall and i["mine"]["acc"] and i["mine"]["acc"] < overall - 3))]
    weak.sort(key=lambda i: (i["mine"]["score"], i["mine"]["acc"] or 0))
    return {"groups": op_lib.GROUPS, "items": items, "weak": [i["id"] for i in weak[:4]],
            "encyclopedia": enc, "eco_groups": op_lib.ECO_GROUPS, "learned": learned,
            "mistakes": op_lib.opening_mistakes(analyses), "games": st.get("games", 0)}


def resolve(url_or_pgn: str) -> str:
    """Turn a game URL or a PGN into a cached game id."""
    cfg = store.load_config()
    text = url_or_pgn.strip()
    if text.startswith("[") or text.startswith("1."):
        g = fetch.from_pgn(text, [cfg["chesscom"], cfg["lichess"]])
        g["imported"] = True
        store.save_games([g])
        return g["id"]
    parsed = fetch.parse_game_url(text)
    if not parsed:
        raise fetch.FetchError("link non riconosciuto: incolla il link di una partita chess.com o Lichess")
    site, ident = parsed
    if site == "lichess":
        gid = f"lichess-{ident}"
        if not store.get_game(gid):
            g = fetch.lichess_game(ident, cfg["lichess"])
            if not g:
                raise fetch.FetchError("variante non supportata (solo scacchi standard)")
            g["imported"] = True
            store.save_games([g])
        return gid
    gid = f"chesscom-{ident}"
    if not store.get_game(gid):
        if not cfg["chesscom"]:
            raise fetch.FetchError("imposta il tuo nome utente chess.com")
        store.save_games(fetch.chesscom_games(cfg["chesscom"], 2))
        if not store.get_game(gid):
            raise fetch.FetchError(f"partita non trovata tra le partite recenti di {cfg['chesscom']} "
                                   f"(le partite appena finite possono impiegare qualche minuto ad apparire)")
    return gid


def latest_game_id() -> str:
    refresh(quick=True)
    mine = [g for g in store.load_games().values() if g.get("my_color")]
    if not mine:
        raise fetch.FetchError("nessuna partita trovata: controlla i nomi utente")
    return max(mine, key=lambda g: g.get("end_time") or 0)["id"]


# ---------------------------------------------------------------- http


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # quiet
        pass

    def _send(self, code: int, body: bytes, ctype: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            pass  # the page was closed or reloaded before the answer arrived: nothing to do

    def json(self, data, code: int = 200) -> None:
        self._send(code, json.dumps(data, ensure_ascii=False).encode(), "application/json; charset=utf-8")

    def page(self, html: str) -> None:
        self._send(200, html.encode(), "text/html; charset=utf-8")

    def redirect(self, to: str) -> None:
        self.send_response(302)
        self.send_header("Location", to)
        self.end_headers()

    def error_page(self, msg: str) -> None:
        html = HOME_HTML.replace("/*BOOT*/", f"window.BOOT_ERROR={json.dumps(msg)};")
        self.page(html)

    def body(self) -> dict:
        n = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(n) or b"{}")
        except ValueError:
            return {}

    def do_GET(self):  # noqa: N802
        u = urllib.parse.urlparse(self.path)
        q = urllib.parse.parse_qs(u.query)
        path = u.path
        try:
            if path == "/":
                return self.page(HOME_HTML)
            if path.startswith("/maia/"):
                name = path[6:]
                types = {"maia3.bundle.mjs": "text/javascript", "ort-wasm-simd-threaded.mjs": "text/javascript",
                         "ort-wasm-simd-threaded.wasm": "application/wasm", "maia3_5m.onnx": "application/octet-stream"}
                if name in types:
                    with open(os.path.join(os.path.dirname(__file__), "maia", name), "rb") as f:
                        data = f.read()
                    self.send_response(200)
                    self.send_header("Content-Type", types[name])
                    self.send_header("Cache-Control", "max-age=86400")
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    try:
                        self.wfile.write(data)
                    except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                        pass
                    return
            if path.startswith("/fonts/"):
                name = path[7:]
                if re.fullmatch(r"plex-[456]00\.woff2", name):
                    with open(os.path.join(os.path.dirname(__file__), "fonts", name), "rb") as f:
                        data = f.read()
                    self.send_response(200)
                    self.send_header("Content-Type", "font/woff2")
                    self.send_header("Cache-Control", "max-age=604800")
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                    return
            if path.startswith("/pieces/"):
                name = path[8:]
                if re.fullmatch(r"[wb][KQRBNP]\.svg", name):
                    with open(os.path.join(PIECES_DIR, name), "rb") as f:
                        self.send_response(200)
                        self.send_header("Content-Type", "image/svg+xml")
                        self.send_header("Cache-Control", "max-age=86400")
                        data = f.read()
                        self.send_header("Content-Length", str(len(data)))
                        self.end_headers()
                        self.wfile.write(data)
                        return
                return self._send(404, b"not found", "text/plain")
            if path == "/stats":
                return self.page(STATS_HTML)
            if path == "/prepara":
                return self.page(PREP_HTML)
            if path == "/api/update":
                force = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query).get("force") == ["1"]
                return self.json(update_lib.check(force))
            if path == "/api/backup":
                import time as _t
                body = update_lib.backup_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "application/zip")
                self.send_header("Content-Disposition",
                                 f'attachment; filename="PostPartita-backup-{_t.strftime("%Y-%m-%d")}.zip"')
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                try:
                    self.wfile.write(body)
                except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                    pass
                return
            if path == "/api/ping":
                from . import __version__
                from .news import NEWS
                return self.json({"app": "postpartita", "version": __version__, "desktop": DESKTOP,
                                  "news": NEWS.get(__version__, [])})
            if path == "/api/highlight":
                return self.json({"move": highlight()})
            if path == "/puzzle":
                return self.page(PUZZLE_HTML)
            if path == "/api/puzzles":
                return self.json({"puzzles": puzzle_lib.build(store.all_analyses())})
            if path == "/gioca":
                return self.page(PLAY_HTML)
            if path == "/api/play/setup":
                cfg = store.load_config()
                lib = op_lib.build()
                return self.json({
                    "levels": [{"id": k, "label": v["label"]} for k, v in LEVELS.items()],
                    "groups": op_lib.GROUPS,
                    "openings": [{"id": o["id"], "name": o["name"], "side": o["side"], "group": o["group"],
                                  "lines": [{"name": ln["name"], "sans": ln["sans"], "ucis": ln["ucis"]}
                                            for ln in o["lines"]]} for o in lib.values()],
                    "user": cfg["chesscom"] or cfg["lichess"] or "Tu",
                    "stockfish": bool(store.find_stockfish(cfg)),
                })
            if path == "/aperture":
                return self.page(OPENINGS_HTML)
            if path == "/api/openings":
                return self.json(openings_overview())
            if path.startswith("/api/openings/"):
                o = op_lib.get_opening(urllib.parse.unquote(path[14:]))
                if not o:
                    return self._send(404, b"not found", "text/plain")
                return self.json({**o, "progress": store.load_opening_progress()})
            if path.startswith("/game/"):
                gid = urllib.parse.unquote(path[6:])
                enqueue(gid) if store.get_game(gid) else None
                return self.page(GAME_HTML)
            if path == "/analyze":
                if "last" in q:
                    gid = latest_game_id()
                else:
                    gid = resolve((q.get("url") or q.get("pgn") or [""])[0])
                enqueue(gid)
                return self.redirect("/game/" + urllib.parse.quote(gid))
            if path == "/api/games":
                errors = refresh() if q.get("refresh") == ["1"] else {}
                cfg = store.load_config()
                return self.json({"games": games_list(), "errors": errors,
                                  "config": cfg, "stockfish": bool(store.find_stockfish(cfg)),
                                  "queue": QUEUE.qsize()})
            if path.startswith("/api/status/"):
                return self.json(status_of(urllib.parse.unquote(path[12:])))
            if path.startswith("/api/analysis/"):
                gid = urllib.parse.unquote(path[14:])
                g = store.get_game(gid)
                a = store.with_tactics(gid, store.load_analysis(gid))
                if g:
                    g = {k: v for k, v in g.items() if k != "pgn"}
                return self.json({"game": g, "analysis": a, "status": status_of(gid)})
            if path == "/api/stats":
                return self.json(stats.compute(store.all_analyses()))
            return self._send(404, b"not found", "text/plain")
        except fetch.FetchError as e:
            return self.error_page(str(e)) if not path.startswith("/api/") else self.json({"error": str(e)}, 400)

    def do_POST(self):  # noqa: N802
        path = urllib.parse.urlparse(self.path).path
        if path == "/api/restore":
            n = int(self.headers.get("Content-Length") or 0)
            if n <= 0 or n > 500 * 1024 * 1024:
                return self.json({"error": "file non valido"}, 400)
            try:
                return self.json(update_lib.restore_bytes(self.rfile.read(n)))
            except ValueError as e:
                return self.json({"error": str(e)}, 400)
        data = self.body()
        try:
            if path == "/api/analyze":
                enqueue(data["id"], bool(data.get("force")))
                return self.json({"ok": True})
            if path == "/api/analyze_batch":
                n = int(data.get("n", 20))
                done = store.analysed_ids()
                todo = [g for g in games_list() if g.get("my_color") and g["id"] not in done][:n]
                for g in reversed(todo):
                    enqueue(g["id"])
                return self.json({"queued": len(todo)})
            if path == "/api/legal":
                return self.json({"moves": EXPLORER.legal(data["fen"])})
            if path == "/api/play":
                return self.json(EXPLORER.play(data["fen"], data["uci"]))
            if path == "/api/eval":
                cfg = store.load_config()
                sf = store.find_stockfish(cfg)
                if not sf:
                    return self.json({"error": "Stockfish non trovato"}, 400)
                secs = min(2.0, max(0.4, 2 * float(cfg.get("max_time", 0.3))))
                return self.json(EXPLORER.evaluate(data["fen"], data["prev"], data["uci"], sf, secs))
            if path == "/api/play/parse":
                return self.json(parse_moves(data.get("text", "")))
            if path == "/api/play/state":
                b = board_from(data.get("moves", []))
                if data.get("uci"):
                    import chess as _chess
                    mv = _chess.Move.from_uci(data["uci"])
                    if mv not in b.legal_moves:
                        raise ValueError("mossa non legale")
                    san = b.san(mv)
                    b.push(mv)
                    return self.json({"uci": data["uci"], "san": san, **play_state(b)})
                return self.json(play_state(b))
            if path == "/api/play/engine":
                sf = store.find_stockfish(store.load_config())
                if not sf:
                    return self.json({"error": "Stockfish non trovato"}, 400)
                return self.json(PLAYER.move(data.get("moves", []), str(data.get("level", "1400")), sf))
            if path == "/api/play/eval":
                cfg = store.load_config()
                sf = store.find_stockfish(cfg)
                b = board_from(data.get("moves", []))
                r = EXPLORER.analyse(b.fen(), sf, 0.3)
                from .analysis import fmt_eval, win_pct
                return self.json({"eval_str": "#" if b.is_checkmate() else fmt_eval(r["cp"], r["mate"]),
                                  "wp_white": round(win_pct(r["cp"]), 1)})
            if path == "/api/evalfen":
                sf = store.find_stockfish(store.load_config())
                if not sf:
                    return self.json({"error": "Stockfish non trovato"}, 400)
                import chess as _chess
                from .analysis import fmt_eval, win_pct
                fen = data["fen"]
                r = EXPLORER.analyse(fen, sf, 0.3)
                mate = _chess.Board(fen).is_checkmate()
                return self.json({"eval_str": "#" if mate else fmt_eval(r["cp"], r["mate"]),
                                  "wp_white": round(win_pct(r["cp"]), 1)})
            if path == "/api/play/save":
                cfg = store.load_config()
                user = cfg["chesscom"] or cfg["lichess"] or "Tu"
                pgn = PLAYER.save_pgn(data.get("moves", []), data.get("color", "white"), user,
                                      str(data.get("level", "")), data.get("opening", ""),
                                      data.get("result", "*"), data.get("reason", ""),
                                      [int(i) for i in data.get("imposed", [])])
                if data.get("opponent"):
                    import re as _re
                    who = _re.sub(r'["\\\]\[]', "", str(data["opponent"]))[:60]
                    side = "Black" if data.get("color", "white") == "white" else "White"
                    pgn = _re.sub(rf'\[{side} "[^"]*"\]', f'[{side} "{who}"]', pgn, count=1)
                g = fetch.from_pgn(pgn, [user, cfg["chesscom"], cfg["lichess"]])
                g["site"] = "stockfish"
                store.save_games([g])
                enqueue(g["id"])
                return self.json({"id": g["id"]})
            if path == "/api/update/install":
                return self.json(update_lib.install())
            if path == "/api/prep/opponent":
                site = "lichess" if data.get("site") == "lichess" else "chess.com"
                user = str(data.get("user", "")).strip().lstrip("@")
                if not user:
                    return self.json({"error": "Scrivi lo username dell'avversario."}, 400)
                try:
                    return self.json(prep_lib.opponent_report(site, user, str(data.get("tc") or "")))
                except fetch.FetchError as e:
                    msg = str(e)
                    if "non trovato" in msg:
                        msg = f"«{user}» non esiste su {'Lichess' if site == 'lichess' else 'chess.com'}: controlla come è scritto."
                    return self.json({"error": msg}, 400)
            if path == "/api/prep/book":
                site = "lichess" if data.get("site") == "lichess" else "chess.com"
                try:
                    return self.json(prep_lib.opponent_book(site, str(data.get("user", ""))))
                except fetch.FetchError as e:
                    return self.json({"error": str(e)}, 400)
            if path == "/api/prep/level":
                lo, hi = data.get("lo"), data.get("hi")
                return self.json(prep_lib.level_report(int(lo) if lo is not None else None, int(hi) if hi is not None else None,
                                                       str(data.get("site") or ""), str(data.get("tc") or "")))
            if path == "/api/puzzles/result":
                return self.json(store.record_puzzle(str(data["id"]), bool(data.get("solved")), bool(data.get("clean"))))
            if path == "/api/line":
                sf = store.find_stockfish(store.load_config())
                if not sf:
                    return self.json({"error": "Stockfish non trovato"}, 400)
                import chess as _chess
                from .analysis import _san_line, fmt_eval
                fen = data["fen"]
                r = EXPLORER.analyse(fen, sf, 0.6)
                b = _chess.Board(fen)
                line = _san_line(b, [_chess.Move.from_uci(u) for u in r["pv"]], int(data.get("n", 6)))
                return self.json({"line": line, "eval_str": "#" if b.is_checkmate() else fmt_eval(r["cp"], r["mate"])})
            if path == "/api/openings/progress":
                return self.json(store.record_opening_run(str(data["line"]), int(data.get("errors", 0))))
            if path == "/api/import":
                gid = resolve(data.get("text", ""))
                enqueue(gid)
                return self.json({"id": gid})
            if path == "/api/config":
                cfg = store.load_config()
                for k, site, label in (("chesscom", "chess.com", "chess.com"), ("lichess", "lichess", "Lichess")):
                    if k not in data:
                        continue
                    name = fetch.clean_user(str(data[k]))
                    if name and name.lower() != (cfg.get(k) or "").lower() and fetch.user_exists(site, name) is False:
                        return self.json({"error": f"«{name}» non esiste su {label}: controlla come è scritto."}, 400)
                    cfg[k] = name
                if "stockfish" in data:
                    cfg["stockfish"] = str(data["stockfish"]).strip()
                if "max_time" in data:
                    cfg["max_time"] = max(0.05, min(5.0, float(data["max_time"])))
                if "depth" in data:
                    cfg["depth"] = max(8, min(24, int(data["depth"])))
                store.save_config(cfg)
                return self.json({"ok": True, "config": cfg})
            return self._send(404, b"not found", "text/plain")
        except fetch.FetchError as e:
            return self.json({"error": str(e)}, 400)
        except (KeyError, ValueError) as e:
            return self.json({"error": f"richiesta non valida: {e}"}, 400)


_BACKGROUND = None


class QuietServer(ThreadingHTTPServer):
    """Do not print a traceback when the browser simply closes a connection early."""
    daemon_threads = True

    def handle_error(self, request, client_address):
        import sys
        if isinstance(sys.exc_info()[1], (BrokenPipeError, ConnectionResetError, ConnectionAbortedError)):
            return
        super().handle_error(request, client_address)


def start_background(port: int = 8765, tries: int = 20) -> int:
    """Start worker + HTTP server in daemon threads and return the port (used by the Android app)."""
    global _BACKGROUND
    if _BACKGROUND is not None:
        return _BACKGROUND.server_address[1]
    server = None
    for p in range(port, port + tries):
        try:
            server = QuietServer(("127.0.0.1", p), Handler)
            break
        except OSError:
            continue
    if server is None:
        raise OSError("nessuna porta libera per PostPartita")
    threading.Thread(target=worker, daemon=True).start()
    threading.Thread(target=server.serve_forever, daemon=True).start()
    _BACKGROUND = server
    return server.server_address[1]


def serve(port: int, open_browser: bool = True) -> None:
    threading.Thread(target=worker, daemon=True).start()
    server = QuietServer(("127.0.0.1", port), Handler)
    url = f"http://localhost:{port}/"
    print(f"♟  PostPartita è attivo su {url}  (Ctrl+C per chiudere)")
    if open_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nCiao!")
    finally:
        server.server_close()
        EXPLORER.close()
        PLAYER.close()
