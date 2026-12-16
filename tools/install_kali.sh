#!/usr/bin/env bash
# Provision HexForge's Linux-side external toolchain on Kali Linux / Kali WSL / Kali Docker.
# Usage: sudo bash tools/install_kali.sh
# Missing packages are reported but do not abort the remaining installs.
set -u

if [ "$(id -u)" -ne 0 ]; then
  echo "Run as root (sudo bash tools/install_kali.sh)" >&2
  exit 1
fi

export DEBIAN_FRONTEND=noninteractive
apt-get update

APT_PACKAGES=(
  # recon / network
  nmap masscan rustscan gobuster dirb ffuf feroxbuster dirsearch
  amass subfinder fierce dnsenum nbtscan smbmap enum4linux enum4linux-ng netexec
  # web
  nikto sqlmap nuclei httpx-toolkit katana hakrawler dalfox wafw00f
  zaproxy wpscan whatweb wfuzz xsser dotdotpwn
  # passwords / exploitation
  hydra john hashcat hashcat-utils medusa patator hash-identifier ophcrack
  metasploit-framework exploitdb
  # binary / reversing / forensics
  gdb radare2 binwalk binutils ropgadget checksec ghidra
  volatility3 steghide foremost exiftool testdisk scalpel sleuthkit autopsy
  # cloud / containers
  trivy terrascan kube-bench
  # osint / wireless / other
  fierce theharvester recon-ng spiderfoot maltego
  kismet wireshark tshark tcpdump aircrack-ng
  curl httpie anew qsreplace uro evil-winrm
)

missing=()
for pkg in "${APT_PACKAGES[@]}"; do
  echo "== apt: $pkg"
  if ! apt-get install -y --no-install-recommends "$pkg"; then
    missing+=("$pkg")
  fi
done

echo "== Python security packages"
PIP_PACKAGES=(
  wafw00f arjun httpie theHarvester sherlock-project social-analyzer spiderfoot
  checkov kube-hunter volatility3 uro shodan censys pwntools angr ropgadget
  ropper hashpump scout-suite prowler
)
for pkg in "${PIP_PACKAGES[@]}"; do
  python3 -m pip install --break-system-packages --no-cache-dir --disable-pip-version-check "$pkg" || true
done

if [ "${#missing[@]}" -gt 0 ]; then
  printf '\nPackages not available from the configured apt repositories:\n'
  printf '  %s\n' "${missing[@]}"
fi
echo
echo "Done. Verify with: curl -s http://127.0.0.1:8888/health"
