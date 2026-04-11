"""
ZAZA Semantic Engine - Core Module
An autonomous semantic ingestion engine designed to transform chaotic raw data
into structured, actionable intelligence through an organic-inspired processing pipeline.
"""

import os
import json
from pathlib import Path


class SemanticEngine:
    """The organic core of the ZAZA ingestion pipeline."""

    def __init__(self, data_dir="./data"):
        self.data_dir = Path(data_dir)
        self.processed = []
        print("🚀 ZAZA Semantic Engine Initialized.")

    def ingest(self, input_dir=None):
        """Scan and ingest raw data files."""
        target = Path(input_dir) if input_dir else self.data_dir
        if not target.exists():
            print(f"⚠️  Directory not found: {target}")
            return []

        files = list(target.glob("*.txt"))
        print(f"📂 Found {len(files)} file(s) in {target}")

        results = []
        for file in files:
            content = file.read_text(encoding="utf-8", errors="ignore")
            result = self._process(file.name, content)
            results.append(result)
            self.processed.append(result)

        print(f"✅ Ingestion complete: {len(results)} file(s) processed.")
        return results

    def _process(self, filename, content):
        """Transform raw content into structured intelligence."""
        words = content.split()
        return {
            "source": filename,
            "word_count": len(words),
            "char_count": len(content),
            "unique_words": len(set(w.lower() for w in words)),
            "density": round(len(set(w.lower() for w in words)) / max(len(words), 1), 3),
            "preview": content[:100].strip(),
        }

    def report(self):
        """Generate a structured report of all processed data."""
        if not self.processed:
            print("📭 Nothing processed yet. Run ingest() first.")
            return {}

        total_words = sum(r["word_count"] for r in self.processed)
        total_chars = sum(r["char_count"] for r in self.processed)
        avg_density = round(
            sum(r["density"] for r in self.processed) / len(self.processed), 3
        )

        report = {
            "files_processed": len(self.processed),
            "total_words": total_words,
            "total_characters": total_chars,
            "average_lexical_density": avg_density,
            "details": self.processed,
        }

        print(json.dumps(report, indent=2, ensure_ascii=False))
        return report


if __name__ == "__main__":
    engine = SemanticEngine()
    engine.ingest()
    engine.report()
