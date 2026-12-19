import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from banchan_planner.core import demo_input, plan, room_window_days  # noqa: E402
from banchan_planner.grafico import grafico_svg  # noqa: E402
from banchan_planner.server import make_server  # noqa: E402
from banchan_planner.web import PAGINA  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):

    def test_demo_batch(self):
        r = plan(demo_input())
        self.assertEqual(r["salt_g"], 50.0)
        self.assertEqual(r["gochugaru_g"], 120.0)
        self.assertEqual(r["banchan_total_g"], 1200.0)
        self.assertEqual(r["room_window_days"], 2)
        self.assertIn("long_room", r["warnings"])
        self.assertIn("food_safety", r["warnings"])

    def test_room_window_by_temperature(self):
        self.assertEqual(room_window_days(8), 7)
        self.assertEqual(room_window_days(16), 4)
        self.assertEqual(room_window_days(22), 2)
        self.assertEqual(room_window_days(30), 1)

    def test_salt_warnings(self):
        low = plan({**demo_input(), "salt_pct": 1.0, "ferment_days": 1})
        self.assertIn("salt_low", low["warnings"])
        high = plan({**demo_input(), "salt_pct": 5.0, "ferment_days": 1})
        self.assertIn("salt_high", high["warnings"])

    def test_warm_room(self):
        r = plan({**demo_input(), "room_temp_c": 30, "ferment_days": 1})
        self.assertIn("warm_room", r["warnings"])
        self.assertEqual(r["room_window_days"], 1)

    def test_validation(self):
        for bad in ({"cabbage_kg": 0}, {"salt_pct": 0}, {"people": 0}, {"room_temp_c": 99}):
            with self.assertRaises(ValueError):
                plan({**demo_input(), **bad})

    def test_scaling(self):
        a = plan(demo_input())
        b = plan({**demo_input(), "cabbage_kg": 4})
        self.assertEqual(b["salt_g"], 2 * a["salt_g"])
        self.assertEqual(b["brine_water_ml"], 2 * a["brine_water_ml"])


class TestTrilingualAndServer(unittest.TestCase):
    def test_three_complete_dictionaries(self):
        start = PAGINA.index("var I18N=") + 9
        end = PAGINA.index(";\nvar FIELDS")
        dicts = json.loads(PAGINA[start:end])
        self.assertEqual(sorted(dicts["pt"]), sorted(dicts["en"]))
        self.assertEqual(sorted(dicts["es"]), sorted(dicts["en"]))
        for lang in ("pt", "es"):
            for key, value in dicts[lang].items():
                self.assertTrue(value, f"{lang}/{key}")
        self.assertIn("localStorage", PAGINA)
        self.assertIn('data-lang="es"', PAGINA)

    def test_readmes_link_each_other(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            for link in ("README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"):
                self.assertIn(link, text, f"{name} missing {link}")

    def test_grafico_deterministic_and_matches_asset(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        with open(os.path.join(ROOT, "assets", "grafico.svg"), encoding="utf-8") as fh:
            self.assertEqual(fh.read(), grafico_svg())

    def test_health_demo_and_post(self):
        server = make_server(0)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        try:
            with urllib.request.urlopen(base + "/api/health") as resp:
                health = json.load(resp)
            self.assertEqual(health["agente"], "ara1962")
            self.assertTrue(health["ok"])
            with urllib.request.urlopen(base + "/api/demo") as resp:
                self.assertEqual(json.load(resp)["salt_g"], 50.0)
            req = urllib.request.Request(
                base + "/api/banchan",
                data=json.dumps(demo_input()).encode(),
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req) as resp:
                self.assertEqual(resp.status, 200)
        finally:
            server.shutdown()


if __name__ == "__main__":
    unittest.main()
