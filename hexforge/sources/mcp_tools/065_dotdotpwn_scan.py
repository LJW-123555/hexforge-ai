# HexForge AI — extracted MCP tool wrapper source
# Tool: dotdotpwn_scan
# HTTP endpoint: /api/tools/dotdotpwn
# Source lines: 2292-2316 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def dotdotpwn_scan(target: str, module: str = "http", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute DotDotPwn for directory traversal testing with enhanced logging.

    Args:
        target: The target hostname or IP
        module: Module to use (http, ftp, tftp, etc.)
        additional_args: Additional DotDotPwn arguments

    Returns:
        Directory traversal test results
    """
    data = {
        "target": target,
        "module": module,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting DotDotPwn scan: {target}")
    result = hexforge_client.safe_post("api/tools/dotdotpwn", data)
    if result.get("success"):
        logger.info(f"✅ DotDotPwn scan completed for {target}")
    else:
        logger.error(f"❌ DotDotPwn scan failed for {target}")
    return result
