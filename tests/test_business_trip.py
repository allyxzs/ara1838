import json, os, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from business_trip.core import analyze, DEMO, chart_svg
from business_trip.server import make_server
from business_trip.web import PAGINA

ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTest(unittest.TestCase):
    def test_demo_numbers(self):
        r = analyze(DEMO)
        self.assertEqual(r["per_diem_total"], 720)
        self.assertEqual(r["receipts_total"], 1013)
        self.assertEqual(r["reimbursable"], 975)
        self.assertEqual(r["missing_receipt"], 38)
        self.assertEqual(len(r["conflicts"]), 1)
        self.assertEqual(r["remaining"], 267)
        self.assertEqual(r["by_category"]["hotel"], 620)
    def test_clean_trip_scores_100(self):
        r = analyze({"days": 2, "per_diem": 100, "budget": 1000, "schedule": [],
                      "receipts": [{"label": "Hotel", "amount": 200, "category": "hotel", "has_receipt": True}]})
        self.assertEqual(r["score"], 100)
        self.assertEqual(r["alerts"], ["alert_ok"])
    def test_over_budget_and_conflicts(self):
        r = analyze({"days": 1, "per_diem": 500, "budget": 100,
                      "schedule": [{"day": 1, "time": "09:00", "title": "A"},
                                   {"day": 1, "time": "09:00", "title": "B"}],
                      "receipts": []})
        self.assertIn("alert_budget", r["alerts"])
        self.assertIn("alert_conflict", r["alerts"])
        self.assertLessEqual(r["score"], 60)
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(analyze(DEMO)), chart_svg(analyze(DEMO)))
        self.assertIn("ARA 1838", chart_svg(analyze(DEMO)))
    def test_trilingual(self):
        for s in ['"en":', '"pt":', '"es":', "localStorage", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(s, PAGINA)
        for k in ["title", "run", "score", "remaining", "alert_missing", "f_days"]:
            self.assertEqual(PAGINA.count(f'"{k}":'), 3, k)
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                body = fh.read()
            for link in ["README.pt-BR.md", "README.es.md", "assets/demo.gif", "assets/print.png"]:
                self.assertIn(link, body, f)

class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.srv = make_server(0)
        cls.port = cls.srv.server_address[1]
        cls.thread = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.thread.start()
    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
    def get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, r.read().decode("utf-8")
    def test_health_exact(self):
        status, body = self.get("/api/health")
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ok": True, "agente": "ara1838", "porta": 18380})
    def test_demo_and_page(self):
        _, body = self.get("/api/demo")
        self.assertEqual(json.loads(body)["per_diem_total"], 720)
        _, html = self.get("/")
        self.assertIn("ARA 1838", html)
    def test_analyze_post(self):
        req = urllib.request.Request(f"http://127.0.0.1:{self.port}/api/analyze",
            data=json.dumps({"days": 1, "per_diem": 50, "budget": 500, "schedule": [], "receipts": []}).encode(),
            headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req) as r:
            self.assertEqual(json.loads(r.read())["score"], 100)

if __name__ == "__main__":
    unittest.main()
