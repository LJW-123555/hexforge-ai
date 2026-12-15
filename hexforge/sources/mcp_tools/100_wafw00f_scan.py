# HexForge AI — extracted MCP tool wrapper source
# Tool: wafw00f_scan
# HTTP endpoint: /api/tools/wafw00f
# Source lines: 3569-3591 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def wafw00f_scan(target: str, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute wafw00f to identify and fingerprint WAF products with enhanced logging.

    Args:
        target: Target URL or IP
        additional_args: Additional wafw00f arguments

    Returns:
        WAF detection results
    """
    data = {
        "target": target,
        "additional_args": additional_args
    }
    logger.info(f"🛡️ Starting Wafw00f WAF detection: {target}")
    result = hexforge_client.safe_post("api/tools/wafw00f", data)
    if result.get("success"):
        logger.info(f"✅ Wafw00f completed for {target}")
    else:
        logger.error(f"❌ Wafw00f failed for {target}")
    return result
