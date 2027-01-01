#!/usr/bin/env bash
# El Check de este repo: todas las pruebas deben pasar.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -t . -v
