# HexForge AI

[![GitHub stars](https://img.shields.io/github/stars/LJW-123555/hexforge-ai?style=social)](https://github.com/LJW-123555/hexforge-ai/stargazers)
[![CI](https://github.com/LJW-123555/hexforge-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/LJW-123555/hexforge-ai/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/LJW-123555/hexforge-ai)](https://github.com/LJW-123555/hexforge-ai/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![HexForge AI](assets/banner.svg)

**Turn AI agents into a hands-on security automation workbench: 150 MCP tools, 156 HTTP API routes, deployable to WSL, Docker, or Kali.**

[中文](README.md) · [Quick start](#quick-start) · [Deployment guide](deploy/README.md) · [Issues](https://github.com/LJW-123555/hexforge-ai/issues)

HexForge AI ships a complete Flask HTTP API server, a FastMCP stdio/HTTP client, and tool wrappers for reconnaissance, web testing, network/cloud checks, forensics, password auditing, and reverse engineering. Every MCP tool definition and every Flask route is also extracted into a browsable source file, so you can audit or extend the automation instead of treating it as a black box.

## Highlights

- **150 MCP tools** and **156 HTTP routes** (139 POST / 16 GET / 1 DELETE).
- Health checks for **124 unique external commands**, with real dependency installers for Windows, WSL, and Kali.
- **307 extracted source files**: `hexforge/sources/mcp_tools` and `hexforge/sources/http_routes`, plus searchable metadata in `hexforge/data/catalog.json`.
- **Deploy anywhere Linux runs**: WSL, Docker, Kali VM, or a remote host over SSH. Windows only needs `wsl.exe`, `docker`, or `ssh` as an MCP connector.
- **MCP transports**: stdio, SSE, and streamable HTTP.

## Quick start

```bash
git clone https://github.com/LJW-123555/hexforge-ai.git
cd hexforge-ai
python -m pip install -e .
python -m hexforge catalog --tools --limit 10
python -m hexforge show nmap_scan
python -m hexforge show /api/command
python -m unittest discover -s tests -v
```

Run the API server (default `0.0.0.0:8888`):

```bash
python -m hexforge server --port 8899
hexforge-server --port 8899
```

Run the MCP stdio client against it:

```bash
python -m hexforge mcp --server http://127.0.0.1:8899
hexforge-mcp --server http://127.0.0.1:8899
```

MCP configuration for Claude Desktop, Cursor, Cline, Trae, and other MCP clients:

```json
{
  "mcpServers": {
    "hexforge": {
      "command": "hexforge-mcp",
      "args": ["--server", "http://127.0.0.1:8899"]
    }
  }
}
```

## Deploy to WSL / Docker / Kali

The API and MCP server run entirely inside the Linux environment:

- **WSL**: `wsl -d Ubuntu-24.04 -u root -- bash deploy/wsl/install.sh /path/to/hexforge-ai`; point Trae/Claude at `/opt/hexforge/run-mcp.sh`.
- **Docker**: `docker compose up -d --build`; attach with `docker exec -i hexforge python3 -m hexforge.mcp_server --server http://127.0.0.1:8899`.
- **Kali VM**: `sudo bash deploy/kali/install.sh /path/to/hexforge-ai`; attach over SSH with `ssh -T kali@KALI_IP /opt/hexforge/hexforge-mcp`.

See **[deploy/README.md](deploy/README.md)** for full copy-paste `mcp.json` examples, remote Docker contexts, SSH tunnels, and streamable-HTTP mode.

## Install external tools

HexForge orchestrates tools; it does not bundle every scanner binary. The repository includes installers:

```powershell
# Windows native installers
python tools/install_windows.py --tools-dir "$env:USERPROFILE\.hexforge\bin"
```

```bash
# WSL / Kali / Debian-like Linux
sudo bash tools/install_wsl.sh
sudo bash tools/install_kali.sh
```

The reference Windows workstation reaches **124/124** tracked commands. A fresh Ubuntu 24.04 WSL deployment tested with `deploy/wsl/install.sh` reaches **120/124**; the remaining entries are desktop GUI apps (`postman`, `insomnia`), `bulk-extractor`, and the heavier optional `scout-suite` dependency. Server tools such as Clair, Falco, and Kismet still need their normal configuration or hardware to execute scans.

## Repository layout

```text
hexforge/
├── hexforge/
│   ├── server.py          # Flask API server and tool orchestration
│   ├── mcp_server.py      # FastMCP client with 150 tools
│   ├── cli.py             # hexforge catalog / show / server / mcp
│   ├── catalog.py         # source index loader
│   └── sources/           # extracted tool and route source files
├── tools/                 # Windows/WSL/Kali installers and helper CLIs
├── deploy/                # WSL, Docker, and Kali deployment scripts/docs
├── docker-compose.yml
├── Dockerfile.kali
└── tests/
```

## License

MIT — see [LICENSE](LICENSE).
