# HexForge AI — extracted MCP tool wrapper source
# Tool: sqlmap_scan
# HTTP endpoint: /api/tools/sqlmap
# Source lines: 1050-1074 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def sqlmap_scan(url: str, data: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute SQLMap for SQL injection testing with enhanced logging.

    Args:
        url: The target URL
        data: POST data for testing
        additional_args: Additional SQLMap arguments

    Returns:
        SQL injection test results
    """
    data_payload = {
        "url": url,
        "data": data,
        "additional_args": additional_args
    }
    logger.info(f"💉 Starting SQLMap scan: {url}")
    result = hexforge_client.safe_post("api/tools/sqlmap", data_payload)
    if result.get("success"):
        logger.info(f"✅ SQLMap scan completed for {url}")
    else:
        logger.error(f"❌ SQLMap scan failed for {url}")
    return result
