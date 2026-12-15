# HexForge AI — extracted MCP tool wrapper source
# Tool: xsser_scan
# HTTP endpoint: /api/tools/xsser
# Source lines: 2318-2342 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def xsser_scan(url: str, params: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute XSSer for XSS vulnerability testing with enhanced logging.

    Args:
        url: The target URL
        params: Parameters to test
        additional_args: Additional XSSer arguments

    Returns:
        XSS vulnerability test results
    """
    data = {
        "url": url,
        "params": params,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting XSSer scan: {url}")
    result = hexforge_client.safe_post("api/tools/xsser", data)
    if result.get("success"):
        logger.info(f"✅ XSSer scan completed for {url}")
    else:
        logger.error(f"❌ XSSer scan failed for {url}")
    return result
