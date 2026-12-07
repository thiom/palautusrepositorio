#!/usr/bin/env bash
# Käynnistää kivi-paperi-sakset-web-sovelluksen yhdellä komennolla.
# Asentaa riippuvuudet tarvittaessa. Toimii macOS:llä ja Linuxilla.
#
# Käyttö: ./run.sh
# Portin voi vaihtaa PORT-ympäristömuuttujalla (oletus 5001, koska 5000 on
# Macissa varattu).
set -euo pipefail

cd "$(dirname "$0")"

if ! command -v uv >/dev/null 2>&1; then
    echo "uv tarvitaan: https://docs.astral.sh/uv/getting-started/installation/" >&2
    exit 1
fi

# toisen projektin virtuaaliympäristö ei saa sotkea uv:tä
unset VIRTUAL_ENV

echo "Asennetaan riippuvuudet..."
uv sync --quiet

echo "Käynnistetään osoitteessa http://localhost:${PORT:-5001}"
exec uv run python src/web.py
