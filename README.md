# HexForge AI

[![GitHub stars](https://img.shields.io/github/stars/LJW-123555/hexforge-ai?style=social)](https://github.com/LJW-123555/hexforge-ai/stargazers)
[![CI](https://github.com/LJW-123555/hexforge-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/LJW-123555/hexforge-ai/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/LJW-123555/hexforge-ai)](https://github.com/LJW-123555/hexforge-ai/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776ab.svg)](pyproject.toml)

![HexForge AI](assets/banner.svg)

**把 AI Agent 变成可执行的安全测试工作台：150 个 MCP 工具 + 156 条 HTTP API 路由，一键部署到 WSL / Docker / Kali。**

[English](README.en.md) · [快速开始](#快速开始) · [部署指南](deploy/README.md) · [提交问题](https://github.com/LJW-123555/hexforge-ai/issues)

HexForge AI 提供完整的 HTTP 服务端、MCP 客户端与工具包装器，覆盖侦察、Web 安全、网络、云、取证、密码与逆向分析，并把每一个 MCP 工具、每一条 Flask 路由的源代码单独提取成可直接查看的文件。

- **150 个 MCP 工具**、**156 条 HTTP API 路由**（POST 139 / GET 16 / DELETE 1）
- **124 个唯一外部工具命令**的健康检查与真实依赖安装脚本（Windows / WSL / Kali）
- **307 份逐工具/逐路由源码文件**：[`hexforge/sources/mcp_tools`](hexforge/sources/mcp_tools)（151 定义）与 [`hexforge/sources/http_routes`](hexforge/sources/http_routes)（156）
- **可检索目录**：`hexforge catalog`、`hexforge show`、[`hexforge/data/catalog.json`](hexforge/data/catalog.json)
- **部署方式**：本地、WSL、Docker、Kali 虚拟机或远程 SSH；MCP 支持 stdio、SSE、streamable-http

> 定位：这是完整可运行、可安装的实现，不是只包含“目录元数据”的壳项目。外部扫描器/工具需要在目标运行环境中安装对应二进制或 Python 包——安装脚本已随仓库提供。如果这个项目对你有用，欢迎 Star、Fork 或提交 PR。

**适合谁：** 想把 AI Agent 接上真实安全工具链的工程师、做授权安全测试的团队、学习 MCP 与安全自动化的开发者。

## 快速开始

```powershell
git clone https://github.com/LJW-123555/hexforge-ai.git
cd hexforge-ai
python -m pip install -e .
python -m hexforge catalog --tools --limit 10
python -m hexforge show nmap_scan
python -m hexforge show /api/command
python -m unittest discover -s tests -v
```

启动 HTTP API 服务（默认 `0.0.0.0:8888`）：

```powershell
python -m hexforge server --port 8888
# 或安装后：
hexforge-server --port 8888
```

启动 MCP stdio 客户端（连接上面的 HTTP 服务）：

```powershell
python -m hexforge mcp --server http://127.0.0.1:8888
# 或安装后：
hexforge-mcp --server http://127.0.0.1:8888
```

安装到当前 Python：

```powershell
python -m pip install -e .
hexforge --version
```

作为 MCP server 配置到 Claude Desktop / Cursor / Cline / Trae 等：

```json
{
  "mcpServers": {
    "hexforge": {
      "command": "hexforge-mcp",
      "args": ["--server", "http://127.0.0.1:8888"]
    }
  }
}
```

## 部署到 Kali / Docker / WSL（Windows 端只保留连接器）

HexForge 的 API 和 MCP 可以完全运行在 Linux 环境中；Windows 本机只通过 `wsl.exe`、`docker exec -i` 或 `ssh` 启动远程 stdio 进程，无需在 Windows 安装 HexForge 或 Python 包：

- **WSL**：`wsl -d Ubuntu-24.04 -u root -- bash deploy/wsl/install.sh /path/to/hexforge-ai`，MCP 配置使用 `/opt/hexforge/run-mcp.sh`（自动启动 WSL 内 API）。
- **Docker**：`docker compose up -d --build`，MCP 配置使用 `docker exec -i hexforge python3 -m hexforge.mcp_server --server http://127.0.0.1:8899`。
- **Kali 虚拟机**：`sudo bash deploy/kali/install.sh /path/to/hexforge-ai` 安装 systemd 服务，MCP 配置使用 `ssh -T kali@KALI_IP /opt/hexforge/hexforge-mcp`。

完整的安装步骤、Trae `mcp.json` 示例、远程 Docker 主机/SSH 端口转发和 Streamable HTTP 模式见 **[deploy/README.md](deploy/README.md)**。`hexforge.mcp_server` 也新增 `--transport streamable-http|sse`、`--host`、`--port` 参数，适合支持远程 URL 的 MCP 客户端。

## 补全外部工具

HexForge 的服务端/MCP/源码索引本身可直接运行；实际检测依赖 PATH 中的外部工具。仓库提供 Windows 原生脚本、Windows/WSL 联动脚本与 Kali 脚本：

```powershell
# Windows：下载固定版本发行包并安装跨平台 Python CLI
python tools/install_windows.py --tools-dir "$env:USERPROFILE\.hexforge\bin"
$env:PATH = "$env:USERPROFILE\.hexforge\bin;$env:PATH"
$env:PATH = "$env:APPDATA\Python\Python312\Scripts;$env:PATH"
```

```bash
# 在 Ubuntu 24.04 WSL 内执行，然后回到 Windows 生成 .cmd 包装器
wsl -d Ubuntu-24.04 -u root -- bash /mnt/f/.../hexforge/tools/install_wsl.sh
wsl -d Ubuntu-24.04 -u root -- bash /mnt/f/.../hexforge/tools/install_wsl_extras.sh
powershell -ExecutionPolicy Bypass -File tools\sync_wsl_shims.ps1 -Distro Ubuntu-24.04
# 或使用 Kali Linux / 容器镜像
sudo bash tools/install_kali.sh
docker compose up -d --build
# 或手动构建/运行（API 端口 8899）：
docker build -f Dockerfile.kali -t hexforge-kali .
docker run -d --name hexforge -p 127.0.0.1:8899:8899 hexforge-kali
```

Windows 脚本安装 ProjectDiscovery 全家桶（nuclei、httpx、katana、subfinder、dnsx、naabu 等）、gobuster、ffuf、feroxbuster、dalfox、gau、waybackurls、anew、qsreplace、trivy、terrascan、amass、rustscan、x8、radare2、dirsearch、nmap、testdisk/photorec、nikto、hashcat 等；WSL 脚本补全 Linux 侧网络/无线/Web/取证/密码/Kubernetes/云工具、Python venv 包（fierce、autorecon、checkov、angr、volatility3、kube-hunter、ropper、ropgadget、pwntools、prowler、scoutsuite 等）、Ruby gems、theHarvester、spiderfoot、sherlock、xsser、recon-ng、nxc 等；`install_wsl_extras.sh` 再安装 Falco、Clair、Ghidra、ZAP、Metasploit、Kismet、Burp 和 Maltego。桌面应用 Postman、Insomnia、Bulk Extractor 通过同目录的启动器中转。`tools/` 还内置 5 个可直接运行的辅助 CLI（api-schema-analyzer、graphql-scanner、hash-identifier、have-i-been-pwned、jwt-analyzer），并对元工具（如 exploit-db→searchsploit、sleuthkit→fls、censys-cli→censys、shodan-cli→shodan）建立包装器。

Windows 工作站安装完成后 `/health` 为 124/124，全部 124 个唯一被跟踪命令都可被 `shutil.which` 发现（原 127 个分类条目含 3 个重复工具名，已去重）；Ubuntu 24.04 WSL 实测部署后为 120/124（差 Bulk Extractor、Insomnia、Postman、ScoutSuite：前三项依赖 snap 或桌面 GUI，ScoutSuite 为可选重型云审计依赖），API 与 MCP stdio 握手已实测。GUI 应用仍需 WSLg/桌面会话，Clair、Falco、Kismet 等服务器工具仍需配置或无线硬件后才能实际执行扫描。若本机已有其它服务占用 8888（例如旧 HexStrike），启动 HexForge 时改用 `--port 8899`，MCP 使用 `--server http://127.0.0.1:8899`。

启动服务后用 `curl -s http://127.0.0.1:8899/health` 查看 `total_tools_available` 与 `tools_status`。

## 常用命令

| 命令 | 作用 |
|---|---|
| `python -m hexforge catalog` | 打印数量统计 |
| `python -m hexforge catalog --tools --limit 20` | 列出 MCP 工具名称、端点与说明 |
| `python -m hexforge catalog --routes` | 列出 Flask 路由与处理函数 |
| `python -m hexforge catalog --json --tools --limit 10` | 机器可读 JSON（summary + 工具列表） |
| `python -m hexforge show nmap_scan` | 打印该 MCP 工具包装器源码 |
| `python -m hexforge show /api/command` | 打印该路由处理函数源码 |
| `python -m hexforge server --help` | 查看 HTTP 服务参数 |
| `python -m hexforge mcp --help` | 查看 MCP 客户端参数 |
| `python scripts/extract_sources.py` | 重新静态提取所有源码与文档索引 |

> `server` / `mcp` 是顶层快捷入口；安装后还可直接用 `hexforge-server`、`hexforge-mcp`。

## 工具源码在哪里

- MCP 工具包装器：`hexforge/sources/mcp_tools/NNN_<name>.py`（每个文件含 `@mcp.tool()` 装饰器与函数体，调用 `client.safe_post(...)` / `safe_get(...)`）
- HTTP 路由处理函数：`hexforge/sources/http_routes/NNN_<name>.py`（每个文件含 `@app.route(...)` 装饰器与处理函数）
- 运行期完整实现：`hexforge/server.py`（17295 行）与 `hexforge/mcp_server.py`（5470 行）
- 元数据目录：`hexforge/data/catalog.json`（每个条目的 `source_file`、起止行号、端点、参数/调用、描述）
- 全量索引文档：[docs/MCP_TOOLS.md](docs/MCP_TOOLS.md)、[docs/HTTP_ROUTES.md](docs/HTTP_ROUTES.md)、[docs/CORE_COMPONENTS.md](docs/CORE_COMPONENTS.md)
- 目录与文件用途说明见下节和 [docs/](docs/) 索引文档

### 工具端点构成

| 类型 | 数量 | 说明 |
|---|---:|---|
| 1 个 HTTP 端点的 MCP 工具 | 143 | 通过 `HexForgeClient.safe_get/safe_post` 转发到服务端路由 |
| 2 个 HTTP 端点的 MCP 工具 | 3 | 仪表盘/报告/评估类组合工具 |
| 3 个 HTTP 端点的 MCP 工具 | 1 | `ai_reconnaissance_workflow` |
| 无 HTTP 端点的本地策略工具 | 4 | `ai_generate_attack_suite`、`comprehensive_api_audit`、`threat_hunting_assistant`、`bugbounty_authentication_bypass_testing`，直接在本机组合/生成策略结果 |

## 源码索引导出方法

`scripts/extract_sources.py` 不导入 Flask/MCP 依赖，使用 `ast` 静态分析核心文件：

1. 遍历 `mcp_server.py` 中所有被 `@mcp.tool` 装饰的函数，记录函数名、签名、首次文档段落、起止行、HTTP 方法（把 `safe_post`/`safe_get` 以及 `check_health`/`execute_command` 归一为真实 HTTP 调用）与 f-string 端点；
2. 遍历 `server.py` 中所有 `@app.route` 函数，记录路由、方法列表、处理函数、文档与行号；
3. 按每个条目的 `line_start..line_end` 直接从源文件行切片写出逐工具/逐路由 `.py` 文件，确保每份文件的正文就是对应函数；
4. 生成 `catalog.json` 与三份 Markdown 索引。

兼容性注意：`burpsuite_scan` 包装器调用 `/api/tools/burpsuite`，但服务端实际注册的是 `/api/tools/burpsuite-alternative`；该差异在目录中标注，运行前可按需对齐。

## 项目结构

```
hexforge-ai/
├── hexforge/
│   ├── __init__.py            # 包版本与对外导出
│   ├── server.py              # 完整 Flask API 服务端实现
│   ├── mcp_server.py          # 完整 MCP 客户端实现
│   ├── catalog.py             # 目录查询与源码读取逻辑
│   ├── cli.py                 # hexforge 命令行入口
│   ├── server_entry.py        # hexforge-server 入口
│   ├── __main__.py            # python -m hexforge 入口
│   ├── data/catalog.json      # 151 工具 + 156 路由元数据
│   └── sources/
│       ├── mcp_tools/         # 151 份逐工具源码
│       └── http_routes/       # 156 份逐路由源码
├── scripts/extract_sources.py # 静态源码索引导出脚本
├── tools/
│   ├── install_windows.py     # Windows 工具下载/解压/CLI shim 脚本
│   ├── install_kali.sh        # Kali/WSL apt + pip 工具链脚本
│   └── README.md              # 工具补全与验证说明
├── deploy/
│   ├── README.md              # Kali / Docker / WSL 一体化部署指南
│   ├── wsl/install.sh         # WSL 内安装 API + MCP 启动器
│   ├── wsl/start-api.sh       # WSL 后台启动 API
│   ├── wsl/run-mcp.sh         # WSL MCP stdio 桥接
│   └── kali/install.sh        # Kali VM/裸机安装与 systemd 服务
├── docker-compose.yml         # Docker 部署
├── Dockerfile.kali            # 带 Kali 工具链的后端镜像
├── docs/
│   ├── MCP_TOOLS.md           # MCP 工具与端点索引
│   ├── HTTP_ROUTES.md         # HTTP 路由与处理函数索引
│   └── CORE_COMPONENTS.md     # 核心类与函数索引
├── tests/test_hexforge.py     # 纯标准库 unittest
├── requirements.txt           # 运行依赖
├── pyproject.toml             # 打包配置
└── LICENSE                    # MIT 许可
```

## 许可

MIT License，见 [LICENSE](LICENSE)。
