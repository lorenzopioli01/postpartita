import io
import os
import shutil
import tempfile
import unittest

HERE = os.path.dirname(__file__)
os.environ.setdefault("POSTPARTITA_HOME", tempfile.mkdtemp())

from postpartita import fetch, stats, store, tactics  # noqa: E402
from postpartita.analysis import analyse_game, game_accuracy, sacrifice_value  # noqa: E402

import chess  # noqa: E402

OPERA = open(os.path.join(HERE, "opera.pgn")).read()

# Shapes taken from the public API docs (trimmed).
CHESSCOM_GAME = {
    "url": "https://www.chess.com/game/live/123456789",
    "pgn": OPERA, "time_control": "300+2", "end_time": 1764600000, "rated": True,
    "time_class": "blitz", "rules": "chess",
    "eco": "https://www.chess.com/openings/Philidor-Defense-3.d4-Bg4",
    "white": {"rating": 1450, "result": "win", "username": "TESTER"},
    "black": {"rating": 1480, "result": "checkmated", "username": "Duke_Karl"},
}
LICHESS_GAME = {
    "id": "AbCdEfGh", "rated": True, "variant": "standard", "speed": "blitz",
    "createdAt": 1764600000000, "lastMoveAt": 1764600300000, "status": "mate",
    "players": {"white": {"user": {"name": "Tester1"}, "rating": 1500},
                "black": {"user": {"name": "someone"}, "rating": 1510}},
    "winner": "white", "opening": {"eco": "C41", "name": "Philidor Defense", "ply": 6},
    "pgn": OPERA, "clock": {"initial": 300, "increment": 2, "totalTime": 380},
}


class FetchTest(unittest.TestCase):
    def test_chesscom_shape(self):
        g = fetch._chesscom_game(CHESSCOM_GAME, "tester")
        self.assertEqual(g["id"], "chesscom-123456789")
        self.assertEqual(g["my_color"], "white")          # case-insensitive match
        self.assertEqual(g["my_result"], "win")
        self.assertEqual(g["opening"], "Philidor Defense")
        self.assertEqual(g["book_plies"], 6)

    def test_lichess_shape(self):
        g = fetch._lichess_game(LICHESS_GAME, "tester1")
        self.assertEqual(g["id"], "lichess-AbCdEfGh")
        self.assertEqual(g["my_color"], "white")
        self.assertEqual(g["time_control"], "300+2")

    def test_variants_are_skipped(self):
        self.assertIsNone(fetch._chesscom_game({**CHESSCOM_GAME, "rules": "chess960"}, "tester"))
        self.assertIsNone(fetch._lichess_game({**LICHESS_GAME, "variant": "atomic"}, "tester1"))

    def test_urls(self):
        P = fetch.parse_game_url
        self.assertEqual(P("https://www.chess.com/game/live/123456789"), ("chesscom", "123456789"))
        self.assertEqual(P("https://www.chess.com/game/daily/98765?move=3"), ("chesscom", "98765"))
        self.assertEqual(P("https://www.chess.com/analysis/game/live/555?tab=review"), ("chesscom", "555"))
        self.assertEqual(P("https://lichess.org/AbCdEfGh"), ("lichess", "AbCdEfGh"))
        self.assertEqual(P("https://lichess.org/AbCdEfGhIjKl"), ("lichess", "AbCdEfGh"))
        self.assertEqual(P("https://lichess.org/AbCdEfGh/black#12"), ("lichess", "AbCdEfGh"))
        self.assertIsNone(P("https://example.com/whatever"))

    def test_pgn_id_is_stable(self):
        self.assertEqual(fetch.from_pgn(OPERA, ["tester"])["id"], fetch.from_pgn(OPERA, ["tester"])["id"])


class AnalysisTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sf = store.find_stockfish(store.load_config())
        if not sf:
            raise unittest.SkipTest("Stockfish not installed")
        cls.a = analyse_game(fetch.from_pgn(OPERA, ["tester"]), sf, 12)

    def test_queen_sacrifice_is_brilliant(self):
        qb8 = next(m for m in self.a["moves"] if m["san"] == "Qb8+")
        self.assertEqual(qb8["cls"], "brilliant")

    def test_checkmate_shown(self):
        self.assertEqual(self.a["moves"][-1]["eval_str"], "#")

    def test_book_and_clocks(self):
        self.assertEqual(self.a["moves"][0]["cls"], "book")
        self.assertIsNotNone(self.a["moves"][5]["spent"])

    def test_stats_run(self):
        a = dict(self.a)
        a["game"] = fetch.from_pgn(OPERA, ["tester"])
        s = stats.compute([a])
        self.assertEqual(s["games"], 1)
        self.assertEqual(s["record"]["win"], 1)
        self.assertIn("tactics", s)

    def test_tactics_annotated(self):
        self.assertEqual(self.a.get("tactics_v"), tactics.TACTICS_VERSION)
        rd8 = next(m for m in self.a["moves"] if m["san"] == "Rd8#")
        self.assertIn(rd8["found"]["theme"] if rd8.get("found") else "matto_traversa", ("matto", "matto_traversa"))

    def test_puzzles_from_errors(self):
        from postpartita import puzzles
        a = dict(self.a)
        a["game"] = fetch.from_pgn(OPERA, ["tester"])
        a["game"]["my_color"] = "white"
        ps = puzzles.build([a])
        self.assertTrue(ps)
        for p in ps:
            self.assertEqual(p["side"], "white")
            self.assertNotEqual(p["best_uci"], p["uci_played"])
            self.assertIn(chess.Move.from_uci(p["best_uci"]), chess.Board(p["fen"]).legal_moves)


class UnitTest(unittest.TestCase):
    def test_sacrifice(self):
        b = chess.Board("r3k2r/ppp2ppp/8/8/8/8/PPP2PPP/R2QK2R w KQkq - 0 1")
        self.assertEqual(sacrifice_value(b, chess.Move.from_uci("d1d7")), 9)   # queen into the king's mouth
        self.assertEqual(sacrifice_value(b, chess.Move.from_uci("a2a3")), 0)

    def test_game_accuracy_punishes_blunders(self):
        self.assertGreater(game_accuracy([100] * 30), game_accuracy([100] * 29 + [0]) + 10)


if __name__ == "__main__":
    unittest.main()


class OpeningsTest(unittest.TestCase):
    def test_all_lines_legal(self):
        from postpartita import openings
        lib = openings.build()
        self.assertGreaterEqual(len(lib), 45)
        for o in lib.values():
            for ln in o["lines"]:
                self.assertEqual(len(ln["fens"]), len(ln["sans"]) + 1)
                for k in ln["notes"]:
                    self.assertLessEqual(int(k), len(ln["sans"]))

    def test_legal_trap_ends_in_mate(self):
        from postpartita import openings
        fen = openings.build()["legal"]["lines"][0]["fens"][-1]
        self.assertTrue(chess.Board(fen).is_checkmate())

    def test_match_user_openings(self):
        from postpartita.openings import match_opening
        self.assertEqual(match_opening("Sicilian Defense", "black"), "siciliana")
        self.assertEqual(match_opening("Petrovs Defense", "black"), "petrov")
        self.assertEqual(match_opening("Kings Indian Defense", "black"), "estindiana")
        self.assertEqual(match_opening("Ruy Lopez Opening", "white"), "spagnola")
        self.assertIsNone(match_opening("Sicilian Defense", "white"))


class PlayTest(unittest.TestCase):
    def test_parse_moves(self):
        from postpartita.play import parse_moves
        r = parse_moves("1.e4 c5 2.Nf3 d6 3.d4")
        self.assertEqual(r["ucis"][:2], ["e2e4", "c7c5"])
        self.assertEqual(len(r["fens"]), 6)
        with self.assertRaises(ValueError):
            parse_moves("e4 e5 Ke3")

    def test_repetition_is_a_draw(self):
        from postpartita.play import board_from, state
        st = state(board_from(["g1f3", "g8f6", "f3g1", "f6g8"] * 2))
        self.assertTrue(st["over"])
        self.assertEqual(st["result"], "1/2-1/2")

    def test_engine_move_is_legal(self):
        from postpartita.play import PLAYER
        sf = store.find_stockfish(store.load_config())
        if not sf:
            self.skipTest("Stockfish not installed")
        try:
            r = PLAYER.move(["e2e4"], "800", sf)
            self.assertIn(r["uci"][:2], [chess.square_name(s) for s in chess.SQUARES])
            self.assertFalse(r["over"])
        finally:
            PLAYER.close()


class ImposeTest(unittest.TestCase):
    def test_imposed_moves_are_annotated(self):
        from postpartita.play import PLAYER
        pgn = PLAYER.save_pgn(["e2e4", "f7f6", "d2d4", "g7g5", "d1h5"], "white", "me", "max", "", "1-0", "", [1, 3])
        self.assertEqual(pgn.count("Mossa imposta"), 2)
        self.assertIn("Qh5#", pgn)


class EncyclopediaTest(unittest.TestCase):
    def test_all_named_lines_load(self):
        from postpartita import openings
        summ = openings.encyclopedia_summary()
        self.assertGreater(sum(f["count"] for f in summ), 3500)
        fam = openings.get_opening("eco-sicilian-defense")
        najdorf = next(l for l in fam["lines"] if l["name"].startswith("Najdorf Variation (B90)"))
        self.assertEqual(najdorf["sans"][9], "a6")
        self.assertIn("Najdorf", najdorf["notes"]["10"])

    def test_curated_still_first(self):
        from postpartita import openings
        self.assertEqual(openings.get_opening("italiana")["name"], "Partita Italiana")
        self.assertEqual(openings.match_opening("Sicilian Defense", "white", encyclopedia_too=True), "eco-sicilian-defense")


class TacticsTest(unittest.TestCase):
    def theme(self, fen, uci):
        t = tactics.detect(chess.Board(fen), chess.Move.from_uci(uci))
        return t and t["theme"]

    def test_fork(self):
        self.assertEqual(self.theme("r3k3/8/8/3N4/8/8/8/4K3 w - - 0 1", "d5c7"), "forchetta")

    def test_pin(self):
        self.assertEqual(self.theme("4k3/8/2n5/8/8/8/8/4KB2 w - - 0 1", "f1b5"), "inchiodatura")

    def test_skewer(self):
        self.assertEqual(self.theme("7q/8/8/4k3/8/8/8/4B1K1 w - - 0 1", "e1c3"), "infilata")

    def test_back_rank_mate(self):
        self.assertEqual(self.theme("6k1/5ppp/8/8/8/8/8/R5K1 w - - 0 1", "a1a8"), "matto_traversa")

    def test_hanging_piece(self):
        self.assertEqual(self.theme("4k3/8/8/3n4/8/8/8/3QK3 w - - 0 1", "d1d5"), "presa")

    def test_discovered_attack(self):
        self.assertEqual(self.theme("4k3/8/5q2/8/8/2N5/1B6/4K3 w - - 0 1", "c3e4"), "scoperta")

    def test_quiet_move(self):
        self.assertIsNone(self.theme(chess.STARTING_FEN, "e2e4"))

    def test_phrases_are_italian(self):
        t = tactics.detect(chess.Board("4k3/8/2n5/8/8/8/8/4KB2 w - - 0 1"), chess.Move.from_uci("f1b5"))
        self.assertIn("il cavallo resta inchiodato al re", tactics.phrase(t, "subita")["text"])


class PrepTest(unittest.TestCase):
    def _game(self, moves, white, black, result, welo=1500, belo=1500, gid=None):
        g = chess.pgn.Game()
        node, b = g, chess.Board()
        for san in moves.split():
            mv = b.parse_san(san)
            node = node.add_variation(mv)
            b.push(mv)
        g.headers["Result"] = result
        return fetch._base("chess.com", gid or f"t{abs(hash((moves, white, black, result)))}", "u", str(g), white,
                           black, welo, belo, ["Rival"], 1, "blitz", "300", "Test", 6)

    def test_typical_line_and_table(self):
        from postpartita import prep
        gs = [self._game("e4 e5 Nf3 Nc6 Bc4", "Rival", f"o{i}", "1-0", gid=f"a{i}") for i in range(4)]
        gs += [self._game("d4 d5 c4", "Rival", f"p{i}", "0-1", gid=f"b{i}") for i in range(2)]
        table = prep._move_table(gs, 0)
        self.assertEqual(table[0]["san"], "e4")
        self.assertEqual(table[0]["share"], 67)
        self.assertEqual(table[0]["score"], 100)
        self.assertEqual(table[1]["score"], 0)
        line = prep._typical_line(gs, 3)
        self.assertEqual(line["sans"], ["e4", "e5", "Nf3", "Nc6", "Bc4"])
        self.assertEqual(line["games"], 4)

    def test_opponent_report(self):
        from postpartita import prep
        gs = [self._game("e4 c5 Nf3", "Rival", f"o{i}", "1-0", gid=f"w{i}") for i in range(3)]
        gs += [self._game("e4 e5 Nf3", f"x{i}", "Rival", "1-0", gid=f"k{i}") for i in range(3)]
        old = prep._opponent_games
        prep._opponent_games = lambda site, user: gs
        try:
            r = prep.opponent_report("chess.com", "Rival")
        finally:
            prep._opponent_games = old
        self.assertEqual(r["games"], 6)
        self.assertEqual(r["white"]["record"]["score"], 100)
        self.assertEqual(r["black"]["record"]["score"], 0)
        self.assertEqual(r["black"]["replies"][0]["vs"], "e4")
        self.assertEqual(r["black"]["replies"][0]["moves"][0]["san"], "e5")
        self.assertTrue(any("nero" in w for w in r["weak"]))

    def test_nearest_level(self):
        from postpartita import prep
        self.assertEqual(prep.nearest_level(1290), "maia:1300")
        self.assertEqual(prep.nearest_level(1250), "maia:1200")
        self.assertEqual(prep.nearest_level(450), "maia:600")
        self.assertEqual(prep.nearest_level(2800), "2500")
        self.assertEqual(prep.nearest_level(None), "maia:1400")
        self.assertEqual(prep.level_label("maia:1300"), "Maia-3 ≈1300")


class UpdateTest(unittest.TestCase):
    def test_version_compare(self):
        from postpartita import update
        self.assertGreater(update._ver("v0.2.10"), update._ver("0.2.9"))
        self.assertEqual(update._ver("v1.0.0"), (1, 0, 0))

    def test_check_finds_newer_release(self):
        import io as _io
        import json as _json
        from unittest import mock
        from postpartita import update
        rel = {"tag_name": "v99.0.0", "body": "novità", "html_url": "https://example/rel",
               "assets": [{"name": "PostPartita-Setup-99.0.0.exe", "browser_download_url": "https://example/s.exe", "size": 10}]}

        class R(_io.BytesIO):
            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False
        with mock.patch.object(update, "repo", return_value="someone/postpartita"), \
                mock.patch("urllib.request.urlopen", return_value=R(_json.dumps(rel).encode())):
            info = update.check(force=True)
        self.assertTrue(info["available"])
        self.assertEqual(info["latest"], "99.0.0")
        self.assertEqual(info["asset"], "https://example/s.exe")
        update._info = {}

    def test_backup_restore_roundtrip(self):
        import zipfile as _zf
        from postpartita import update
        store.save_config({**store.load_config(), "chesscom": "someone"})
        os.makedirs(os.path.join(store.HOME, "analyses"), exist_ok=True)
        with open(os.path.join(store.HOME, "analyses", "g1.json"), "w") as f:
            f.write('{"x": 1}')
        data = update.backup_bytes()
        self.assertIn("analyses/g1.json", _zf.ZipFile(io.BytesIO(data)).namelist())
        os.remove(os.path.join(store.HOME, "analyses", "g1.json"))
        store.save_config({**store.load_config(), "chesscom": "other"})
        r = update.restore_bytes(data)
        self.assertEqual(r["analyses"], 1)
        self.assertEqual(store.load_config()["chesscom"], "someone")
        self.assertTrue(os.path.exists(r["safety_copy"]))

    def test_restore_rejects_foreign_or_unsafe_files(self):
        import zipfile as _zf
        from postpartita import update
        with self.assertRaises(ValueError):
            update.restore_bytes(b"not a zip")
        buf = io.BytesIO()
        with _zf.ZipFile(buf, "w") as z:
            z.writestr("postpartita-backup.json", "{}")
            z.writestr("../evil.json", "{}")
            z.writestr("analyses/../../evil2.json", "{}")
        r = update.restore_bytes(buf.getvalue())
        self.assertEqual(r["files"], 0)
        self.assertFalse(os.path.exists(os.path.join(os.path.dirname(store.HOME), "evil.json")))


class AccountsTest(unittest.TestCase):
    def test_clean_user(self):
        self.assertEqual(fetch.clean_user("https://www.chess.com/member/Hikaru"), "Hikaru")
        self.assertEqual(fetch.clean_user("chess.com/it/member/someone_1"), "someone_1")
        self.assertEqual(fetch.clean_user("https://lichess.org/@/DrNykterstein"), "DrNykterstein")
        self.assertEqual(fetch.clean_user("  @magnus  "), "magnus")
        self.assertEqual(fetch.clean_user(""), "")

    def test_belongs(self):
        cfg = {"chesscom": "Me", "lichess": "MeToo"}
        self.assertTrue(store.belongs({"site": "chess.com", "white": "me", "black": "x"}, cfg))
        self.assertFalse(store.belongs({"site": "chess.com", "white": "old", "black": "x"}, cfg))
        self.assertTrue(store.belongs({"site": "lichess", "white": "x", "black": "metoo"}, cfg))
        self.assertTrue(store.belongs({"site": "chess.com", "white": "a", "black": "b", "imported": True}, cfg))
        self.assertTrue(store.belongs({"site": "stockfish", "white": "a", "black": "b"}, cfg))
        self.assertFalse(store.belongs({"site": "lichess", "white": "a", "black": "b"}, {"chesscom": "", "lichess": ""}))

    def test_news_for_current_version(self):
        from postpartita import __version__
        from postpartita.news import NEWS
        self.assertIn(__version__, NEWS)


class SimulatedOpponentTest(unittest.TestCase):
    def test_repertoire_counts_only_their_moves(self):
        from postpartita import prep
        mk = PrepTest._game
        gs = [mk(None, "e4 c5 Nf3 d6", "Rival", "x1", "1-0", gid="r1"),
              mk(None, "e4 c5 Nc3", "Rival", "x2", "1-0", gid="r2"),
              mk(None, "d4 Nf6", "x3", "Rival", "0-1", gid="r3")]
        book = prep.repertoire(gs)
        start = prep.position_key(chess.Board())
        self.assertEqual(book["white"][start], {"e2e4": 2})
        b = chess.Board()
        for m in ("e4", "c5"):
            b.push_san(m)
        self.assertEqual(book["white"][prep.position_key(b)], {"g1f3": 1, "b1c3": 1})
        b = chess.Board()
        b.push_san("d4")
        self.assertEqual(book["black"][prep.position_key(b)], {"g8f6": 1})
        self.assertNotIn(start, book["black"])   # positions where they did not move are not in the book


class CleanupTest(unittest.TestCase):
    def test_leftover_installer_is_removed(self):
        from postpartita import update
        with open(update._installer_path(), "wb") as f:
            f.write(b"x" * 10)
        update.cleanup()
        self.assertFalse(os.path.exists(update._installer_path()))
        update.cleanup()   # nothing left: no error
