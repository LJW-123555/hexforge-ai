#!/usr/bin/env python3
"""Minimal GraphQL endpoint scanner.

Sends a standard introspection query to a GraphQL endpoint and prints discovered
query/mutation fields with basic security-relevant flags (introspection open,
sensitive-looking field names, mutation surface).
"""
import argparse
import json
import sys
import urllib.error
import urllib.request

INTROSPECTION = """
query IntrospectionQuery {
  __schema {
    queryType { name }
    mutationType { name }
    types {
      name
      kind
      fields { name args { name } type { name kind ofType { name kind } } }
    }
  }
}
"""

SENSITIVE = ("password", "token", "secret", "admin", "key", "config", "debug", "internal")


def fetch(url, headers=None, timeout=20):
    data = json.dumps({"query": INTROSPECTION}).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST", headers={
        "Content-Type": "application/json",
        "User-Agent": "HexForge-AI graphql-scanner",
        **(headers or {}),
    })
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "replace"))


def summarize(body):
    schema = (body.get("data") or {}).get("__schema")
    if not schema:
        errors = body.get("errors") or body
        return {"introspection": False, "errors": errors}
    types = schema.get("types") or []
    fields = []
    flags = []
    for t in types:
        if not isinstance(t, dict) or not t.get("fields") or str(t.get("name", "")).startswith("__"):
            continue
        for f in t["fields"]:
            name = f.get("name", "")
            entry = {"type": t.get("name"), "field": name, "args": [a.get("name") for a in f.get("args", [])]}
            fields.append(entry)
            low = (t.get("name", "") + "." + name).lower()
            if any(s in low for s in SENSITIVE):
                flags.append(entry)
    return {"introspection": True, "query_type": schema.get("queryType"), "mutation_type": schema.get("mutationType"),
            "type_count": len(types), "field_count": len(fields), "fields": fields,
            "sensitive_named_fields": flags}


def main(argv=None):
    parser = argparse.ArgumentParser(description="GraphQL introspection scanner")
    parser.add_argument("url", help="GraphQL endpoint URL")
    parser.add_argument("--header", action="append", default=[], help="extra header, e.g. 'Authorization: Bearer ...'")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    headers = {}
    for h in args.header:
        if ":" in h:
            k, v = h.split(":", 1)
            headers[k.strip()] = v.strip()
    try:
        result = summarize(fetch(args.url, headers))
    except (urllib.error.URLError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("introspection:", result["introspection"])
        if not result["introspection"]:
            print("errors:", result.get("errors"))
            return 0
        print("types:", result["type_count"], "fields:", result["field_count"])
        print("sensitive-looking fields:", len(result["sensitive_named_fields"]))
        for f in result["sensitive_named_fields"][:50]:
            print(" !", f["type"] + "." + f["field"], "args=", f["args"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
