#!/usr/bin/env bash
# Run the HexForge MCP stdio bridge inside WSL/Linux. The HTTP API is started
# on demand by start-api.sh. Installed as /opt/hexforge/run-mcp.sh.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV="${HEXFORGE_VENV:-$HERE/venv}"
PORT="${HEXFORGE_PORT:-@PORT@}"
BASE="http://127.0.0.1:${PORT}"

if ! curl -fsS --max-time 15 "${BASE}/health" >/dev/null 2>&1; then
  "${HERE}/start-api.sh"
fi

exec "${VENV}/bin/python" -m hexforge.mcp_server --server "${BASE}" "$@"
