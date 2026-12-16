# HexForge external tool provisioning

HexForge is an orchestration layer: its MCP/HTTP routes call external security
binaries. The server's `/health` endpoint reports which of the 127 tracked
commands are currently discoverable on `PATH`.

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

Inside an Ubuntu 24.04 WSL distro run:

```bash
wsl -d Ubuntu-24.04 -u root -- bash /mnt/f/.../hexforge/tools/install_wsl.sh
```

Then on Windows create `.cmd` launchers for the WSL commands:

```powershell
powershell -ExecutionPolicy Bypass -File tools\sync_wsl_shims.ps1 -Distro Ubuntu-24.04
```

`install_wsl.sh` installs apt packages (network/wireless, web, forensics,
password, Kubernetes and cloud helpers), a `/opt/hexforge-venv` Python venv
(`fierce`, `social-analyzer`, `autorecon`, `checkov`, `angr`, `volatility3`,
`kube-hunter`, `ropper`, `ropgadget`, `pwntools`, `prowler`, `scoutsuite`,
...), Ruby gems (`one_gadget`, `evil-winrm`), and clones or downloads
`theHarvester`, `spiderfoot`, `sherlock`, `xsser`, `dotdotpwn`, `enum4linux`,
`responder`, `paramspider`, `hashcat-utils`, `recon-ng`, `nxc`,
`libc-database`, `docker-bench-security`. It also compiles `hashpump` and links
binaries in `/usr/local/bin`.

On the reference Windows workstation the health endpoint reports **111 / 127**
commands available after installing the native Windows binaries, the Python
packages and the WSL wrappers. The remaining 13 entries need manual or
platform-specific setup (they are GUI/commercial apps or kernel/container
runtime services):

| command | why not auto-installed | where to get it |
|---|---|---|
| `burpsuite` | proprietary GUI application | portswigger.net/burp |
| `postman`, `insomnia`, `maltego` | GUI desktop apps | vendor sites / winget |
| `ghidra` | large Java GUI, ~400 MB release zip | github.com/NationalSecurityAgency/ghidra |
| `zaproxy` | OWASP ZAP GUI/daemon distribution | zaproxy.org |
| `metasploit`, `msfconsole`, `msfvenom` | very large Ruby framework, Kali/omnibus recommended | kali.org / Rapid7 omnibus installer |
| `kismet` | wireless suite; hardware/802.11 monitor mode needed | kismetwireless.net |
| `bulk-extractor` | must be built from source or from a TSK package | github.com/simsong/bulk_extractor |
| `clair` | container registry scanner server, needs PostgreSQL/config | github.com/quay/clair |
| `falco` | Linux kernel eBPF runtime security agent | falco.org |

These are listed in `/health` for completeness; HexForge returns clear
command-not-found errors for them until installed. Windows does not provide
native builds for many WSL tools, so keep the WSL shims on `PATH`; the
provisioning scripts skip slow or unreachable mirrors instead of blocking the
whole run.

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
