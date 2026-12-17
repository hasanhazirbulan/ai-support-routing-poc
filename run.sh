#!/bin/bash
set -eu
cd "$(dirname "$0")"
source .venv/bin/activate
python -m uvicorn api:app --host 127.0.0.1 --port 8000 &
api_pid=$!
trap 'kill "$api_pid" 2>/dev/null || true' EXIT
for i in {1..60}; do
    kill -0 "$api_pid" || exit 1
    if curl -fs http://127.0.0.1:8000/samples >/dev/null; then
        ALDER_LOCAL_API=http://127.0.0.1:8000 python -m streamlit run app.py --server.address 127.0.0.1 --server.headless true --browser.gatherUsageStats false
        exit
    fi
    sleep 1
done
echo 'API startup timed out' >&2
exit 1
