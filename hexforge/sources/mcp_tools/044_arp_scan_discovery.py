# HexForge AI — extracted MCP tool wrapper source
# Tool: arp_scan_discovery
# HTTP endpoint: /api/tools/arp-scan
# Source lines: 1665-1696 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def arp_scan_discovery(target: str = "", interface: str = "", local_network: bool = False,
                      timeout: int = 500, retry: int = 3, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute arp-scan for network discovery with enhanced logging.

    Args:
        target: The target IP range (if not using local_network)
        interface: Network interface to use
        local_network: Scan local network
        timeout: Timeout in milliseconds
        retry: Number of retries
        additional_args: Additional arp-scan arguments

    Returns:
        Network discovery results via ARP scanning
    """
    data = {
        "target": target,
        "interface": interface,
        "local_network": local_network,
        "timeout": timeout,
        "retry": retry,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting arp-scan: {target if target else 'local network'}")
    result = hexforge_client.safe_post("api/tools/arp-scan", data)
    if result.get("success"):
        logger.info(f"✅ arp-scan completed")
    else:
        logger.error(f"❌ arp-scan failed")
    return result
