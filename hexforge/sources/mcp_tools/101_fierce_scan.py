# HexForge AI — extracted MCP tool wrapper source
# Tool: fierce_scan
# HTTP endpoint: /api/tools/fierce
# Source lines: 3593-3617 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def fierce_scan(domain: str, dns_server: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute fierce for DNS reconnaissance with enhanced logging.

    Args:
        domain: Target domain
        dns_server: DNS server to use
        additional_args: Additional fierce arguments

    Returns:
        DNS reconnaissance results
    """
    data = {
        "domain": domain,
        "dns_server": dns_server,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting Fierce DNS recon: {domain}")
    result = hexforge_client.safe_post("api/tools/fierce", data)
    if result.get("success"):
        logger.info(f"✅ Fierce completed for {domain}")
    else:
        logger.error(f"❌ Fierce failed for {domain}")
    return result
