"""Download games from the official public APIs of chess.com and Lichess.

No login, no scraping: chess.com Published-Data API and the Lichess API.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import time
import urllib.error
import urllib.request
from typing import List, Optional

import chess.pgn

UA = "postpartita/0.1 (local chess review tool; https://github.com/)"


class FetchError(RuntimeError):
    pass


class NotFound(FetchError):
    pass


def clean_user(text: str) -> str:
    """Accept a bare name, '@name' or a profile link and return just the username."""
    t = (text or "").strip()
    m = re.search(r"(?:chess\.com/(?:[a-z]{2}/)?(?:member|players?)/|lichess\.org/@/)([A-Za-z0-9_-]+)", t, re.I)
    if m:
        return m.group(1)
    t = t.lstrip("@").strip().strip("/")
    return t.split()[0] if t else ""


def user_exists(site: str, user: str) -> Optional[bool]:
    """True/False when the site answered, None when it could not be reached."""
    url = (f"https://api.chess.com/pub/player/{user.lower()}" if site == "chess.com"
           else f"https://lichess.org/api/user/{user}")
    try:
        _get(url)
        return True
    except NotFound:
        return False
    except FetchError:
        return None


def _get(url: str, accept: str = "application/json") -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:      # rate limited: wait and retry
                time.sleep(30 if "lichess" in url else 5)
                continue
            if e.code == 404:
                raise NotFound(f"non trovato: {url}")
            raise FetchError(f"HTTP {e.code} da {url}")
        except urllib.error.URLError as e:
            raise FetchError(f"rete non raggiungibile ({e.reason})")
    raise FetchError(f"troppe richieste a {url}, riprova tra un minuto")


# ---------------------------------------------------------------- helpers


def _result_for(color: Optional[str], result: str) -> Optional[str]:
    if not color or result not in ("1-0", "0-1", "1/2-1/2"):
        return None
    if result == "1/2-1/2":
        return "draw"
    return "win" if (result == "1-0") == (color == "white") else "loss"


def _opening_from_eco_url(url: str):
    slug = url.rstrip("/").rsplit("/", 1)[-1]
    m = list(re.finditer(r"(\d+)(\.\.\.|\.)", slug))
    if m:
        last = m[-1]
        n = int(last.group(1))
        tail = [t for t in slug[last.end():].split("-") if t]
        if last.group(2) == "..." or len(tail) >= 2:
            plies = 2 * n
        else:
            plies = 2 * n - 1
        name = slug[:m[0].start()]
    else:
        plies, name = 6, slug
    name = re.sub(r"[-_]+", " ", name).strip()
    return name or None, plies


def _headers(pgn: str) -> dict:
    g = chess.pgn.read_headers(io.StringIO(pgn))
    return dict(g) if g else {}


def _base(site, gid, url, pgn, white, black, welo, belo, me_names, end_time, time_class,
          time_control, opening, book_plies):
    h = _headers(pgn)
    result = h.get("Result", "*")
    me = {n.lower() for n in me_names if n}
    color = "white" if white.lower() in me else "black" if black.lower() in me else None
    return {
        "id": gid, "site": site, "url": url, "pgn": pgn,
        "white": white, "black": black, "white_elo": welo, "black_elo": belo,
        "my_color": color, "result": result, "my_result": _result_for(color, result),
        "end_time": int(end_time or 0), "time_class": time_class, "time_control": time_control,
        "opening": opening or h.get("Opening") or None, "book_plies": book_plies,
    }


# ---------------------------------------------------------------- chess.com


def _chesscom_game(g: dict, user: str) -> Optional[dict]:
    if g.get("rules", "chess") != "chess" or not g.get("pgn"):
        return None
    num = re.search(r"(\d+)/?$", g.get("url", ""))
    gid = f"chesscom-{num.group(1)}" if num else f"chesscom-{g.get('uuid')}"
    opening, plies = _opening_from_eco_url(g.get("eco", "")) if g.get("eco") else (None, 6)
    return _base(
        "chess.com", gid, g.get("url"), g["pgn"],
        g["white"]["username"], g["black"]["username"],
        g["white"].get("rating"), g["black"].get("rating"), [user],
        g.get("end_time"), g.get("time_class"), g.get("time_control"), opening, plies,
    )


def chesscom_games(user: str, months: int = 3) -> List[dict]:
    if not user:
        return []
    try:
        data = json.loads(_get(f"https://api.chess.com/pub/player/{user.lower()}/games/archives"))
    except NotFound:
        raise FetchError(f"l'utente «{user}» non esiste su chess.com: controlla il nome nelle Impostazioni")
    archives = data.get("archives", [])[-months:]
    out = []
    for url in reversed(archives):
        for g in json.loads(_get(url)).get("games", []):
            game = _chesscom_game(g, user)
            if game:
                out.append(game)
    return out


# ---------------------------------------------------------------- lichess


def _lichess_game(g: dict, user: str) -> Optional[dict]:
    if g.get("variant", "standard") != "standard" or not g.get("pgn"):
        return None
    p = g.get("players", {})

    def name(side):
        pl = p.get(side, {})
        return (pl.get("user") or {}).get("name") or ("Stockfish" if pl.get("aiLevel") else "Anonimo")

    op = g.get("opening") or {}
    clock = g.get("clock") or {}
    tc = f"{clock['initial']}+{clock['increment']}" if clock else "-"
    return _base(
        "lichess", f"lichess-{g['id']}", f"https://lichess.org/{g['id']}", g["pgn"],
        name("white"), name("black"),
        p.get("white", {}).get("rating"), p.get("black", {}).get("rating"), [user],
        (g.get("lastMoveAt") or g.get("createdAt") or 0) // 1000, g.get("speed"), tc,
        op.get("name"), op.get("ply", 6),
    )


def lichess_games(user: str, max_games: int = 60) -> List[dict]:
    if not user:
        return []
    try:
        raw = _get(
            f"https://lichess.org/api/games/user/{user}?max={max_games}&clocks=true&opening=true"
            f"&pgnInJson=true&moves=true&tags=true",
            accept="application/x-ndjson",
        )
    except NotFound:
        raise FetchError(f"l'utente «{user}» non esiste su Lichess: controlla il nome nelle Impostazioni")
    out = []
    for line in raw.decode().splitlines():
        if line.strip():
            game = _lichess_game(json.loads(line), user)
            if game:
                out.append(game)
    return out


def lichess_game(game_id: str, user: str) -> Optional[dict]:
    raw = _get(f"https://lichess.org/game/export/{game_id}?clocks=true&opening=true&pgnInJson=true")
    return _lichess_game(json.loads(raw), user)


# ---------------------------------------------------------------- urls & pgn


def parse_game_url(url: str):
    """Return ('chesscom', digits) or ('lichess', 8-char id) or None."""
    url = url.strip()
    m = re.search(r"chess\.com/(?:analysis/)?(?:game/)?(?:live|daily)/(?:game/)?(\d+)", url)
    if m:
        return "chesscom", m.group(1)
    m = re.search(r"lichess\.org/(?:analysis/)?([A-Za-z0-9]{8})(?:[A-Za-z0-9]{4})?(?:/|$|\?|#)", url + "/")
    if m:
        return "lichess", m.group(1)
    return None


def from_pgn(pgn: str, me_names: List[str]) -> dict:
    h = _headers(pgn)
    if not h:
        raise FetchError("PGN non valido")
    digest = hashlib.sha1(re.sub(r"\s+", " ", pgn.strip()).encode()).hexdigest()[:10]
    key = re.sub(r"[^A-Za-z0-9]", "", h.get("White", "") + h.get("Black", "") + h.get("Date", ""))[:28] + digest
    opening, plies = (_opening_from_eco_url(h["ECOUrl"]) if h.get("ECOUrl") else (h.get("Opening"), 6))
    end = 0
    try:
        d = h.get("UTCDate") or h.get("EndDate") or h.get("Date", "")
        end = int(time.mktime(time.strptime(d.replace("-", "."), "%Y.%m.%d")))
    except (ValueError, OverflowError):
        pass
    tc = h.get("TimeControl", "-")
    return _base(
        "pgn", f"pgn-{key[:40]}",
        next((u for u in (h.get("Link"), h.get("Site")) if u and u.startswith("http")), ""), pgn,
        h.get("White", "?"), h.get("Black", "?"),
        h.get("WhiteElo"), h.get("BlackElo"), me_names, end, _time_class(tc), tc, opening, plies,
    )


def _time_class(tc: str) -> str:
    m = re.match(r"(\d+)(?:\+(\d+))?$", tc or "")
    if not m:
        return "daily" if "/" in (tc or "") else "?"
    total = int(m.group(1)) + 40 * int(m.group(2) or 0)
    return "bullet" if total < 180 else "blitz" if total < 480 else "rapid" if total < 1500 else "classical"
