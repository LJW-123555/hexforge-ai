# HexForge AI — extracted MCP tool wrapper source
# Tool: get_cache_stats
# HTTP endpoint: /api/cache/stats
# Source lines: 3805-3817 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def get_cache_stats() -> Dict[str, Any]:
    """
    Get cache statistics from the HexForge AI server.

    Returns:
        Cache performance statistics
    """
    logger.info(f"💾 Getting cache statistics")
    result = hexforge_client.safe_get("api/cache/stats")
    if "hit_rate" in result:
        logger.info(f"📊 Cache hit rate: {result.get('hit_rate', 'unknown')}")
    return result
