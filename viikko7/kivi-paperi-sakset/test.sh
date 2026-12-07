#!/usr/bin/env bash
# Ajaa kaikki testit yhdellä komennolla: ajaa pytest-yksikkötestit, käynnistää
# sovelluksen ja ajaa Robot Framework -testit selaimella. Toimii macOS:llä ja Linuxilla.
#
# Käyttö: ./test.sh
# Testisovellus käyttää oletuksena porttia 5002, jotta testit voi ajaa
# run.sh:lla käynnistetyn sovelluksen (5001) rinnalla. Portin voi vaihtaa
# PORT-ympäristömuuttujalla (ei 5000, joka on Macissa varattu).
# SKIP_BROWSER_INSTALL=1 ohittaa testiselaimen asennuksen.
set -euo pipefail

cd "$(dirname "$0")"

if ! command -v uv >/dev/null 2>&1; then
    echo "uv tarvitaan: https://docs.astral.sh/uv/getting-started/installation/" >&2
    exit 1
fi

# toisen projektin virtuaaliympäristö ei saa sotkea uv:tä
unset VIRTUAL_ENV

export PORT="${PORT:-5002}"
url="http://127.0.0.1:$PORT"

echo "Asennetaan riippuvuudet..."
uv sync --quiet

# curl palauttaa 7, jos porttiin ei saa yhteyttä eli se on vapaa
port_check=0
curl -s -m 2 -o /dev/null "$url" || port_check=$?
if [ "$port_check" != 7 ]; then
    echo "Portti $PORT on jo käytössä. Pysäytä käynnissä oleva sovellus tai aseta PORT." >&2
    exit 1
fi

echo "Ajetaan yksikkötestit..."
uv run pytest

if [ -z "${SKIP_BROWSER_INSTALL:-}" ]; then
    echo "Asennetaan testiselain (ladataan vain ensimmäisellä kerralla)..."
    uv run rfbrowser install chromium
fi

echo "Käynnistetään sovellus..."
.venv/bin/python src/web.py > robot_server.log 2>&1 &
server_pid=$!

stop_server() {
    kill "$server_pid" 2>/dev/null || true
    wait "$server_pid" 2>/dev/null || true
}
trap stop_server EXIT

for _ in $(seq 1 30); do
    if [ "$(curl -s -m 2 -o /dev/null -w '%{http_code}' "$url/")" = "200" ]; then
        break
    fi
    if ! kill -0 "$server_pid" 2>/dev/null; then
        echo "Sovellus ei käynnistynyt:" >&2
        cat robot_server.log >&2
        exit 1
    fi
    sleep 1
done

if [ "$(curl -s -m 2 -o /dev/null -w '%{http_code}' "$url/")" != "200" ]; then
    echo "Sovellus ei vastannut osoitteessa $url" >&2
    cat robot_server.log >&2
    exit 1
fi

echo "Ajetaan Robot Framework -testit..."
uv run robot --variable HEADLESS:true --variable "SERVER:127.0.0.1:$PORT" src/story_tests
