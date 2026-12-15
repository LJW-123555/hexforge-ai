# HexForge AI — extracted MCP tool wrapper source
# Tool: server_health
# HTTP endpoint: /health
# Source lines: 3789-3803 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def server_health() -> Dict[str, Any]:
    """
    Check the health status of the HexForge AI server.

    Returns:
        Server health information with tool availability and telemetry
    """
    logger.info(f"🏥 Checking HexForge AI server health")
    result = hexforge_client.check_health()
    if result.get("status") == "healthy":
        logger.info(f"✅ Server is healthy - {result.get('total_tools_available', 0)} tools available")
    else:
        logger.warning(f"⚠️  Server health check returned: {result.get('status', 'unknown')}")
    return result
