#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "Setting up ZAZA Semantic Engine"
echo "No external Python dependencies are required."

python3 -m unittest discover -s tests
python3 -m src --input examples/input --output report.json

echo "Setup check complete."
