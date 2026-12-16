#!/usr/bin/env python3
"""Check whether a password appears in the Have I Been Pwned dataset.

Uses the k-anonymity range API (https://haveibeenpwned.com/API/v3#PwnedPasswords)
so the full password is never sent. For email breach lookup, set HIBP_API_KEY.
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.request

API = "https://api.pwnedpasswords.com/range/"


def pwned_password(password: str, timeout: int = 15):
    digest = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = digest[:5], digest[5:]
    req = urllib.request.Request(API + prefix, headers={"User-Agent": "HexForge-AI"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("ascii", "replace")
    for line in body.splitlines():
        h, _, count = line.partition(":")
        if h.upper() == suffix:
            return int(count)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check passwords/emails against Have I Been Pwned")
    parser.add_argument("--password", help="password to check via k-anonymity")
    parser.add_argument("--email", help="email address (requires HIBP_API_KEY)")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if not args.password and not args.email:
        parser.print_help()
        return 2
    out = {}
    if args.password:
        out["password_pwned_count"] = pwned_password(args.password)
    if args.email:
        key = os.environ.get("HIBP_API_KEY")
        if not key:
            print("HIBP_API_KEY is required for --email", file=sys.stderr)
            return 3
        url = "https://haveibeenpwned.com/api/v3/breachedaccount/" + urllib.parse.quote(args.email)
        req = urllib.request.Request(url, headers={"User-Agent": "HexForge-AI", "hibp-api-key": key})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                out["email_breaches"] = json.loads(resp.read())
        except urllib.error.HTTPError as e:
            if e.code == 404:
                out["email_breaches"] = []
            else:
                raise
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        for k, v in out.items():
            print(f"{k}: {v}")
    return 0


if __name__ == "__main__":
    import urllib.error
    import urllib.parse
    raise SystemExit(main())
