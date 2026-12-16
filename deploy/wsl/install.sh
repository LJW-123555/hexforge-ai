#!/usr/bin/env bash
# Install HexForge inside a WSL Linux distro (Ubuntu/Debian). The Windows host
# only needs wsl.exe; Python, the API server and the MCP server run in WSL.
#
# Usage (inside WSL as root):
#   bash deploy/wsl/install.sh /path/to/hexforge-ai
# Environment overrides:
#   HEXFORGE_DIR=/opt/hexforge HEXFORGE_PORT=8899
set -euo pipefail

if [ "$(id -u)" -ne 0 ]; then
  echo "Run as root: wsl -d Ubuntu-24.04 -u root -- bash deploy/wsl/install.sh [source-dir]" >&2
  exit 1
fi

SRC="${1:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)}"
DEST="${HEXFORGE_DIR:-/opt/hexforge}"
PORT="${HEXFORGE_PORT:-8899}"
VENV="${HEXFORGE_VENV:-${DEST}/venv}"

export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y --no-install-recommends python3 python3-venv python3-pip curl ca-certificates golang-go >/dev/null

mkdir -p "${DEST}"
if [ "$(readlink -f "${SRC}")" != "$(readlink -f "${DEST}")" ]; then
  tar -C "${SRC}" \
    --exclude=.git --exclude='*/__pycache__' --exclude='__pycache__' \
    --exclude=.venv --exclude=venv --exclude=dist --exclude=build \
    --exclude='*.egg-info' --exclude='*.log' --exclude='.pytest_cache' \
    -cf - . | tar -C "${DEST}" -xf -
fi

if [ ! -x "${VENV}/bin/python" ]; then
  python3 -m venv "${VENV}"
fi
"${VENV}/bin/python" -m pip install --upgrade pip setuptools wheel --disable-pip-version-check
"${VENV}/bin/python" -m pip install --no-cache-dir --disable-pip-version-check "${DEST}"

install -m 0755 "${DEST}/deploy/wsl/run-mcp.sh" "${DEST}/run-mcp.sh"
install -m 0755 "${DEST}/deploy/wsl/start-api.sh" "${DEST}/start-api.sh"
sed -i "s/@PORT@/${PORT}/g" "${DEST}/run-mcp.sh" "${DEST}/start-api.sh"
ln -sf "${DEST}/run-mcp.sh" /usr/local/bin/hexforge-mcp

# Bundled stdlib analyzers: expose as commands required by /health.
install -m 0755 "${DEST}/tools/api_schema_analyzer.py" /usr/local/bin/api-schema-analyzer
install -m 0755 "${DEST}/tools/graphql_scanner.py" /usr/local/bin/graphql-scanner
install -m 0755 "${DEST}/tools/hash_identifier.py" /usr/local/bin/hash-identifier
install -m 0755 "${DEST}/tools/have_i_been_pwned.py" /usr/local/bin/have-i-been-pwned
install -m 0755 "${DEST}/tools/jwt_analyzer.py" /usr/local/bin/jwt-analyzer

# Lightweight Python CLIs; keep failure non-fatal so a slow mirror does not
# break the whole deployment.
if "${VENV}/bin/python" -m pip install --no-cache-dir --disable-pip-version-check \
    wafw00f uro httpie shodan censys; then
  for name in wafw00f uro http httpie shodan censys; do
    [ -x "${VENV}/bin/${name}" ] && ln -sf "${VENV}/bin/${name}" "/usr/local/bin/${name}"
  done
  [ -x "${VENV}/bin/http" ] && ln -sf "${VENV}/bin/http" /usr/local/bin/httpie
  [ -x "${VENV}/bin/shodan" ] && ln -sf "${VENV}/bin/shodan" /usr/local/bin/shodan-cli
  [ -x "${VENV}/bin/censys" ] && ln -sf "${VENV}/bin/censys" /usr/local/bin/censys-cli
fi

# Lightweight Go tools and single-binary Linux tools (x86_64). Failures are
# non-fatal: the API/MCP deployment still works, /health simply reports them
# as unavailable.
if [ "$(uname -m)" = "x86_64" ]; then
  mkdir -p /tmp/hexforge-dl
  (
    set -e
    cd /tmp/hexforge-dl
    curl -fsSL --retry 2 --connect-timeout 15 --max-time 240 -o trivy.tgz \
      https://github.com/aquasecurity/trivy/releases/download/v0.77.0/trivy_0.77.0_Linux-64bit.tar.gz
    tar -xzf trivy.tgz -C /usr/local/bin trivy
    chmod +x /usr/local/bin/trivy
    curl -fsSL --retry 2 --connect-timeout 15 --max-time 240 -o terrascan.tgz \
      https://github.com/tenable/terrascan/releases/download/v1.19.9/terrascan_1.19.9_Linux_x86_64.tar.gz
    tar -xzf terrascan.tgz -C /usr/local/bin terrascan
    chmod +x /usr/local/bin/terrascan
    curl -fsSL --retry 2 --connect-timeout 15 --max-time 240 -o amass.tgz \
      https://github.com/owasp-amass/amass/releases/download/v5.1.3/amass_linux_amd64.tar.gz
    rm -rf /tmp/hexforge-dl/amass && mkdir -p /tmp/hexforge-dl/amass
    tar -xzf amass.tgz -C /tmp/hexforge-dl/amass
    find /tmp/hexforge-dl/amass -type f -name amass -exec install -m 0755 {} /usr/local/bin/amass \;
    curl -fsSL --retry 2 --connect-timeout 15 --max-time 120 -o x8.gz \
      https://github.com/Sh1Yo/x8/releases/download/v4.3.0/x86_64-linux-x8.gz
    gzip -dc x8.gz > /usr/local/bin/x8
    chmod +x /usr/local/bin/x8
  ) || true
fi
if command -v go >/dev/null 2>&1; then
  (export GOBIN=/usr/local/bin GOPROXY="${GOPROXY:-https://proxy.golang.org,direct}"
   go install github.com/tomnomnom/anew@latest &&
   go install github.com/tomnomnom/qsreplace@latest) || true
fi

# Optional tool aliases that match the health-check command names when the
# underlying real commands are present.
[ -x /usr/bin/fls ] && ln -sf /usr/bin/fls /usr/local/bin/sleuthkit
[ -x /usr/local/bin/searchsploit ] && ln -sf /usr/local/bin/searchsploit /usr/local/bin/exploit-db
[ -x /usr/local/bin/one_gadget ] && ln -sf /usr/local/bin/one_gadget /usr/local/bin/one-gadget

echo "HexForge installed in ${DEST} (API port ${PORT}, venv ${VENV})."
echo "Start/verify API with:"
echo "  ${DEST}/start-api.sh   # start API in the background"
echo "  curl -s http://127.0.0.1:${PORT}/health"
echo "MCP stdio launcher: ${DEST}/run-mcp.sh"
