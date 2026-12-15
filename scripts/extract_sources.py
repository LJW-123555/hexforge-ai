#!/usr/bin/env python3
"""Extract per-tool and per-route source references for HexForge AI.

This is a static AST extractor. It does not import Flask or MCP dependencies.
It reads the renamed core files in hexforge/ and writes:

  - hexforge/data/catalog.json       machine-readable catalog
  - hexforge/sources/mcp_tools/NNN_<name>.py   one file per @mcp.tool wrapper
  - hexforge/sources/http_routes/NNN_<name>.py one file per @app.route handler
  - docs/MCP_TOOLS.md                index of all MCP tool wrappers
  - docs/HTTP_ROUTES.md              index of all Flask routes
  - docs/CORE_COMPONENTS.md          top-level class/function index

The extracted files are reference extracts. The runtime implementations
remain hexforge/mcp_server.py and hexforge/server.py.
"""

from __future__ import annotations

import ast
import json
import textwrap
import time
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "hexforge"
MCP_FILE = PKG / "mcp_server.py"
SERVER_FILE = PKG / "server.py"
CATALOG_FILE = PKG / "data" / "catalog.json"




def _first_paragraph(doc: str | None) -> str:
    if not doc:
        return ""
    out: list[str] = []
    for raw in doc.strip().splitlines():
        line = raw.strip()
        if not line:
            if out:
                break
            continue
        out.append(line)
    return " ".join(out)


def _clean_desc(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def _endpoint_arg(node: ast.AST) -> str | None:
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return "/" + node.value.lstrip("/")
    if isinstance(node, ast.JoinedStr):
        parts = []
        for value in node.values:
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                parts.append(value.value)
            elif isinstance(value, ast.FormattedValue):
                parts.append("{" + ast.unparse(value.value) + "}")
        return "/" + "".join(parts).lstrip("/")
    return None


def _extract_client_calls(node: ast.AST) -> list[dict[str, str]]:
    """Return real HTTP client calls, including f-string endpoint templates."""
    calls: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for x in ast.walk(node):
        if not isinstance(x, ast.Call) or not isinstance(x.func, ast.Attribute):
            continue
        attr = x.func.attr
        if attr in ("safe_post", "safe_get"):
            if not x.args:
                continue
            ep = _endpoint_arg(x.args[0])
            if ep is None:
                continue
            method = attr
        elif attr == "check_health":
            ep, method = "/health", "safe_get"
        elif attr == "execute_command":
            ep, method = "/api/command", "safe_post"
        else:
            continue
        key = (method, ep)
        if key not in seen:
            seen.add(key)
            calls.append({"method": method, "endpoint": ep})
    return calls


def _slice_source(lines: list[str], start: int, end: int, indent: int) -> str:
    chunk = lines[start - 1:end]
    if indent:
        prefix = " " * indent
        chunk = [ln[indent:] if ln.startswith(prefix) else ln for ln in chunk]
    return "\n".join(chunk) + "\n"


def _write_docs(catalog: dict[str, Any]) -> None:
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    tools = catalog["mcp_tools"]
    routes = catalog["http_routes"]
    unique_tools = len({t["name"] for t in tools})

    lines = [
        "# MCP tool source index",
        "",
        f"HexForge AI defines **{len(tools)} MCP tool wrappers** ({unique_tools} unique names; "
        "the catalog records two `httpx_probe` definitions). Each link points to the extracted "
        "wrapper source; the active runtime implementation is "
        "[`hexforge/mcp_server.py`](../hexforge/mcp_server.py).",
        "",
        "| # | Tool | HTTP endpoint | Description | Source |",
        "|---:|---|---|---|---|",
    ]
    for i, t in enumerate(tools, 1):
        lines.append(
            f"| {i} | `{t['name']}` | `{t['endpoint'] or '-'}` | "
            f"{_clean_desc(t.get('description', ''))[:180]} | "
            f"[{Path(t['source_file']).name}](../{t['source_file']}) |"
        )
    (docs / "MCP_TOOLS.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    lines = [
        "# HTTP route source index",
        "",
        f"HexForge AI defines **{len(routes)} Flask routes** in "
        "[`hexforge/server.py`](../hexforge/server.py). Every handler's extracted source is linked below.",
        "",
        "| # | Methods | Route | Handler | Description | Source |",
        "|---:|---|---|---|---|---|",
    ]
    for i, r in enumerate(routes, 1):
        lines.append(
            f"| {i} | {', '.join(r['methods'])} | `{r['route']}` | `{r['handler']}` | "
            f"{_clean_desc(r.get('description', ''))[:140]} | "
            f"[{Path(r['source_file']).name}](../{r['source_file']}) |"
        )
    (docs / "HTTP_ROUTES.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

    lines = [
        "# Core components",
        "",
        "Shared engines and helper functions live in `hexforge/server.py`; the MCP client is in "
        "`hexforge/mcp_server.py`. The tables below index every top-level component.",
        "",
        "## Server (`hexforge/server.py`)",
        "",
        "| Kind | Name | Lines | Summary |",
        "|---|---|---|---|",
    ]
    for c in catalog["server_components"]:
        lines.append(
            f"| {c['kind']} | `{c['name']}` | {c['line_start']}–{c['line_end']} | "
            f"{_clean_desc(c.get('summary', ''))[:220]} |"
        )
    lines += [
        "",
        "## MCP client (`hexforge/mcp_server.py`)",
        "",
        "| Kind | Name | Lines | Summary |",
        "|---|---|---|---|",
    ]
    for c in catalog["mcp_components"]:
        lines.append(
            f"| {c['kind']} | `{c['name']}` | {c['line_start']}–{c['line_end']} | "
            f"{_clean_desc(c.get('summary', ''))[:220]} |"
        )
    (docs / "CORE_COMPONENTS.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    mcp_src = MCP_FILE.read_text(encoding="utf-8")
    server_src = SERVER_FILE.read_text(encoding="utf-8")
    mcp_lines = mcp_src.splitlines()
    server_lines = server_src.splitlines()
    mcp_tree = ast.parse(mcp_src)
    server_tree = ast.parse(server_src)

    mcp_dir = PKG / "sources" / "mcp_tools"
    route_dir = PKG / "sources" / "http_routes"
    mcp_dir.mkdir(parents=True, exist_ok=True)
    route_dir.mkdir(parents=True, exist_ok=True)

    tools: list[dict[str, Any]] = []
    for node in ast.walk(mcp_tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        is_tool = any(
            (isinstance(d, ast.Call) and ast.unparse(d.func) == "mcp.tool")
            or ast.unparse(d) == "mcp.tool"
            for d in node.decorator_list
        )
        if not is_tool:
            continue
        start = min([node.lineno] + [getattr(d, "lineno", node.lineno) for d in node.decorator_list])
        end = getattr(node, "end_lineno", node.lineno)
        calls = _extract_client_calls(node)
        primary = calls[0] if calls else None
        tools.append(
            {
                "name": node.name,
                "signature": mcp_lines[node.lineno - 1].strip(),
                "description": _first_paragraph(ast.get_docstring(node)),
                "line_start": start,
                "line_end": end,
                "http_method": ("POST" if primary["method"] == "safe_post" else "GET") if primary else None,
                "endpoint": primary["endpoint"] if primary else None,
                "endpoint_calls": calls,
                "_indent": node.col_offset,
            }
        )

    for idx, t in enumerate(tools, 1):
        fname = f"{idx:03d}_{t['name']}.py"
        t["source_file"] = f"hexforge/sources/mcp_tools/{fname}"
        body = _slice_source(mcp_lines, t["line_start"], t["line_end"], t.pop("_indent"))
        header = (
            "# HexForge AI — extracted MCP tool wrapper source\n"
            f"# Tool: {t['name']}\n"
            f"# HTTP endpoint: {t['endpoint']}\n"
            f"# Source lines: {t['line_start']}-{t['line_end']} in hexforge/mcp_server.py\n"
            "# Reference extract; active runtime implementation is hexforge/mcp_server.py.\n\n"
        )
        (mcp_dir / fname).write_text(header + body, encoding="utf-8", newline="\n")

    routes: list[dict[str, Any]] = []
    for node in ast.walk(server_tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        matched = False
        for d in node.decorator_list:
            if isinstance(d, ast.Call) and ast.unparse(d.func) == "app.route":
                matched = True
                path = ast.literal_eval(d.args[0]) if d.args else None
                methods = ["GET"]
                for kw in d.keywords:
                    if kw.arg == "methods":
                        methods = list(ast.literal_eval(kw.value))
                start = min([node.lineno] + [getattr(x, "lineno", node.lineno) for x in node.decorator_list])
                end = getattr(node, "end_lineno", node.lineno)
                routes.append(
                    {
                        "route": path,
                        "methods": methods,
                        "handler": node.name,
                        "description": _first_paragraph(ast.get_docstring(node)),
                        "line_start": start,
                        "line_end": end,
                        "_indent": node.col_offset,
                    }
                )
                break
        if matched:
            continue

    for idx, r in enumerate(routes, 1):
        fname = f"{idx:03d}_{r['handler']}.py"
        r["source_file"] = f"hexforge/sources/http_routes/{fname}"
        body = _slice_source(server_lines, r["line_start"], r["line_end"], r.pop("_indent"))
        header = (
            "# HexForge AI — extracted Flask route handler source\n"
            f"# Route: {'/'.join(r['methods'])} {r['route']}\n"
            f"# Handler: {r['handler']}\n"
            f"# Source lines: {r['line_start']}-{r['line_end']} in hexforge/server.py\n"
            "# Reference extract; active runtime implementation is hexforge/server.py.\n\n"
        )
        (route_dir / fname).write_text(header + body, encoding="utf-8", newline="\n")

    def top_components(tree: ast.Module) -> list[dict[str, Any]]:
        out = []
        for node in tree.body:
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                kind = "class" if isinstance(node, ast.ClassDef) else "function"
                out.append(
                    {
                        "kind": kind,
                        "name": node.name,
                        "line_start": node.lineno,
                        "line_end": getattr(node, "end_lineno", node.lineno),
                        "summary": _first_paragraph(ast.get_docstring(node))[:300],
                    }
                )
        return out

    def all_counts(tree: ast.Module) -> dict[str, int]:
        funcs = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
        classes = [n for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
        return {"functions": len(funcs), "classes": len(classes)}

    server_components = top_components(server_tree)
    mcp_components = top_components(mcp_tree)
    catalog = {
        "project": "HexForge AI",
        "version": "1.0.0",
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "counts": {
            "mcp_tool_definitions": len(tools),
            "mcp_tool_unique_names": len({t["name"] for t in tools}),
            "http_routes": len(routes),
            "server_classes": sum(1 for c in server_components if c["kind"] == "class"),
            "server_functions": sum(1 for c in server_components if c["kind"] == "function"),
            "mcp_classes": sum(1 for c in mcp_components if c["kind"] == "class"),
            "mcp_functions": sum(1 for c in mcp_components if c["kind"] == "function"),
            "server_all_functions": all_counts(server_tree)["functions"],
            "server_all_classes": all_counts(server_tree)["classes"],
            "mcp_all_functions": all_counts(mcp_tree)["functions"],
            "mcp_all_classes": all_counts(mcp_tree)["classes"],
        },
        "method_counts": {
            m: sum(1 for r in routes if m in r["methods"])
            for m in ("GET", "POST", "DELETE", "PUT", "PATCH")
        },
        "mcp_tools": tools,
        "http_routes": routes,
        "server_components": server_components,
        "mcp_components": mcp_components,
    }
    CATALOG_FILE.parent.mkdir(exist_ok=True)
    CATALOG_FILE.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    _write_docs(catalog)
    print(json.dumps({"counts": catalog["counts"], "method_counts": catalog["method_counts"]}, indent=2))


if __name__ == "__main__":
    main()
