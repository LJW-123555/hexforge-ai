# HexForge AI — extracted MCP tool wrapper source
# Tool: dnsenum_scan
# HTTP endpoint: /api/tools/dnsenum
# Source lines: 3619-3645 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def dnsenum_scan(domain: str, dns_server: str = "", wordlist: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute dnsenum for DNS enumeration with enhanced logging.

    Args:
        domain: Target domain
        dns_server: DNS server to use
        wordlist: Wordlist for brute forcing
        additional_args: Additional dnsenum arguments

    Returns:
        DNS enumeration results
    """
    data = {
        "domain": domain,
        "dns_server": dns_server,
        "wordlist": wordlist,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting DNSenum: {domain}")
    result = hexforge_client.safe_post("api/tools/dnsenum", data)
    if result.get("success"):
        logger.info(f"✅ DNSenum completed for {domain}")
    else:
        logger.error(f"❌ DNSenum failed for {domain}")
    return result
