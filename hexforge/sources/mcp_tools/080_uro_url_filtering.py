# HexForge AI — extracted MCP tool wrapper source
# Tool: uro_url_filtering
# HTTP endpoint: /api/tools/uro
# Source lines: 2770-2797 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def uro_url_filtering(urls: str, whitelist: str = "", blacklist: str = "",
                     additional_args: str = "") -> Dict[str, Any]:
    """
    Execute uro for filtering out similar URLs.

    Args:
        urls: URLs to filter
        whitelist: Whitelist patterns
        blacklist: Blacklist patterns
        additional_args: Additional uro arguments

    Returns:
        Filtered URL results with duplicates removed
    """
    data = {
        "urls": urls,
        "whitelist": whitelist,
        "blacklist": blacklist,
        "additional_args": additional_args
    }
    logger.info("🔍 Starting uro URL filtering")
    result = hexforge_client.safe_post("api/tools/uro", data)
    if result.get("success"):
        logger.info("✅ uro URL filtering completed")
    else:
        logger.error("❌ uro URL filtering failed")
    return result
