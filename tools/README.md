# HexForge external tool provisioning

HexForge is an orchestration layer: its MCP/HTTP routes call external security
binaries. The server's `/health` endpoint reports which of the 124 unique
tracked commands are currently discoverable on `PATH`.

## Windows

```powershell
python tools/install_windows.py --tools-dir "$env:USERPROFILE\.hexforge\bin"
```

The script:

- downloads pinned Windows release archives of ProjectDiscovery tools
  (`nuclei`, `httpx`, `katana`, `subfinder`, `dnsx`, `naabu`, ...),
  `gobuster`, `ffuf`, `feroxbuster`, `dalfox`, `gau`, `waybackurls`, `anew`,
  `qsreplace`, `trivy`, `terrascan`, `amass`, `rustscan`, `x8`, `radare2`,
  `dirsearch`, `nmap`, `testdisk`/`photorec`, `nikto`, `hashcat`,
  `exiftool` (via SourceForge when reachable);
- installs the lightweight cross-platform Python CLIs that have reliable
  Windows wheels (`wafw00f`, `arjun`, `httpie`, `uro`, `shodan`, `censys`);
  heavier Python/Ruby/Go projects are provisioned in WSL by `install_wsl.sh`;
- creates `.cmd` shims for commands whose executable or argument name differs
  from the health-check name (`file`, `xxd`, `strings`, `httpie`, `shodan-cli`,
  `censys-cli`, `volatility3`, ...);
- ships five small built-in CLI helpers under `tools/`:
  `api_schema_analyzer.py`, `graphql_scanner.py`, `hash_identifier.py`,
  `have_i_been_pwned.py`, `jwt_analyzer.py` (these are real commands wired by
  `sync_wsl_shims.ps1` / the Windows tool directory, not stubs).

Then point the server process at the tool directory before launch:

```powershell
$env:PATH = "$env:USERPROFILE\.hexforge\bin;$env:PATH"
$env:PATH = "$env:APPDATA\Python\Python312\Scripts;$env:PATH"
python -m hexforge server --port 8899
```

Use a free port such as 8899 when another local API (for example an older
HexStrike server) already owns 8888. The Trae/Claude MCP launcher should apply
the same `PATH` prefix when it starts `hexforge/server.py`; the MCP client itself
only forwards HTTP requests to `http://127.0.0.1:8899`.

## Linux-only tools through WSL

Inside an Ubuntu 24.04 WSL distro run both scripts as root:

```bash
wsl -d Ubuntu-24.04 -u root -- bash /path/to/hexforge/tools/install_wsl.sh
wsl -d Ubuntu-24.04 -u root -- bash /path/to/hexforge/tools/install_wsl_extras.sh
```

Then on Windows create `.cmd` launchers for the WSL commands:

```powershell
powershell -ExecutionPolicy Bypass -File tools\sync_wsl_shims.ps1 -Distro Ubuntu-24.04
```

`install_wsl.sh` installs the base apt packages (network/wireless, web,
forensics, password, Kubernetes and cloud helpers), the `/opt/hexforge-venv`
Python venv, Ruby gems (`one_gadget`, `evil-winrm`), and clones or downloads
`theHarvester`, `spiderfoot`, `sherlock`, `xsser`, `dotdotpwn`, `enum4linux`,
`responder`, `paramspider`, `hashcat-utils`, `recon-ng`, `nxc`,
`libc-database`, `docker-bench-security`; it compiles `hashpump` and links
entry points in `/usr/local/bin`.

`install_wsl_extras.sh` installs the large desktop/server extras and their
native dependencies:

| command | installed artifact | runtime note |
|---|---|---|
| `falco` | `/opt/falco/.../falco` + `/usr/local/bin/falco` | eBPF/kernel runtime agent; needs a Falco config and Linux kernel |
| `clair` | `/usr/local/bin/clair` (built with Go 1.24.9) | registry scanner server; needs Clair config/PostgreSQL |
| `ghidra` | `/opt/ghidra` + `/usr/local/bin/ghidra`, `ghidraRun`, `analyzeHeadless` | Java 25 headless JDK installed; GUI needs WSLg |
| `zaproxy` | `/opt/zaproxy` + `/usr/local/bin/zaproxy` | GUI/daemon; Java 25; supports `-daemon`/`-cmd` |
| `metasploit`, `msfconsole`, `msfvenom` | official Rapid7 package in `/usr/bin` + `/usr/local/bin/metasploit` | framework is installed; database/workspace is optional |
| `kismet` | `/usr/local/bin/kismet_server` + `/usr/local/bin/kismet` | wireless capture still needs monitor-mode adapter and permissions |
| `burpsuite` | Community Edition in `/opt/BurpSuiteCommunity` + `/usr/local/bin/burpsuite` | GUI application, version 2026.3.3; WSLg/display required |
| `maltego` | `/opt/maltego` + `/usr/local/bin/maltego` | GUI application, WSLg/display required |

The GUI desktop clients for Windows and the standalone image forensics tool
are kept in the sibling applications folder and exposed through the same tool
directory (relative path shims, so the checkout can move):

- `postman` — Postman 12.41.2 portable package under `apps\Postman-nupkg\lib\net45\Postman.exe` (official `win64` zip; the `.nupkg` inside is the application package)
- `insomnia` — Insomnia 13.5.0 under `apps\Insomnia\Insomnia.exe` (install the official NSIS installer with `/S /D=<apps>\Insomnia`)
- `bulk-extractor` — `bin\bulk_extractor64.exe` (v2.2.0), wrapped as `bulk-extractor.cmd`

Download sources: Postman `dl.pstmn.io/download/latest/win64`, Insomnia
`github.com/Kong/insomnia/releases` (`core@13.5.0`), Bulk Extractor
`github.com/simsong/bulk_extractor/releases` (`v2.2.0`).

On the reference Windows workstation the health endpoint reports **124 / 124**
unique tracked commands discoverable after installing the native Windows
binaries, the Python packages, the WSL extras and regenerating the shims.
Having a command on `PATH` means the executable/launcher is installed; GUI
programs still need a WSLg/desktop session and server tools (`clair`, `falco`,
`kismet`) still need their configuration files or hardware before a scan can
run. Windows does not provide native builds for many WSL tools, so keep the
WSL shims on `PATH`; the provisioning scripts skip unreachable mirrors instead
of blocking the rest of the run.

## Kali Linux / WSL / Docker

```bash
sudo bash tools/install_kali.sh
```

or build the full backend image:

```bash
docker build -f Dockerfile.kali -t hexforge-kali .
docker run --rm -p 8888:8888 hexforge-kali
```

`install_kali.sh` installs the apt packages available in the configured Kali
repositories and then the Python packages listed in the script; unavailable
package names are reported at the end instead of aborting.

## Verify

```bash
curl -s http://127.0.0.1:8899/health
```

`tools_status` lists all tracked commands, `total_tools_available` is the
number found on `PATH`, and `all_essential_tools_available` is true only when
all eight core tools are present.
