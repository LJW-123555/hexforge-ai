# 部署到 Kali / Docker / WSL（Windows 主机只保留客户端连接器）

HexForge 由两部分组成：

- **HTTP API 服务**（`hexforge.server`，默认端口 `8899`）：负责实际调用外部安全工具；
- **MCP stdio 服务**（`hexforge.mcp_server`）：负责把 MCP 工具请求转发给 API。

部署到 Linux 环境后，Windows 不需要安装 Python 包或启动 HexForge 服务。Trae/Claude 的 `mcp.json` 里使用 `wsl.exe`、`docker exec -i` 或 `ssh` 作为命令，把远程/容器/WSL 里的 MCP stdio 进程接到客户端即可。这样 HexForge 的代码、API 和 MCP 都运行在目标环境内，本机只需要一个系统自带的客户端命令。

## 一、WSL 部署（推荐用于本机隔离）

要求：已安装 WSL2 和 Ubuntu 24.04（其它 Debian/Ubuntu 发行版同理）。以下操作均在 WSL 内执行。

### 1. 安装

如果仓库已经放在 Windows 磁盘，可直接把当前仓库传给安装脚本：

```powershell
wsl -d Ubuntu-24.04 -u root -- bash /mnt/f/path/to/hexforge-ai/deploy/wsl/install.sh /mnt/f/path/to/hexforge-ai
```

也可以在 WSL 内先克隆仓库再安装：

```powershell
wsl -d Ubuntu-24.04 -u root -- bash -lc "apt-get update && apt-get install -y git && rm -rf /opt/hexforge-src && git clone --depth 1 https://github.com/LJW-123555/hexforge-ai.git /opt/hexforge-src && bash /opt/hexforge-src/deploy/wsl/install.sh /opt/hexforge-src"
```

脚本会把 HexForge 安装到 `/opt/hexforge`，创建独立的 `/opt/hexforge/venv`，并安装：

- `/opt/hexforge/start-api.sh`：在 WSL 内后台启动 API；
- `/opt/hexforge/run-mcp.sh`：启动 MCP stdio，并在需要时自动启动 API；
- `/usr/local/bin/hexforge-mcp`：指向 `run-mcp.sh` 的快捷命令。

自定义端口：`HEXFORGE_PORT=8897 wsl -d Ubuntu-24.04 -u root -- bash .../install.sh ...`（安装时会写入启动脚本；不设置则使用 `8899`）。

> WSL 里已有旧服务占用 `8888` 时无需处理，HexForge 默认使用 `8899`。若 Windows 上之前启动过本地 HexForge，请先停止占用 `8899` 的本地 API 进程，避免端口冲突。
>
> `/health` 按命令名统计工具，未在当前 Linux 发行版安装的命令会显示为不可用。Postman、Insomnia 等桌面 GUI 应用和 Windows 专属工具不会出现在无桌面 WSL 中；可先用 `apt` 补装命令行工具，或使用 Kali 镜像获取更完整工具链。当前安装脚本在 Ubuntu 24.04 WSL 实测为 120/124（缺 Bulk Extractor、Insomnia、Postman、ScoutSuite），核心部署验证以 `status: healthy`、MCP 握手成功和工具列表非空为准。

### 2. 启动并验证 API（可选；Trae 第一次连接时也会自动启动）

```powershell
wsl -d Ubuntu-24.04 -u root -- /opt/hexforge/start-api.sh
wsl -d Ubuntu-24.04 -u root -- curl -s http://127.0.0.1:8899/health
```

### 3. Trae `mcp.json`

编辑 `%APPDATA%\Trae CN\User\mcp.json`（SOLO 用户对应 `%APPDATA%\TRAE SOLO CN\User\mcp.json`），把 `hexforge-ai` 条目替换为：

```json
{
  "mcpServers": {
    "hexforge-ai": {
      "command": "wsl.exe",
      "args": [
        "-d",
        "Ubuntu-24.04",
        "-u",
        "root",
        "--",
        "/opt/hexforge/run-mcp.sh"
      ],
      "description": "HexForge AI（运行在 WSL 内：API + MCP）",
      "timeout": 300
    }
  }
}
```

这样 Windows 端只调用 `wsl.exe`，HexForge 的 Python、API 和 MCP 都运行在 WSL 中。保存后在 Trae 中重新加载 MCP，或重开对话。

## 二、Docker 部署

镜像 `Dockerfile.kali` 基于 `kalilinux/kali-rolling`，构建时安装外部安全工具和 HexForge。

### 1. 构建并启动（Windows Docker Desktop / Linux Docker 均可）

```powershell
cd path\to\hexforge-ai
docker compose up -d --build
docker ps --filter name=hexforge
docker exec hexforge curl -fsS http://127.0.0.1:8899/health
```

也可以不用 Compose：

```powershell
docker build -f Dockerfile.kali -t hexforge-kali .
docker run -d --name hexforge --restart unless-stopped -p 127.0.0.1:8899:8899 hexforge-kali
```

### 2. Trae `mcp.json`

```json
{
  "mcpServers": {
    "hexforge-ai": {
      "command": "docker",
      "args": [
        "exec",
        "-i",
        "hexforge",
        "python3",
        "-m",
        "hexforge.mcp_server",
        "--server",
        "http://127.0.0.1:8899"
      ],
      "description": "HexForge AI（运行在 Docker 容器内）",
      "timeout": 300
    }
  }
}
```

`docker exec -i` 不分配 TTY，stdout 只承载 MCP JSON-RPC，适合 Trae/Claude 的 stdio 配置。

如果 Docker 引擎在另一台 Linux 主机上，可在本机 Docker CLI 使用 SSH 上下文：

```powershell
docker -H ssh://user@DOCKER_HOST exec -i hexforge python3 -m hexforge.mcp_server --server http://127.0.0.1:8899
```

对应的 `mcp.json`：

```json
{
  "command": "docker",
  "args": [
    "-H",
    "ssh://user@DOCKER_HOST",
    "exec",
    "-i",
    "hexforge",
    "python3",
    "-m",
    "hexforge.mcp_server",
    "--server",
    "http://127.0.0.1:8899"
  ]
}
```

容器内 API 监听 `8899`，`-p 127.0.0.1:8899:8899` 只把端口映射到本机回环地址；MCP 在容器内部直接访问 `127.0.0.1:8899`。

## 三、Kali Linux 虚拟机 / 裸机部署

要求：Kali Linux 可通过 SSH 访问，已安装 `git`/`curl`/`python3`。安装脚本负责复制代码、创建 `/opt/hexforge/venv`、安装包、注册 systemd 服务 `hexforge.service`，并创建 `/opt/hexforge/hexforge-mcp`。

### 1. 在 Kali 上安装

```bash
sudo apt-get update && sudo apt-get install -y git curl
git clone https://github.com/LJW-123555/hexforge-ai.git /opt/hexforge-src
sudo bash /opt/hexforge-src/deploy/kali/install.sh /opt/hexforge-src
```

脚本默认只部署 HexForge 本体；需要顺带安装/补齐 Kali 外部工具链时执行：

```bash
sudo HEXFORGE_INSTALL_TOOLS=1 bash /opt/hexforge-src/deploy/kali/install.sh /opt/hexforge-src
```

也可以跳过自动服务，直接手动启动：

```bash
sudo /opt/hexforge/start-api.sh
curl -s http://127.0.0.1:8899/health
```

### 2. 先配置 SSH 免密登录并接受 host key

在 Windows PowerShell 执行一次：

```powershell
ssh -i $env:USERPROFILE\.ssh\id_ed25519 kali@KALI_IP true
```

确保返回码为 0；`mcp.json` 中使用 `BatchMode=yes`，避免远程主机密钥提示阻塞 MCP 进程。

### 3. Trae `mcp.json`

```json
{
  "mcpServers": {
    "hexforge-ai": {
      "command": "ssh",
      "args": [
        "-i",
        "C:\\Users\\YOU\\.ssh\\id_ed25519",
        "-T",
        "-o",
        "BatchMode=yes",
        "kali@KALI_IP",
        "/opt/hexforge/hexforge-mcp"
      ],
      "description": "HexForge AI（运行在 Kali 虚拟机内）",
      "timeout": 300
    }
  }
}
```

把 `YOU`、`kali@KALI_IP` 和私钥路径替换成实际值。连接过程只通过 SSH stdio 转发 MCP；API 只需要在 Kali 本地 `127.0.0.1:8899` 可访问，不需要向公网暴露端口。

## 四、可选：MCP Streamable HTTP / SSE（客户端支持远程 URL 时）

`hexforge.mcp_server` 除默认 stdio 外，新增了远程传输模式：

```bash
# 在 WSL / Kali / 容器内执行
/opt/hexforge/venv/bin/python -m hexforge.mcp_server \
  --server http://127.0.0.1:8899 \
  --transport streamable-http \
  --host 127.0.0.1 \
  --port 8900
```

- Streamable HTTP 地址：`http://127.0.0.1:8900/mcp`
- SSE 模式：`--transport sse`（客户端支持 SSE 时使用，默认路径 `/sse`）
- 远程访问建议通过 SSH 隧道，而不是直接暴露端口：

```powershell
ssh -N -L 8900:127.0.0.1:8900 kali@KALI_IP
```

然后客户端连接 `http://127.0.0.1:8900/mcp`（或在支持远程 URL 的 Trae 版本中填写对应 URL）。对于只接受 stdio 的客户端（包括当前 Trae 的 `command/args` 配置方式），使用上面的 WSL/Docker/SSH stdio 方案即可。

## 五、三种部署方式对照

| 环境 | API 运行位置 | MCP 运行位置 | Windows 端命令 | 适用场景 |
|---|---|---|---|---|
| WSL | `/opt/hexforge`（WSL 内） | WSL（`run-mcp.sh`） | `wsl.exe` | 本机隔离，无需 Linux 虚拟机 |
| Docker | `hexforge` 容器 | 容器内 `docker exec -i` | `docker` | 可移植镜像、可放到远程 Docker 主机 |
| Kali VM | Kali systemd 服务 | Kali（SSH 启动 `hexforge-mcp`） | `ssh` | 远程 Kali 攻击机、工具链齐全 |

## 六、校验清单

1. `curl -s http://127.0.0.1:8899/health` 返回 `status: healthy`，并显示 `total_tools_available/total_tools_count`。
2. 在 Trae 的 MCP 面板确认 `hexforge-ai` 已连接且工具列表非空。
3. 用 `nmap_scan` 或 `server_health` 做一次最小调用测试。
4. 修改 `mcp.json` 前先备份；旧的 Windows 本地 `hexforge-ai` 启动器可以保留为备份条目，但只启用一个同名连接，避免工具重复。
