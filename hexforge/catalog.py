"""Catalog and source-index helpers for HexForge AI tools."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).resolve().parent / "data" / "catalog.json"
REPO_ROOT = Path(__file__).resolve().parent.parent


def load_catalog() -> dict[str, Any]:
    """Load the generated tool/route catalog."""
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def summary() -> dict[str, Any]:
    """Return project metadata, counts, and HTTP method distribution."""
    cat = load_catalog()
    return {
        "project": cat["project"],
        "version": cat["version"],
        "counts": cat["counts"],
        "method_counts": cat["method_counts"],
    }


def list_tools(query: str | None = None, limit: int | None = None) -> list[dict[str, Any]]:
    """List MCP tool wrapper metadata, optionally filtered by name/endpoint/description."""
    tools = load_catalog()["mcp_tools"]
    if query:
        q = query.lower()
        tools = [
            t for t in tools
            if q in t["name"].lower()
            or q in (t.get("endpoint") or "").lower()
            or q in (t.get("description") or "").lower()
        ]
    if limit is not None:
        tools = tools[:limit]
    return tools


def list_routes(query: str | None = None, limit: int | None = None) -> list[dict[str, Any]]:
    """List Flask route metadata, optionally filtered by route/handler/description."""
    routes = load_catalog()["http_routes"]
    if query:
        q = query.lower()
        routes = [
            r for r in routes
            if q in (r.get("route") or "").lower()
            or q in (r.get("handler") or "").lower()
            or q in (r.get("description") or "").lower()
        ]
    if limit is not None:
        routes = routes[:limit]
    return routes


def get_tool(name: str) -> dict[str, Any] | None:
    """Find an MCP tool by exact name (first match for duplicated names)."""
    name_l = name.lower()
    for tool in load_catalog()["mcp_tools"]:
        if tool["name"].lower() == name_l:
            return tool
    return None


def get_tools(name: str) -> list[dict[str, Any]]:
    """Return every MCP tool definition with this exact name (duplicates included)."""
    name_l = name.lower()
    return [t for t in load_catalog()["mcp_tools"] if t["name"].lower() == name_l]


def get_route(path: str) -> dict[str, Any] | None:
    """Find a route by exact path or handler name."""
    p = path.lower()
    for route in load_catalog()["http_routes"]:
        if (route.get("route") or "").lower() == p or (route.get("handler") or "").lower() == p:
            return route
    return None


def read_source(entry: dict[str, Any]) -> str:
    """Read an extracted source file referenced by a catalog entry."""
    rel = entry.get("source_file")
    if not rel:
        raise FileNotFoundError("catalog entry has no source_file")
    path = (REPO_ROOT / rel).resolve()
    if not path.is_file():
        raise FileNotFoundError(f"extracted source not found: {path}")
    return path.read_text(encoding="utf-8")
