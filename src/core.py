"""Core semantic ingestion logic for ZAZA Semantic Engine."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


VERSION = "0.2.0"
ENGINE_NAME = "ZAZA Semantic Engine"
TOKEN_RE = re.compile(r"\b[\w']+\b", flags=re.UNICODE)


class SemanticEngine:
    """Ingest text files and produce a structured semantic report."""

    def __init__(self, data_dir: str | Path = "./data") -> None:
        self.data_dir = Path(data_dir)
        self.processed: list[dict[str, object]] = []
        self._term_counter: Counter[str] = Counter()
        self._vocabulary: set[str] = set()
        self._last_input_dir: Path | None = None

    def ingest(self, input_dir: str | Path | None = None, reset: bool = True) -> list[dict[str, object]]:
        """Scan a directory recursively and ingest every `.txt` file."""
        target = Path(input_dir) if input_dir is not None else self.data_dir
        if not target.is_dir():
            raise FileNotFoundError(f"Input directory not found: {target}")

        if reset:
            self.processed.clear()
            self._term_counter.clear()
            self._vocabulary.clear()

        self._last_input_dir = target
        results: list[dict[str, object]] = []

        for file_path in sorted(target.rglob("*.txt")):
            content = file_path.read_text(encoding="utf-8", errors="ignore")
            source = file_path.relative_to(target).as_posix()
            result = self._process(source, content)
            results.append(result)
            self.processed.append(result)

        return results

    def _process(self, source: str, content: str) -> dict[str, object]:
        """Transform raw text into deterministic file-level metrics."""
        tokens = list(_tokenize(content))
        unique_terms = set(tokens)
        self._term_counter.update(tokens)
        self._vocabulary.update(unique_terms)

        word_count = len(tokens)
        density = round(len(unique_terms) / word_count, 3) if word_count else 0.0

        return {
            "source": source,
            "word_count": word_count,
            "char_count": len(content),
            "unique_words": len(unique_terms),
            "lexical_density": density,
            "preview": _preview(content),
        }

    def report(self) -> dict[str, object]:
        """Generate a JSON-serializable report for the current ingestion."""
        total_words = sum(int(item["word_count"]) for item in self.processed)
        total_chars = sum(int(item["char_count"]) for item in self.processed)
        avg_density = (
            round(sum(float(item["lexical_density"]) for item in self.processed) / len(self.processed), 3)
            if self.processed
            else 0.0
        )

        return {
            "engine": ENGINE_NAME,
            "version": VERSION,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "input_dir": self._last_input_dir.as_posix() if self._last_input_dir else self.data_dir.as_posix(),
            "files_processed": len(self.processed),
            "totals": {
                "words": total_words,
                "characters": total_chars,
                "unique_words": len(self._vocabulary),
            },
            "average_lexical_density": avg_density,
            "top_terms": [
                {"term": term, "count": count}
                for term, count in self._term_counter.most_common(10)
            ],
            "details": self.processed,
        }


def _tokenize(content: str) -> Iterable[str]:
    for match in TOKEN_RE.finditer(content.lower()):
        yield match.group(0).strip("'")


def _preview(content: str, limit: int = 160) -> str:
    compact = " ".join(content.split())
    if len(compact) <= limit:
        return compact
    return f"{compact[: limit - 3].rstrip()}..."


def write_report(report: dict[str, object], output_path: str | Path) -> Path:
    """Write a semantic report to disk and return the resolved path."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate a JSON semantic report from text files.")
    parser.add_argument("--input", default="data", help="Directory containing .txt files.")
    parser.add_argument("--output", help="Optional path where the JSON report should be written.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    engine = SemanticEngine(args.input)
    engine.ingest()
    report = engine.report()

    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.output:
        output_path = write_report(report, args.output)
        print(f"Wrote semantic report to {output_path}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
