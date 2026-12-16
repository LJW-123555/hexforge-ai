#!/usr/bin/env python3
"""Decode and inspect JWT tokens without verifying a signature.

Useful for quickly checking algorithm, claims, expiry, and common weak
configuration such as the `none` algorithm or missing expiry.
"""
import argparse
import base64
import json
import sys
import time


def b64url_decode(part: str) -> bytes:
    part += "=" * (-len(part) % 4)
    return base64.urlsafe_b64decode(part.encode("ascii"))


def decode(token: str):
    parts = token.strip().split(".")
    if len(parts) != 3:
        raise ValueError("JWT must have three dot-separated parts")
    header = json.loads(b64url_decode(parts[0]))
    payload = json.loads(b64url_decode(parts[1]))
    return header, payload, parts[2]


def findings(header, payload):
    out = []
    alg = str(header.get("alg", "")).lower()
    if alg == "none":
        out.append("algorithm is 'none' (unsigned token)")
    if alg in ("hs256", "hs384", "hs512"):
        out.append(f"HMAC algorithm {header.get('alg')} — verify the signing key is not weak or shared")
    if "exp" in payload and float(payload["exp"]) < time.time():
        out.append("token is expired")
    if "exp" not in payload:
        out.append("no exp claim")
    if "alg" not in header:
        out.append("header has no alg claim")
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description="Decode and analyze a JWT")
    parser.add_argument("token", nargs="?", help="JWT string (or read stdin)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    raw = args.token or sys.stdin.read().strip()
    if not raw:
        parser.print_help()
        return 2
    header, payload, sig = decode(raw)
    result = {
        "header": header,
        "payload": payload,
        "signature_present": bool(sig),
        "findings": findings(header, payload),
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("Header:", json.dumps(header, ensure_ascii=False))
        print("Payload:", json.dumps(payload, ensure_ascii=False))
        print("Signature present:", bool(sig))
        for f in result["findings"]:
            print("!", f)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
