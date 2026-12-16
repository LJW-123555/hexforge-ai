#!/usr/bin/env python3
"""Provision Windows binaries and Python CLIs used by HexForge.

Usage:
    python tools/install_windows.py [--tools-dir DIR] [--skip-pip] [--only tool1,tool2]

The script downloads pinned official release archives, extracts them into a
self-contained tool directory, creates .cmd shims, and installs selected
cross-platform Python security tools. It never edits system PATH; point
HEXFORGE_TOOLS_DIR at the resulting bin directory or add it to PATH yourself.
"""
from __future__ import annotations

import argparse
import os
import shutil
import site
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
import zipfile
from pathlib import Path

WORKSPACE_IP = "140.82.112.3"
GITHUB_IPS = [
    "140.82.112.3",
    "140.82.112.4",
    "140.82.113.3",
    "140.82.114.3",
    "140.82.113.4",
    "20.205.243.166",
]
GIT_PERL = Path(r"C:\Program Files\Git\usr\bin\perl.exe")
GIT_FILE = Path(r"C:\Program Files\Git\usr\bin\file.exe")
GIT_XXD = Path(r"C:\Program Files\Git\usr\bin\xxd.exe")
PYTHON = Path(sys.executable)

# Each entry: tool, archive filename suffix, url.  The exact asset names and
# versions were verified against the upstream release pages when added.
GITHUB_RELEASES = [
    ("nuclei", "nuclei_3.11.1_windows_amd64.zip", "https://github.com/projectdiscovery/nuclei/releases/download/v3.11.1/nuclei_3.11.1_windows_amd64.zip"),
    ("httpx", "httpx_1.13.1_windows_amd64.zip", "https://github.com/projectdiscovery/httpx/releases/download/v1.13.1/httpx_1.13.1_windows_amd64.zip"),
    ("katana", "katana_1.9.0_windows_amd64.zip", "https://github.com/projectdiscovery/katana/releases/download/v1.9.0/katana_1.9.0_windows_amd64.zip"),
    ("subfinder", "subfinder_2.17.0_windows_amd64.zip", "https://github.com/projectdiscovery/subfinder/releases/download/v2.17.0/subfinder_2.17.0_windows_amd64.zip"),
    ("dnsx", "dnsx_1.3.1_windows_amd64.zip", "https://github.com/projectdiscovery/dnsx/releases/download/v1.3.1/dnsx_1.3.1_windows_amd64.zip"),
    ("tlsx", "tlsx_1.5.0_windows_amd64.zip", "https://github.com/projectdiscovery/tlsx/releases/download/v1.5.0/tlsx_1.5.0_windows_amd64.zip"),
    ("naabu", "naabu_2.8.0_windows_amd64.zip", "https://github.com/projectdiscovery/naabu/releases/download/v2.8.0/naabu_2.8.0_windows_amd64.zip"),
    ("notify", "notify_1.0.7_windows_amd64.zip", "https://github.com/projectdiscovery/notify/releases/download/v1.0.7/notify_1.0.7_windows_amd64.zip"),
    ("uncover", "uncover_1.2.1_windows_amd64.zip", "https://github.com/projectdiscovery/uncover/releases/download/v1.2.1/uncover_1.2.1_windows_amd64.zip"),
    ("asnmap", "asnmap_1.2.0_windows_amd64.zip", "https://github.com/projectdiscovery/asnmap/releases/download/v1.2.0/asnmap_1.2.0_windows_amd64.zip"),
    ("cdncheck", "cdncheck_1.4.0_windows_amd64.zip", "https://github.com/projectdiscovery/cdncheck/releases/download/v1.4.0/cdncheck_1.4.0_windows_amd64.zip"),
    ("urlfinder", "urlfinder_0.0.3_windows_amd64.zip", "https://github.com/projectdiscovery/urlfinder/releases/download/v0.0.3/urlfinder_0.0.3_windows_amd64.zip"),
    ("mapcidr", "mapcidr_1.1.97_windows_amd64.zip", "https://github.com/projectdiscovery/mapcidr/releases/download/v1.1.97/mapcidr_1.1.97_windows_amd64.zip"),
    ("cloudlist", "cloudlist_1.5.1_windows_amd64.zip", "https://github.com/projectdiscovery/cloudlist/releases/download/v1.5.1/cloudlist_1.5.1_windows_amd64.zip"),
    ("gobuster", "gobuster_Windows_x86_64.zip", "https://github.com/OJ/gobuster/releases/download/v3.8.2/gobuster_Windows_x86_64.zip"),
    ("ffuf", "ffuf_2.3.0_windows_amd64.zip", "https://github.com/ffuf/ffuf/releases/download/v2.3.0/ffuf_2.3.0_windows_amd64.zip"),
    ("feroxbuster", "x86_64-windows-feroxbuster.exe.zip", "https://github.com/epi052/feroxbuster/releases/download/v2.14.0/x86_64-windows-feroxbuster.exe.zip"),
    ("dalfox", "dalfox-v3.3.0-windows-x86_64.zip", "https://github.com/hahwul/dalfox/releases/download/v3.3.0/dalfox-v3.3.0-windows-x86_64.zip"),
    ("gau", "gau_2.2.4_windows_amd64.zip", "https://github.com/lc/gau/releases/download/v2.2.4/gau_2.2.4_windows_amd64.zip"),
    ("waybackurls", "waybackurls-windows-amd64-0.1.0.zip", "https://github.com/tomnomnom/waybackurls/releases/download/v0.1.0/waybackurls-windows-amd64-0.1.0.zip"),
    ("anew", "anew-windows-amd64-0.1.1.zip", "https://github.com/tomnomnom/anew/releases/download/v0.1.1/anew-windows-amd64-0.1.1.zip"),
    ("qsreplace", "qsreplace-windows-amd64-0.0.3.zip", "https://github.com/tomnomnom/qsreplace/releases/download/v0.0.3/qsreplace-windows-amd64-0.0.3.zip"),
    ("trivy", "trivy_0.77.0_windows-64bit.zip", "https://github.com/aquasecurity/trivy/releases/download/v0.77.0/trivy_0.77.0_windows-64bit.zip"),
    ("terrascan", "terrascan_1.19.9_Windows_x86_64.zip", "https://github.com/tenable/terrascan/releases/download/v1.19.9/terrascan_1.19.9_Windows_x86_64.zip"),
    ("amass", "amass_windows_amd64.tar.gz", "https://github.com/owasp-amass/amass/releases/download/v5.1.3/amass_windows_amd64.tar.gz"),
    ("rustscan", "x86_64-windows-rustscan.exe.zip", "https://github.com/RustScan/RustScan/releases/download/2.4.1/x86_64-windows-rustscan.exe.zip"),
    ("x8", "x86-windown-x8.zip", "https://github.com/Sh1Yo/x8/releases/download/v4.3.0/x86-windown-x8.zip"),
]

# Archives that contain a directory of files or need a wrapper because the
# executable name / arguments differ from the health-check command name.
ISOLATED = {
    "nmap": ("https://nmap.org/dist/nmap-7.92-win32.zip", "nmap.exe"),
    "testdisk": ("https://www.cgsecurity.org/testdisk-7.2.win64.zip", None),
    "radare2": ("https://github.com/radareorg/radare2/releases/download/6.2.6/radare2-6.2.6-w64.zip", "radare2.exe"),
    "dirsearch": ("https://github.com/maurosoria/dirsearch/releases/download/v0.5.0/dirsearch-v0.5.0-windows-x64-async-portable.zip", "dirsearch.exe"),
    "nikto": ("https://github.com/sullo/nikto/archive/refs/heads/master.zip", None),
    "hashcat": ("https://github.com/hashcat/hashcat/releases/download/v8.1.0/hashcat-8.1.0.7z", "hashcat.exe"),
    "exiftool": ("https://sourceforge.net/projects/exiftool/files/exiftool-13.69_64.zip/download", None),
}

PIP_PACKAGES = [
    "wafw00f",
    "arjun",
    "httpie",
    "uro",
    "shodan",
    "censys",
]


def clean_env() -> dict:
    env = dict(os.environ)
    for key in ("HTTP_PROXY", "HTTPS_PROXY", "ALL_PROXY", "http_proxy", "https_proxy", "all_proxy"):
        env.pop(key, None)
    return env


def run(cmd: list[str], timeout: int | None = None) -> int:
    print("$", " ".join(str(c) for c in cmd), flush=True)
    return subprocess.run(cmd, env=clean_env(), timeout=timeout).returncode


def download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 1024:
        print(f"cached {dest.name} ({dest.stat().st_size} bytes)")
        return
    curl = shutil.which("curl") or str(Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32" / "curl.exe")
    if "github.com/" in url:
        last = None
        for ip in GITHUB_IPS:
            tmp = dest.with_suffix(dest.suffix + ".part")
            cmd = [curl, "-L", "--fail", "--retry", "2", "--connect-timeout", "15", "--max-time", "600",
                   "--speed-limit", "1024", "--speed-time", "20",
                   "--resolve", f"github.com:443:{ip}", "-o", str(tmp), url]
            rc = run(cmd)
            if rc == 0 and tmp.exists() and tmp.stat().st_size > 1024:
                os.replace(tmp, dest)
                print(f"downloaded {dest.name} ({dest.stat().st_size} bytes)")
                return
            last = rc
            if tmp.exists():
                tmp.unlink()
        raise RuntimeError(f"download failed ({last}): {url}")
    tmp = dest.with_suffix(dest.suffix + ".part")
    cmd = [curl, "-L", "--fail", "--retry", "2", "--connect-timeout", "15", "--max-time", "120",
           "--speed-limit", "1024", "--speed-time", "20", "-o", str(tmp), url]
    rc = run(cmd)
    if rc == 0 and tmp.exists() and tmp.stat().st_size > 1024:
        os.replace(tmp, dest)
        print(f"downloaded {dest.name} ({dest.stat().st_size} bytes)")
        return
    if tmp.exists():
        tmp.unlink()
    raise RuntimeError(f"download failed ({rc}): {url}")


def extract(archive: Path, target: Path) -> None:
    try:
        shutil.rmtree(target)
    except FileNotFoundError:
        pass
    target.mkdir(parents=True, exist_ok=True)
    name = archive.name.lower()
    if name.endswith(".zip"):
        with zipfile.ZipFile(archive) as zf:
            zf.extractall(target)
    elif name.endswith((".tar.gz", ".tgz")):
        with tarfile.open(archive, "r:gz") as tf:
            tf.extractall(target)
    elif name.endswith(".7z"):
        subprocess.run(["tar", "-xf", str(archive), "-C", str(target)], check=True)
    else:
        raise RuntimeError(f"unsupported archive: {archive}")


def write_shim(name: str, command: str, bindir: Path) -> None:
    (bindir / f"{name}.cmd").write_text("@echo off\r\n" + command + "\r\n", encoding="utf-8")


def install_flat_github(tool: str, filename: str, url: str, cache: Path, bindir: Path) -> None:
    dest = cache / filename
    download(url, dest)
    with tempfile.TemporaryDirectory() as td:
        target = Path(td)
        extract(dest, target)
        exes = list(target.rglob("*.exe"))
        preferred = next((p for p in exes if p.name.lower() == f"{tool}.exe"), None)
        chosen = preferred or (exes[0] if exes else None)
        if chosen is None:
            print(f"  !! no exe in {filename}")
            return
        out = bindir / f"{tool}.exe"
        shutil.copy2(chosen, out)
        # copy sidecar DLLs/JSON if the release ships them next to the exe
        for sibling in chosen.parent.iterdir():
            if sibling.is_file() and sibling.suffix.lower() in {".dll", ".json", ".yaml", ".yml", ".txt"} and sibling.name.lower() != "readme.txt":
                shutil.copy2(sibling, bindir / sibling.name)
        print(f"  installed {tool}: {out.name}")


def install_isolated(tool: str, url: str, exe_name: str | None, cache: Path, bindir: Path) -> None:
    suffix = Path(url.split("?")[0]).name
    dest = cache / f"{tool}__{suffix}"
    download(url, dest)
    target = bindir / tool
    extract(dest, target)
    exes = list(target.rglob("*.exe"))
    if exe_name:
        if tool == "dirsearch":
            cmd = next((p for p in target.rglob("dirsearch.cmd")), None)
            if cmd is not None:
                write_shim("dirsearch", f'@call \"{cmd}\" %*', bindir)
                print(f"  installed dirsearch: {cmd}")
                return
        found = next((p for p in exes if p.name.lower() == exe_name.lower()), None)
        if found is None:
            print(f"  !! {exe_name} not found in {tool} archive")
            return
        write_shim(tool, f'@\"{found}\" %*', bindir)
        print(f"  installed {tool}: {found}")
    elif tool == "testdisk":
        for name in ("testdisk", "photorec"):
            found = next((p for p in exes if p.name.lower() == f"{name}.exe"), None)
            if found:
                write_shim(name, f'@\"{found}\" %*', bindir)
                print(f"  installed {name}: {found}")
    elif tool == "nikto":
        scripts = list(target.rglob("nikto.pl"))
        if not scripts:
            print("  !! nikto.pl not found")
            return
        perl = str(GIT_PERL if GIT_PERL.exists() else (shutil.which("perl") or "perl"))
        write_shim("nikto", f'@\"{perl}\" \"{scripts[0]}\" %*', bindir)
        print(f"  installed nikto: {scripts[0]}")
    elif tool == "exiftool":
        exe = next((p for p in exes if p.name.lower().startswith("exiftool")), None)
        if exe is None:
            print("  !! exiftool exe not found")
            return
        out = bindir / "exiftool.exe"
        shutil.copy2(exe, out)
        for sub in exe.parent.iterdir():
            if sub.is_dir() and sub.name.lower().startswith("exiftool"):
                dst = bindir / sub.name
                if dst.exists():
                    shutil.rmtree(dst)
                shutil.copytree(sub, dst)
        print(f"  installed exiftool: {out}")


def install_small_tools(bindir: Path) -> None:
    bindir.mkdir(parents=True, exist_ok=True)
    if GIT_FILE.exists():
        write_shim("file", f'@\"{GIT_FILE}\" %*', bindir)
    if GIT_XXD.exists():
        write_shim("xxd", f'@\"{GIT_XXD}\" %*', bindir)
    strings_py = bindir / "_strings_impl.py"
    strings_py.write_text(
        "import sys, re\n"
        "for p in sys.argv[1:] or ['-']:\n"
        "    data = sys.stdin.buffer.read() if p == '-' else open(p, 'rb').read()\n"
        "    for m in re.finditer(rb'[ -~]{4,}', data):\n"
        "        print(m.group().decode('ascii', 'replace'))\n",
        encoding="utf-8",
    )
    write_shim("strings", f'@\"{PYTHON}\" \"{strings_py}\" %*', bindir)
    print("  installed file/xxd/strings shims")


def install_pip(bindir: Path, packages: list[str]) -> None:
    scripts = Path(site.getusersitepackages()).parent / "Scripts"
    for pkg in packages:
        print(f"-- pip install {pkg} --", flush=True)
        rc = run([str(PYTHON), "-m", "pip", "install", "--user", "--disable-pip-version-check", "--no-input", pkg], timeout=600)
        print(f"   rc={rc}")
    # common alias shims for entry points that differ from HexForge health names
    alias_candidates = {
        "httpie": ["http.exe", "httpie.exe"],
        "shodan-cli": ["shodan.exe"],
        "censys-cli": ["censys.exe"],
        "volatility3": ["volatility3.exe", "vol.exe"],
        "vol": ["volatility3.exe", "vol.exe"],
    }
    for alias, candidates in alias_candidates.items():
        for cand in candidates:
            exe = scripts / cand
            if exe.exists():
                write_shim(alias, f'@\"{exe}\" %*', bindir)
                print(f"  alias {alias} -> {exe}")
                break
    # httpie's console script is `http`; create httpie shim if needed
    httpie = scripts / "http.exe"
    if httpie.exists() and not (bindir / "httpie.cmd").exists():
        write_shim("httpie", f'@\"{httpie}\" %*', bindir)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Provision HexForge Windows tools")
    parser.add_argument("--tools-dir", default=os.environ.get("HEXFORGE_TOOLS_DIR", str(Path.home() / ".hexforge" / "bin")))
    parser.add_argument("--skip-pip", action="store_true")
    parser.add_argument("--only", default="", help="comma separated flat GitHub tools")
    args = parser.parse_args(argv)
    bindir = Path(args.tools_dir).expanduser().resolve()
    cache = bindir.parent / "cache"
    bindir.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)
    only = {x.strip().lower() for x in args.only.split(",") if x.strip()}
    install_small_tools(bindir)
    for tool, filename, url in GITHUB_RELEASES:
        if only and tool.lower() not in only:
            continue
        print(f"[{tool}]", flush=True)
        try:
            install_flat_github(tool, filename, url, cache, bindir)
        except Exception as exc:
            print(f"  !! {tool}: {exc}")
    for tool, (url, exe_name) in ISOLATED.items():
        if only and tool.lower() not in only:
            continue
        print(f"[{tool}]", flush=True)
        try:
            install_isolated(tool, url, exe_name, cache, bindir)
        except Exception as exc:
            print(f"  !! {tool}: {exc}")
    if not args.skip_pip and not only:
        try:
            install_pip(bindir, PIP_PACKAGES)
        except Exception as exc:
            print(f"!! pip phase: {exc}")
    print(f"\nTools directory: {bindir}")
    print("Add it to PATH (or set HEXFORGE_TOOLS_DIR) before starting the server.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
