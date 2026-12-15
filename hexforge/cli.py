"""Command line entry point for HexForge AI."""

from __future__ import annotations

import argparse
import json
import sys
from typing import Sequence

from . import __version__
from . import catalog


def _cmd_catalog(args: argparse.Namespace) -> int:
    if args.json:
        data = {
            "summary": catalog.summary(),
            "mcp_tools": catalog.list_tools(args.search, args.limit),
            "http_routes": catalog.list_routes(args.search, args.limit),
        }
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    info = catalog.summary()
    c = info["counts"]
    print(f"{info['project']} {info['version']}")
    print(
        f"  MCP tool definitions: {c['mcp_tool_definitions']} "
        f"({c['mcp_tool_unique_names']} unique names)"
    )
    print(f"  HTTP routes: {c['http_routes']}  methods={info['method_counts']}")
    print(f"  Server classes: {c['server_classes']}, top-level functions: {c['server_functions']}")
    print(f"  Extracted source files: {c['mcp_tool_definitions']} MCP + {c['http_routes']} routes")

    if args.tools or args.search:
        for t in catalog.list_tools(args.search, args.limit):
            print(f"  TOOL  {t['name']:<38} {t.get('endpoint') or '-'}")
    if args.routes:
        for r in catalog.list_routes(args.search, args.limit):
            print(f"  ROUTE {','.join(r['methods']):<7} {r['route']:<45} {r['handler']}")
    return 0


def _cmd_show(args: argparse.Namespace) -> int:
    tools = catalog.get_tools(args.name)
    routes = catalog.list_routes()
    route_match = [r for r in routes if r["handler"] == args.name or r["route"] == args.name]
    found = None
    if tools:
        found = tools[0]
    elif route_match:
        found = route_match[0]
    else:
        matches = catalog.list_tools(args.name)
        if not matches:
            matches = catalog.list_routes(args.name)
        if matches:
            found = matches[0]
    if not found:
        print(f"not found: {args.name}", file=sys.stderr)
        return 1
    print(catalog.read_source(found))
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)

    if argv and argv[0] == "server":
        import runpy

        sys.argv = ["hexforge-server", *argv[1:]]
        runpy.run_module("hexforge.server", run_name="__main__", alter_sys=True)
        return 0
    if argv and argv[0] == "mcp":
        from . import mcp_server

        sys.argv = ["hexforge-mcp", *argv[1:]]
        mcp_server.main()
        return 0

    parser = argparse.ArgumentParser(
        prog="hexforge",
        description="HexForge AI — catalog, server and MCP entry points",
    )
    parser.add_argument("--version", action="version", version=f"hexforge {__version__}")
    sub = parser.add_subparsers(dest="command")

    cat = sub.add_parser("catalog", help="inspect the generated tool/route catalog")
    cat.add_argument("--json", action="store_true", help="emit JSON")
    cat.add_argument("--tools", action="store_true", help="list MCP tools")
    cat.add_argument("--routes", action="store_true", help="list HTTP routes")
    cat.add_argument("--search", default=None, help="filter by name/route/description")
    cat.add_argument("--limit", type=int, default=None)
    cat.set_defaults(func=_cmd_catalog)

    show = sub.add_parser("show", help="print extracted source for a tool or route")
    show.add_argument("name", help="MCP tool name, route path, or handler name")
    show.set_defaults(func=_cmd_show)

    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 0
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
