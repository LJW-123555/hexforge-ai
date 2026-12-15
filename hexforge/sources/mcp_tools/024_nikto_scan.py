# HexForge AI — extracted MCP tool wrapper source
# Tool: nikto_scan
# HTTP endpoint: /api/tools/nikto
# Source lines: 1026-1048 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def nikto_scan(target: str, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Nikto web vulnerability scanner with enhanced logging.

    Args:
        target: The target URL or IP
        additional_args: Additional Nikto arguments

    Returns:
        Scan results with discovered vulnerabilities
    """
    data = {
        "target": target,
        "additional_args": additional_args
    }
    logger.info(f"🔬 Starting Nikto scan: {target}")
    result = hexforge_client.safe_post("api/tools/nikto", data)
    if result.get("success"):
        logger.info(f"✅ Nikto scan completed for {target}")
    else:
        logger.error(f"❌ Nikto scan failed for {target}")
    return result
