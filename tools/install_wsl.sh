#!/usr/bin/env bash
# Provision Linux-only HexForge dependencies inside an Ubuntu WSL distribution.
# Run as root inside WSL:
#   wsl -d Ubuntu-24.04 -u root -- bash /path/to/hexforge/tools/install_wsl.sh
set -uo pipefail

if [ "$(id -u)" -ne 0 ]; then
  echo "run this script as root inside the WSL distribution" >&2
  exit 1
fi

export DEBIAN_FRONTEND=noninteractive
TOOLS=/opt/hexforge-tools
VENV=/opt/hexforge-venv
mkdir -p "$TOOLS"

apt-get update -qq
apt-get install -y --no-install-recommends \
  aircrack-ng arp-scan autopsy binwalk build-essential cargo checksec curl \
  default-jre dirb dnsenum ffuf foremost gdb git gobuster golang-go hashcat \
  hydra john libffi-dev libreadline-dev libssl-dev masscan nbtscan nikto nmap \
  nodejs npm outguess patator photorec python3-pip python3-venv radare2 ruby \
  ruby-dev rustscan scalpel samba-common-bin sleuthkit smbclient smbmap sqlmap \
  steghide testdisk tshark unzip wfuzz wireshark wpscan || true

python3 -m venv "$VENV" || true
"$VENV/bin/python" -m pip install --upgrade pip >/dev/null 2>&1 || true
for pkg in fierce social-analyzer autorecon checkov angr volatility3 kube-hunter \
           ropper ropgadget pwntools prowler scoutsuite; do
  echo "installing Python package: $pkg"
  timeout 240 "$VENV/bin/pip" install --disable-pip-version-check --no-input \
    --timeout 25 --retries 1 "$pkg" || echo "  skipped $pkg (network/build failure)"
done
# kube-hunter has an old netifaces build dependency on some Python 3.12 images.
"$VENV/bin/pip" install --disable-pip-version-check --no-input --no-deps kube-hunter 2>/dev/null || true

for name in fierce vol volatility volatility3 ropper ropgadget angr autorecon checkov \
            social-analyzer kube-hunter prowler scout; do
  if [ -x "$VENV/bin/$name" ]; then ln -sf "$VENV/bin/$name" "/usr/local/bin/$name"; fi
done
ln -sf "$VENV/bin/ropgadget" /usr/local/bin/ropgadget 2>/dev/null || true
ln -sf "$VENV/bin/vol" /usr/local/bin/vol 2>/dev/null || true
ln -sf "$VENV/bin/scout" /usr/local/bin/scout 2>/dev/null || true

# Ruby and Node helpers.
gem install --no-document one_gadget 2>/dev/null || true
gem install --no-document evil-winrm 2>/dev/null || true
npm install -g graphql-scanner >/dev/null 2>&1 || true

download_zip() {
  name=$1; url=$2
  [ -d "$TOOLS/$name" ] && return 0
  curl -fsSL --max-time 90 -o "/tmp/$name.zip" "$url" || return 0
  rm -rf "/tmp/unz_$name" && mkdir -p "/tmp/unz_$name"
  unzip -q "/tmp/$name.zip" -d "/tmp/unz_$name" && mv "/tmp/unz_$name"/* "$TOOLS/$name" || true
}

download_zip theHarvester https://codeload.github.com/laramies/theHarvester/zip/refs/heads/main
download_zip spiderfoot https://codeload.github.com/smicallef/spiderfoot/zip/refs/heads/master
download_zip sherlock https://codeload.github.com/sherlock-project/sherlock/zip/refs/heads/master
download_zip xsser https://codeload.github.com/epsylon/xsser/zip/refs/heads/master
download_zip dotdotpwn https://codeload.github.com/wireghoul/dotdotpwn/zip/refs/heads/master
download_zip enum4linux https://codeload.github.com/CiscoCXSecurity/enum4linux/zip/refs/heads/master
download_zip responder https://codeload.github.com/lgandx/Responder/zip/refs/heads/master
download_zip paramspider https://codeload.github.com/devanshbatham/ParamSpider/zip/refs/heads/master
download_zip hashcat-utils https://codeload.github.com/hashcat/hashcat-utils/zip/refs/heads/master
download_zip recon-ng https://codeload.github.com/lanmaster53/recon-ng/zip/refs/heads/master
download_zip nxc https://codeload.github.com/Pennyw0rth/NetExec/zip/refs/heads/main
download_zip libc-database https://codeload.github.com/niklasb/libc-database/zip/refs/heads/master
download_zip docker-bench-security https://codeload.github.com/docker/docker-bench-security/zip/refs/heads/master

make -s -C "$TOOLS/hashcat-utils" 2>/dev/null || true

# HashPump: a small SHA-1/MD5 length-extension helper (C++).
if [ ! -x /usr/local/bin/hashpump ]; then
  curl -fsSL --max-time 60 -o /tmp/hashpump.zip \
    https://codeload.github.com/miekrr/HashPump/zip/refs/heads/master 2>/dev/null || true
  if [ -s /tmp/hashpump.zip ] && unzip -q /tmp/hashpump.zip -d /tmp/hashpump-build 2>/dev/null; then
    g++ -O2 -std=c++11 -o /usr/local/bin/hashpump /tmp/hashpump-build/*/*.cpp -lcrypto 2>/dev/null || true
  fi
fi

if [ -d "$TOOLS/nxc" ]; then
  "$VENV/bin/pip" install --disable-pip-version-check --no-input -e "$TOOLS/nxc" 2>/dev/null || true
fi

write_wrapper() {
  name=$1; shift
  cat > "/usr/local/bin/$name" <<EOF
#!/bin/bash
$*
EOF
  chmod +x "/usr/local/bin/$name"
}

[ -d "$TOOLS/theHarvester" ] && write_wrapper theHarvester 'cd /opt/hexforge-tools/theHarvester && exec /opt/hexforge-venv/bin/python -m theHarvester "$@"'
[ -d "$TOOLS/theHarvester" ] && write_wrapper theharvester 'cd /opt/hexforge-tools/theHarvester && exec /opt/hexforge-venv/bin/python -m theHarvester "$@"'
[ -d "$TOOLS/sherlock" ] && write_wrapper sherlock 'PYTHONPATH=/opt/hexforge-tools/sherlock exec /opt/hexforge-venv/bin/python /opt/hexforge-tools/sherlock/sherlock_project/sherlock.py "$@"'
[ -f "$TOOLS/spiderfoot/sf.py" ] && write_wrapper spiderfoot 'cd /opt/hexforge-tools/spiderfoot && exec /opt/hexforge-venv/bin/python sf.py "$@"'
[ -f "$TOOLS/xsser/xsser" ] && write_wrapper xsser 'PYTHONPATH=/opt/hexforge-tools/xsser exec /opt/hexforge-venv/bin/python /opt/hexforge-tools/xsser/xsser "$@"'
[ -f "$TOOLS/dotdotpwn/dotdotpwn.pl" ] && write_wrapper dotdotpwn 'exec perl /opt/hexforge-tools/dotdotpwn/dotdotpwn.pl "$@"'
[ -f "$TOOLS/enum4linux/enum4linux.pl" ] && write_wrapper enum4linux 'exec perl /opt/hexforge-tools/enum4linux/enum4linux.pl "$@"'
[ -f "$TOOLS/responder/Responder.py" ] && write_wrapper responder 'cd /opt/hexforge-tools/responder && exec python3 Responder.py "$@"'
[ -d "$TOOLS/paramspider" ] && write_wrapper paramspider 'PYTHONPATH=/opt/hexforge-tools/paramspider exec /opt/hexforge-venv/bin/python -m paramspider "$@"'
[ -d "$TOOLS/recon-ng" ] && write_wrapper recon-ng 'cd /opt/hexforge-tools/recon-ng && exec /opt/hexforge-venv/bin/python ./recon-ng "$@"'
[ -d "$TOOLS/nxc" ] && write_wrapper nxc 'PYTHONPATH=/opt/hexforge-tools/nxc exec /opt/hexforge-venv/bin/python -m nxc "$@"'
[ -f "$TOOLS/docker-bench-security/docker-bench-security.sh" ] && write_wrapper docker-bench-security 'exec bash /opt/hexforge-tools/docker-bench-security/docker-bench-security.sh "$@"'
[ -d "$TOOLS/libc-database" ] && write_wrapper libc-database 'cd /opt/hexforge-tools/libc-database && case "$1" in find|get|identify|add|download|dump) t=$1; shift; exec ./$t "$@";; *) exec ./find "$@";; esac'
[ -d "$TOOLS/hashcat-utils/bin" ] && write_wrapper hashcat-utils 'if [ $# -gt 0 ] && [ -x /opt/hexforge-tools/hashcat-utils/bin/$1 ]; then t=$1; shift; exec /opt/hexforge-tools/hashcat-utils/bin/$t "$@"; fi; ls /opt/hexforge-tools/hashcat-utils/bin'

# Large desktop/server extras (Clair, Ghidra, ZAP, Burp, Metasploit, Falco,
# Kismet, Maltego) are installed by tools/install_wsl_extras.sh.
echo "WSL tool provisioning finished. Run tools/install_wsl_extras.sh for GUI/server extras, then install Windows .cmd shims with tools/sync_wsl_shims.ps1."
