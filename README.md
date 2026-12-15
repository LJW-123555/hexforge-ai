# HexForge AI

**面向安全测试自动化的 HTTP API 服务端 + MCP 客户端，附完整工具源码索引。**

HexForge AI 提供完整的 HTTP 服务端、MCP 客户端与工具包装器，并把每一个 MCP 工具、每一条 Flask 路由的源代码单独提取成可直接查看的文件。

- **151 个 MCP 工具定义**（150 个唯一工具名；`httpx_probe` 在项目中有两次定义）
- **156 条 HTTP API 路由**（POST 139 / GET 16 / DELETE 1）
- **448 个函数、44 个类** 的核心服务端；**160 个函数、3 个类** 的 MCP 客户端
- **307 份逐工具/逐路由源码文件**：[`hexforge/sources/mcp_tools`](hexforge/sources/mcp_tools)（151）与 [`hexforge/sources/http_routes`](hexforge/sources/http_routes)（156）
- **可检索目录**：`hexforge catalog`、`hexforge show`、[`hexforge/data/catalog.json`](hexforge/data/catalog.json)

> 定位：这是完整可运行、可安装的实现，不是只包含“目录元数据”的壳项目。两个核心文件与全部提取源码都在仓库与安装包内。每个外部扫描器/工具仍需本机自行安装对应二进制或 Python 包。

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
