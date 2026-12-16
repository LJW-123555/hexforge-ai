#!/usr/bin/env bash
# Install the large desktop/server extras inside an Ubuntu 24.04 WSL distro.
# Run as root after tools/install_wsl.sh:
#   wsl -d Ubuntu-24.04 -u root -- bash /path/to/hexforge/tools/install_wsl_extras.sh
set -uo pipefail

if [ "$(id -u)" -ne 0 ]; then
  echo "run this script as root inside the WSL distribution" >&2
  exit 1
fi

export DEBIAN_FRONTEND=noninteractive
DL=/opt/hexforge-downloads
TOOLS=/opt/hexforge-tools
mkdir -p "$DL" "$TOOLS" /usr/local/bin

step() {
  local name="$1"; shift
  echo
  echo "=== $name ==="
  "$@"
  echo "=== $name rc=$? ==="
}

get() { # get URL DEST
  [ -s "$2" ] || curl -fL --retry 5 --retry-delay 3 --connect-timeout 20 --max-time 3600 -o "$2" "$1"
}

step apt bash -c '
apt-get update -qq
apt-get install -y --no-install-recommends openjdk-25-jdk-headless \
  librtlsdr-dev libusb-1.0-0-dev libpcap-dev libnl-3-dev libnl-genl-3-dev \
  libbluetooth-dev libsqlite3-dev libjansson-dev libprotobuf-c-dev protobuf-c-compiler \
  libprotobuf-dev libdw-dev libelf-dev libcap-dev libcap2-bin libmosquitto-dev libsensors-dev \
  gnupg ca-certificates curl wget unzip tar xz-utils pkg-config autoconf automake libtool build-essential 2>&1 | tail -15
'

step falco bash -c '
set -e
install -d /usr/share/keyrings
curl -fsSL --retry 3 --max-time 60 https://falco.org/repo/falcosecurity-packages.asc -o /usr/share/keyrings/falcosecurity-packages.asc
echo "deb [signed-by=/usr/share/keyrings/falcosecurity-packages.asc] https://download.falco.org/packages/deb stable main" > /etc/apt/sources.list.d/falcosecurity.list
apt-get update -qq
mkdir -p /tmp/falco-deb && cd /tmp/falco-deb
apt-get download falco
rm -rf /opt/falco && mkdir -p /opt/falco
dpkg-deb -x "$(ls -t falco_*.deb | head -1)" /opt/falco
bin=$(find /opt/falco -type f -name falco | head -1)
ln -sf "$bin" /usr/local/bin/falco
"$bin" --version 2>&1 | head -5 || true
'

step clair bash -c '
if [ -x /usr/local/bin/clair ]; then echo "clair already present"; exit 0; fi
cd /opt/hexforge-downloads
[ -s clair.tar.gz ] || curl -fL --retry 5 --max-time 1200 -o clair.tar.gz \
  https://github.com/quay/clair/releases/download/v4.9.0/clair-v4.9.0.tar.gz
rm -rf /opt/clair && mkdir -p /opt/clair
tar -xzf clair.tar.gz -C /opt/clair
if [ ! -x /usr/local/go1.24.9/bin/go ]; then
  [ -s go1.24.9.linux-amd64.tar.gz ] || curl -fL --retry 5 --max-time 1200 -o go1.24.9.linux-amd64.tar.gz \
    https://dl.google.com/go/go1.24.9.linux-amd64.tar.gz
  rm -rf /usr/local/go1.24.9
  tar -xzf go1.24.9.linux-amd64.tar.gz -C /usr/local
  mv /usr/local/go /usr/local/go1.24.9
fi
cd /opt/clair/clair-v4.9.0
PATH=/usr/local/go1.24.9/bin:$PATH GOPROXY=https://goproxy.cn,direct go build -o /usr/local/bin/clair ./cmd/clair
/usr/local/bin/clair -version 2>&1 | head -3 || true
'

step ghidra bash -c '
if [ ! -d /opt/ghidra ]; then
  cd "$1"
  [ -s ghidra.zip ] || curl -fL --retry 5 --retry-delay 3 --max-time 3600 -o ghidra.zip \
    "https://github.com/NationalSecurityAgency/ghidra/releases/download/Ghidra_12.2_build/ghidra_12.2_PUBLIC_20261016.zip"
  rm -rf /opt/ghidra-extract && mkdir -p /opt/ghidra-extract
  unzip -q ghidra.zip -d /opt/ghidra-extract
  mv /opt/ghidra-extract/ghidra_* /opt/ghidra
fi
cat > /usr/local/bin/ghidra <<"EOF"
#!/usr/bin/env bash
exec /opt/ghidra/ghidraRun "$@"
EOF
chmod +x /usr/local/bin/ghidra
ln -sf /opt/ghidra/ghidraRun /usr/local/bin/ghidraRun
ln -sf /opt/ghidra/support/analyzeHeadless /usr/local/bin/analyzeHeadless
analyzeHeadless 2>&1 | head -3 || true
' _ "$DL"

step zaproxy bash -c '
if [ ! -d /opt/zaproxy ]; then
  cd "$1"
  [ -s zap.tar.gz ] || curl -fL --retry 5 --max-time 2400 -o zap.tar.gz \
    https://github.com/zaproxy/zaproxy/releases/download/v2.17.1/ZAP_2.17.1_Linux.tar.gz
  rm -rf /opt/zaproxy && mkdir -p /opt/zaproxy
  tar -xzf zap.tar.gz -C /opt/zaproxy --strip-components=1
fi
cat > /usr/local/bin/zaproxy <<"EOF"
#!/usr/bin/env bash
exec /opt/zaproxy/zap.sh "$@"
EOF
chmod +x /usr/local/bin/zaproxy
timeout 20 /usr/local/bin/zaproxy -version 2>&1 | head -4 || true
' _ "$DL"

step metasploit bash -c '
if ! command -v msfconsole >/dev/null 2>&1; then
  curl -fsSL --retry 3 --max-time 120 -o /tmp/msfinstall \
    https://raw.githubusercontent.com/rapid7/metasploit-omnibus/master/config/templates/metasploit-framework-wrappers/msfupdate.erb || exit 0
  chmod +x /tmp/msfinstall
  /tmp/msfinstall 2>&1 | tail -20
fi
command -v msfconsole msfvenom || true
cat > /usr/local/bin/metasploit <<"EOF"
#!/usr/bin/env bash
exec msfconsole "$@"
EOF
chmod +x /usr/local/bin/metasploit
'

step kismet bash -c '
if [ ! -d /opt/hexforge-tools/kismet-src ]; then
  git clone --depth 1 https://github.com/kismetwireless/kismet.git /opt/hexforge-tools/kismet-src || exit 0
fi
cd /opt/hexforge-tools/kismet-src
./configure --prefix=/usr/local
make -j2
make install
if [ -x /usr/local/bin/kismet_server ] && [ ! -e /usr/local/bin/kismet ]; then
  cat > /usr/local/bin/kismet <<"EOF"
#!/usr/bin/env bash
exec /usr/local/bin/kismet_server "$@"
EOF
  chmod +x /usr/local/bin/kismet
fi
'

step burpsuite bash -c '
cd "$1"
[ -s burp_linux.sh ] || curl -fL --retry 5 --max-time 3600 -o burp_linux.sh \
  "https://portswigger.net/burp/releases/download?product=community&type=Linux"
chmod +x burp_linux.sh
if [ ! -x /opt/BurpSuiteCommunity/BurpSuiteCommunity ]; then
  printf "q\n" | ./burp_linux.sh -q 2>&1 | tail -20
fi
bin=$(find /opt/BurpSuiteCommunity /root/BurpSuiteCommunity -maxdepth 2 -type f -name BurpSuiteCommunity 2>/dev/null | head -1)
if [ -n "$bin" ]; then
  cat > /usr/local/bin/burpsuite <<EOF
#!/usr/bin/env bash
exec "$bin" "\$@"
EOF
  chmod +x /usr/local/bin/burpsuite
fi
' _ "$DL"

step maltego bash -c '
if [ ! -d /opt/maltego ]; then
  cd "$1"
  [ -s maltego.zip ] || curl -fL --retry 5 --max-time 3600 -o maltego.zip \
    https://downloads.maltego.com/maltego-v4/linux/Maltego.v4.3.1.linux.zip
  rm -rf /opt/maltego && mkdir -p /opt/maltego
  unzip -q maltego.zip -d /opt/maltego
fi
bin=$(find /opt/maltego -maxdepth 4 -type f \( -name maltego -o -name Maltego \) -perm -u+x | head -1)
[ -n "$bin" ] && ln -sf "$bin" /usr/local/bin/maltego
' _ "$DL"

echo "WSL extras provisioning finished. Regenerate Windows .cmd shims with tools/sync_wsl_shims.ps1."
