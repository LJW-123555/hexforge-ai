# HexForge AI — extracted MCP tool wrapper source
# Tool: amass_scan
# HTTP endpoint: /api/tools/amass
# Source lines: 1287-1311 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def amass_scan(domain: str, mode: str = "enum", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Amass for subdomain enumeration with enhanced logging.

    Args:
        domain: The target domain
        mode: Amass mode (enum, intel, viz)
        additional_args: Additional Amass arguments

    Returns:
        Subdomain enumeration results
    """
    data = {
        "domain": domain,
        "mode": mode,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting Amass {mode}: {domain}")
    result = hexforge_client.safe_post("api/tools/amass", data)
    if result.get("success"):
        logger.info(f"✅ Amass completed for {domain}")
    else:
        logger.error(f"❌ Amass failed for {domain}")
    return result
