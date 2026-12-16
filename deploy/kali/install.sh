#!/usr/bin/env bash
# Install HexForge on Kali Linux (VM, bare metal, or Kali WSL).
# Usage:
#   sudo bash deploy/kali/install.sh /path/to/hexforge-ai
# Optional full external toolchain (long-running):
#   sudo HEXFORGE_INSTALL_TOOLS=1 bash deploy/kali/install.sh /path/to/hexforge-ai
set -euo pipefail

if [ "$(id -u)" -ne 0 ]; then
  echo "Run as root: sudo bash deploy/kali/install.sh [source-dir]" >&2
  exit 1
fi

SRC="${1:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
DEST="${HEXFORGE_DIR:-/opt/hexforge}"
PORT="${HEXFORGE_PORT:-8899}"
VENV="${HEXFORGE_VENV:-${DEST}/venv}"

export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y --no-install-recommends python3 python3-venv python3-pip curl ca-certificates >/dev/null

mkdir -p "${DEST}"
if [ "$(readlink -f "${SRC}")" != "$(readlink -f "${DEST}")" ]; then
  tar -C "${SRC}" \
    --exclude=.git --exclude='*/__pycache__' --exclude='__pycache__' \
    --exclude=.venv --exclude=venv --exclude=dist --exclude=build \
    --exclude='*.egg-info' --exclude='*.log' --exclude='.pytest_cache' \
    -cf - . | tar -C "${DEST}" -xf -
fi

if [ "${HEXFORGE_INSTALL_TOOLS:-0}" = "1" ]; then
  bash "${DEST}/tools/install_kali.sh"
fi

if [ ! -x "${VENV}/bin/python" ]; then
  python3 -m venv "${VENV}"
fi
"${VENV}/bin/python" -m pip install --upgrade pip setuptools wheel --disable-pip-version-check
"${VENV}/bin/python" -m pip install --no-cache-dir --disable-pip-version-check "${DEST}"

install -m 0755 "${DEST}/deploy/wsl/run-mcp.sh" "${DEST}/hexforge-mcp"
install -m 0755 "${DEST}/deploy/wsl/start-api.sh" "${DEST}/start-api.sh"
sed -i "s/@PORT@/${PORT}/g" "${DEST}/hexforge-mcp" "${DEST}/start-api.sh"
ln -sf "${DEST}/hexforge-mcp" /usr/local/bin/hexforge-mcp

if command -v systemctl >/dev/null 2>&1 && [ -d /run/systemd/system ]; then
  cat > /etc/systemd/system/hexforge.service <<EOF
[Unit]
Description=HexForge AI API server
After=network-online.target
Wants=network-online.target

[Service]
Type=simple
WorkingDirectory=${DEST}
Environment=PYTHONUNBUFFERED=1
ExecStart=${VENV}/bin/python -m hexforge.server --port ${PORT}
Restart=on-failure
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF
  systemctl daemon-reload
  systemctl enable --now hexforge.service
  for _ in $(seq 1 30); do
    if curl -fsS --max-time 15 "http://127.0.0.1:${PORT}/health" >/dev/null 2>&1; then
      break
    fi
    sleep 1
  done
  echo "HexForge API service installed: systemctl status hexforge"
else
  echo "systemd not detected; /opt/hexforge/hexforge-mcp starts the API on demand."
fi

echo "Verify API: curl -s http://127.0.0.1:${PORT}/health"
echo "MCP stdio launcher for SSH clients: /opt/hexforge/hexforge-mcp (also /usr/local/bin/hexforge-mcp)"
