#!/usr/bin/env bash
# Start the HexForge HTTP API server in the background if it is not healthy.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV="${HEXFORGE_VENV:-$HERE/venv}"
PORT="${HEXFORGE_PORT:-@PORT@}"
BASE="http://127.0.0.1:${PORT}"

health_ok() {
  curl -fsS --max-time 15 "${BASE}/health" >/dev/null 2>&1
}

if health_ok; then
  exit 0
fi

LOG_DIR="${HOME:-/tmp}/.hexforge"
mkdir -p "${LOG_DIR}"
nohup "${VENV}/bin/python" -m hexforge.server --port "${PORT}" \
  >>"${LOG_DIR}/server.log" 2>&1 &
echo "$!" > "${LOG_DIR}/server.pid"

for _ in $(seq 1 60); do
  sleep 1
  if health_ok; then
    exit 0
  fi
done

echo "HexForge API did not answer at ${BASE}/health; see ${LOG_DIR}/server.log" >&2
exit 1
