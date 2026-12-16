#!/usr/bin/env python3
"""Identify common hash formats from length and character set.

This is a small offline utility used by the HexForge tool environment. It does
not attempt to crack hashes or contact any service.
"""
import argparse
import re
import sys

RULES = [
    (r"^[0-9a-fA-F]{32}$", "MD5 / NTLM / MD4"),
    (r"^[0-9a-fA-F]{40}$", "SHA-1"),
    (r"^[0-9a-fA-F]{56}$", "SHA-224"),
    (r"^[0-9a-fA-F]{64}$", "SHA-256"),
    (r"^[0-9a-fA-F]{96}$", "SHA-384"),
    (r"^[0-9a-fA-F]{128}$", "SHA-512"),
    (r"^[0-9]{32}$", "CRC32 / numeric MD5 candidate"),
    (r"^\*[0-9A-Fa-f]{32,64}$", "Unix crypt(3) / MD5-crypt candidate"),
    (r"^\$(2[aby]|argon2[id]?)\$", "bcrypt / Argon2 password hash"),
    (r"^\$1\$", "MD5-crypt"),
    (r"^\$5\$", "SHA-256-crypt"),
    (r"^\$6\$", "SHA-512-crypt"),
    (r"^[A-Za-z0-9+/]{40,}={0,2}$", "Base64-encoded data or hash"),
]

def identify(value: str):
    value = value.strip()
    matches = [name for pattern, name in RULES if re.match(pattern, value)]
    return matches

def main(argv=None):
    parser = argparse.ArgumentParser(description="Identify common hash formats")
    parser.add_argument("hash", nargs="*", help="hash value(s) to identify")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args(argv)
    values = args.hash or [line.strip() for line in sys.stdin if line.strip()]
    if not values:
        parser.print_help()
        return 2
    import json
    out = {v: identify(v) for v in values}
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        for value, matches in out.items():
            print(f"{value[:16]}...: {', '.join(matches) if matches else 'unknown'}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
