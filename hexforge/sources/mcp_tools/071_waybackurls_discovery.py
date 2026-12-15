# HexForge AI — extracted MCP tool wrapper source
# Tool: waybackurls_discovery
# HTTP endpoint: /api/tools/waybackurls
# Source lines: 2474-2501 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def waybackurls_discovery(domain: str, get_versions: bool = False,
                         no_subs: bool = False, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Waybackurls for historical URL discovery with enhanced logging.

    Args:
        domain: The target domain
        get_versions: Get all versions of URLs
        no_subs: Don't include subdomains
        additional_args: Additional Waybackurls arguments

    Returns:
        Historical URL discovery results from Wayback Machine
    """
    data = {
        "domain": domain,
        "get_versions": get_versions,
        "no_subs": no_subs,
        "additional_args": additional_args
    }
    logger.info(f"🕰️  Starting Waybackurls discovery: {domain}")
    result = hexforge_client.safe_post("api/tools/waybackurls", data)
    if result.get("success"):
        logger.info(f"✅ Waybackurls discovery completed for {domain}")
    else:
        logger.error(f"❌ Waybackurls discovery failed for {domain}")
    return result
