import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from src.core import SemanticEngine, write_report


class SemanticEngineTests(unittest.TestCase):
    def test_ingest_and_report_include_totals(self):
        with tempfile.TemporaryDirectory() as tmp:
            data_dir = Path(tmp)
            (data_dir / "a.txt").write_text("Alpha beta beta.\n", encoding="utf-8")
            nested = data_dir / "nested"
            nested.mkdir()
            (nested / "b.txt").write_text("Gamma alpha.\n", encoding="utf-8")

            engine = SemanticEngine(data_dir)
            processed = engine.ingest()
            report = engine.report()

        self.assertEqual(len(processed), 2)
        self.assertEqual(report["files_processed"], 2)
        self.assertEqual(report["totals"]["words"], 5)
        self.assertEqual(report["totals"]["unique_words"], 3)
        self.assertEqual(report["top_terms"][0], {"term": "alpha", "count": 2})
        self.assertEqual(report["details"][1]["source"], "nested/b.txt")

    def test_write_report_creates_parent_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_path = Path(tmp) / "reports" / "semantic.json"
            written = write_report({"ok": True}, output_path)

            self.assertEqual(written, output_path)
            self.assertEqual(json.loads(output_path.read_text(encoding="utf-8")), {"ok": True})

    def test_cli_writes_output_file(self):
        repo_root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            output_path = Path(tmp) / "report.json"
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "src",
                    "--input",
                    "examples/input",
                    "--output",
                    str(output_path),
                ],
                cwd=repo_root,
                text=True,
                capture_output=True,
                check=True,
            )

            self.assertIn("Wrote semantic report", result.stdout)
            report = json.loads(output_path.read_text(encoding="utf-8"))
            self.assertEqual(report["engine"], "ZAZA Semantic Engine")
            self.assertEqual(report["files_processed"], 1)


if __name__ == "__main__":
    unittest.main()
