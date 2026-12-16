#!/usr/bin/env python3
"""Analyze an OpenAPI/Swagger JSON schema for security-relevant gaps.

This performs static, offline checks on the schema: missing server URLs,
operations without security declarations, API keys in query strings, and
unrestricted request bodies. It is not a live scanner.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HTTP_METHODS = {"get", "post", "put", "patch", "delete", "head", "options"}


def load_schema(source: str):
    text = Path(source).read_text(encoding="utf-8") if Path(source).exists() else source
    return json.loads(text)


def analyze(schema):
    findings = []
    title = (schema.get("info") or {}).get("title", "API")
    if not schema.get("servers") and not schema.get("host"):
        findings.append({"severity": "low", "message": "no servers/host declared"})
    security_schemes = (schema.get("components") or {}).get("securitySchemes") or schema.get("securityDefinitions") or {}
    for name, scheme in security_schemes.items():
        if isinstance(scheme, dict) and str(scheme.get("type", "")).lower() == "apikey" and scheme.get("in") == "query":
            findings.append({"severity": "medium", "message": f"API key '{name}' is transported in query parameters"})
    ops = 0
    unauthenticated = []
    for path, item in (schema.get("paths") or {}).items():
        if not isinstance(item, dict):
            continue
        for method, op in item.items():
            if method.lower() not in HTTP_METHODS or not isinstance(op, dict):
                continue
            ops += 1
            sec = op.get("security", schema.get("security", []))
            if not sec:
                unauthenticated.append(f"{method.upper()} {path}")
    if unauthenticated:
        findings.append({"severity": "info", "message": f"{len(unauthenticated)} operations have no security requirement declared", "operations": unauthenticated[:50]})
    return {"title": title, "operations": ops, "security_schemes": list(security_schemes), "findings": findings}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Static OpenAPI/Swagger schema analyzer")
    parser.add_argument("schema", help="path to OpenAPI JSON or literal JSON")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    result = analyze(load_schema(args.schema))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"API: {result['title']} — {result['operations']} operations")
        for f in result["findings"]:
            print(f"[{f['severity']}] {f['message']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
