# HexForge AI — extracted MCP tool wrapper source
# Tool: wpscan_analyze
# HTTP endpoint: /api/tools/wpscan
# Source lines: 1175-1197 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def wpscan_analyze(url: str, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute WPScan for WordPress vulnerability scanning with enhanced logging.

    Args:
        url: The WordPress site URL
        additional_args: Additional WPScan arguments

    Returns:
        WordPress vulnerability scan results
    """
    data = {
        "url": url,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting WPScan: {url}")
    result = hexforge_client.safe_post("api/tools/wpscan", data)
    if result.get("success"):
        logger.info(f"✅ WPScan completed for {url}")
    else:
        logger.error(f"❌ WPScan failed for {url}")
    return result
