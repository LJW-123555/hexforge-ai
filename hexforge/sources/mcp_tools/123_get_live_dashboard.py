# HexForge AI — extracted MCP tool wrapper source
# Tool: get_live_dashboard
# HTTP endpoint: /api/processes/dashboard
# Source lines: 4411-4425 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def get_live_dashboard() -> Dict[str, Any]:
    """
    Get a beautiful live dashboard showing all active processes with enhanced visual formatting.

    Returns:
        Live dashboard with visual process monitoring and system metrics
    """
    logger.info("📊 Fetching live process dashboard")
    result = hexforge_client.safe_get("api/processes/dashboard")
    if result.get("success", True):
        logger.info("✅ Live dashboard retrieved successfully")
    else:
        logger.error("❌ Failed to retrieve live dashboard")
    return result
