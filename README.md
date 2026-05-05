# ZAZA Semantic Engine

ZAZA Semantic Engine is a small Python ingestion engine that turns raw text files
into a structured JSON report. It is designed as a clean open source starting
point for local AI experiments: simple inputs, deterministic output, no required
external dependencies.

## What It Does

- scans a directory for `.txt` files, including nested folders;
- computes basic semantic metrics per file;
- aggregates totals and top terms across the whole corpus;
- writes a machine-readable JSON report;
- runs with the Python standard library only.

## Repository Layout

```text
.
├── data/
│   └── test_thoughts.txt
├── examples/
│   ├── input/
│   │   └── sample_thoughts.txt
│   └── output/
│       └── sample_report.json
├── src/
│   ├── __init__.py
│   ├── __main__.py
│   └── core.py
├── tests/
│   └── test_core.py
├── setup.sh
└── README.md
```

## Requirements

- Python 3.8 or newer
- Git, if you want to contribute

No package installation is required for the current version.

## Quick Start

```bash
git clone https://github.com/zaza6525/-ZAZA-Semantic-Engine.git
cd -ZAZA-Semantic-Engine
bash setup.sh
```

Run the engine on the included data:

```bash
python3 -m src --input data --output report.json
```

Run it on the example input:

```bash
python3 -m src --input examples/input --output report.json
```

Run the tests:

```bash
python3 -m unittest discover -s tests
```

## JSON Output

The report contains stable, easy-to-parse fields:

```json
{
  "engine": "ZAZA Semantic Engine",
  "version": "0.2.0",
  "input_dir": "examples/input",
  "files_processed": 1,
  "totals": {
    "words": 47,
    "characters": 298,
    "unique_words": 43
  },
  "average_lexical_density": 0.915,
  "top_terms": [
    {
      "term": "and",
      "count": 3
    }
  ],
  "details": [
    {
      "source": "sample_thoughts.txt",
      "word_count": 47,
      "char_count": 298,
      "unique_words": 43,
      "lexical_density": 0.915,
      "preview": "ZAZA watches local signals, learns from..."
    }
  ]
}
```

`generated_at` is also included at runtime as an ISO-8601 UTC timestamp.

## Development Notes

- Keep secrets out of the repository.
- Prefer small, reviewable branches.
- Add or update tests when behavior changes.
- Keep the engine usable without network access.

## Roadmap

- richer token normalization;
- optional JSONL ingestion;
- pluggable analyzers;
- CI checks for tests and formatting;
- contributor guide and issue templates.

## License

MIT License. See [LICENSE](LICENSE).
