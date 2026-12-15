# HexForge AI — extracted MCP tool wrapper source
# Tool: dirb_scan
# HTTP endpoint: /api/tools/dirb
# Source lines: 1000-1024 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def dirb_scan(url: str, wordlist: str = "/usr/share/wordlists/dirb/common.txt", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Dirb for directory brute forcing with enhanced logging.

    Args:
        url: The target URL
        wordlist: Path to wordlist file
        additional_args: Additional Dirb arguments

    Returns:
        Scan results with enhanced telemetry
    """
    data = {
        "url": url,
        "wordlist": wordlist,
        "additional_args": additional_args
    }
    logger.info(f"📁 Starting Dirb scan: {url}")
    result = hexforge_client.safe_post("api/tools/dirb", data)
    if result.get("success"):
        logger.info(f"✅ Dirb scan completed for {url}")
    else:
        logger.error(f"❌ Dirb scan failed for {url}")
    return result
