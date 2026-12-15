# HexForge AI — extracted MCP tool wrapper source
# Tool: clear_cache
# HTTP endpoint: /api/cache/clear
# Source lines: 3819-3833 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def clear_cache() -> Dict[str, Any]:
    """
    Clear the cache on the HexForge AI server.

    Returns:
        Cache clear operation results
    """
    logger.info(f"🧹 Clearing server cache")
    result = hexforge_client.safe_post("api/cache/clear", {})
    if result.get("success"):
        logger.info(f"✅ Cache cleared successfully")
    else:
        logger.error(f"❌ Failed to clear cache")
    return result
