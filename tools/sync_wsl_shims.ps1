# Create Windows .cmd launchers for tools installed in an Ubuntu WSL distribution.
# Usage:
#   powershell -ExecutionPolicy Bypass -File tools\sync_wsl_shims.ps1
#   powershell -ExecutionPolicy Bypass -File tools\sync_wsl_shims.ps1 -Distro Ubuntu-24.04 -ToolsDir "$env:USERPROFILE\.hexforge\bin"
param(
    [string]$Distro = "Ubuntu-24.04",
    [string]$ToolsDir = (Join-Path $env:USERPROFILE ".hexforge\bin")
)
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $ToolsDir | Out-Null

$commands = @(
    "aircrack-ng","aireplay-ng","airmon-ng","airodump-ng","angr","arp-scan","autopsy",
    "autorecon","binwalk","burpsuite","checkov","checksec","clair","curl","dirb","dnsenum","dotdotpwn",
    "enum4linux","enum4linux-ng","evil-winrm","exiftool","falco","feroxbuster","ffuf","fierce",
    "foremost","gau","gdb","ghidra","gobuster","hakrawler","hashcat","hashcat-utils","hashpump",
    "httpx","hydra","jaeles","john","kismet","kube-bench","kube-hunter","libc-database","maltego","masscan",
    "medusa","metasploit","msfconsole","msfvenom","nbtscan","nikto","nmap","nuclei","objdump","one-gadget","ophcrack","outguess",
    "paramspider","patator","photorec","prowler","pwninit","pwntools","radare2","recon-ng",
    "responder","ropgadget","ropper","rpcclient","rustscan","scalpel","scout","scout-suite",
    "searchsploit","sherlock","smbmap","social-analyzer","spiderfoot","sqlmap","steghide",
    "stegsolve","subfinder","tcpdump","testdisk","theharvester","tshark","vol","volatility",
    "volatility3","waybackurls","wfuzz","wireshark","wpscan","xsser","zaproxy","zsteg"
)
$script = ($commands | ForEach-Object { "command -v '$_' >/dev/null 2>&1 && echo '$_'" }) -join "`n"
$encoded = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes($script))
$available = @()
try {
    $out = & wsl.exe -d $Distro -u root -- bash -lc "echo $encoded | base64 -d | bash" 2>$null
    $available = @($out | ForEach-Object { $_.Trim() } | Where-Object { $_ })
} catch {
    Write-Error "Unable to query WSL distro '$Distro'. Ensure WSL is installed and the distro is running."
}
foreach ($name in $available) {
    $path = Join-Path $ToolsDir ($name + ".cmd")
    # Do not overwrite a native Windows .exe shim.
    if (Get-ChildItem $ToolsDir -Filter ($name + ".*") -ErrorAction SilentlyContinue | Where-Object { $_.Extension -in ".exe",".bat",".ps1" }) { continue }
    Set-Content -Path $path -Encoding ASCII -Value "@wsl.exe -d $Distro -u root -- $name %*"
}
Write-Host "Created $($available.Count) WSL shims in $ToolsDir"
