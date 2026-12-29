"""Pruebas estructurales y sintácticas para peaje-de-entrada-aula."""
import os
import re
import subprocess
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_PATH = os.path.join(ROOT, "index.html")


class TestPeajeApp(unittest.TestCase):
    def setUp(self):
        with open(HTML_PATH, encoding="utf-8") as f:
            self.html = f.read()

    def test_zero_external_cdn_or_tracking(self):
        self.assertNotIn("<script src=", self.html)
        self.assertNotIn("cdn.", self.html)
        self.assertNotIn("fonts.googleapis", self.html)

    def test_required_controls_present(self):
        for el_id in [
            "timerDisplay", "btnStart", "btnPause", "btnReset",
            "btnReveal", "presetSelect", "questionsBoard", "coopProgress",
            "btnAddQ", "btnDelQ", "btnImportTrigger", "btnProjector"
        ]:
            self.assertIn(f'id="{el_id}"', self.html)

    def test_inline_script_valid_js_if_node_available(self):
        m = re.search(r"<script>(.*?)</script>", self.html, re.S)
        self.assertIsNotNone(m)
        js_code = m.group(1)
        try:
            proc = subprocess.run(["node", "--check", "-"], input=js_code, text=True, capture_output=True)
            self.assertEqual(proc.returncode, 0, proc.stderr)
        except FileNotFoundError:
            self.skipTest("Node.js no disponible")

    def test_ejemplo_secuencia_json_valid(self):
        import json
        sample_path = os.path.join(ROOT, "plantillas", "ejemplo-secuencia.json")
        with open(sample_path, encoding="utf-8") as f:
            data = json.load(f)
        self.assertTrue(isinstance(data.get("title"), str) and data["title"].strip())
        self.assertTrue(1 <= data.get("minutes", 0) <= 20)
        self.assertTrue(5 <= data.get("goal", 0) <= 150)
        items = data.get("items")
        self.assertTrue(isinstance(items, list) and 1 <= len(items) <= 5)
        for it in items:
            self.assertTrue(isinstance(it.get("q"), str) and it["q"].strip())
            self.assertTrue(isinstance(it.get("k"), str) and it["k"].strip())


if __name__ == "__main__":
    unittest.main()
