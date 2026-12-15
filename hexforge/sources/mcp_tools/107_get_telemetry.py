# HexForge AI — extracted MCP tool wrapper source
# Tool: get_telemetry
# HTTP endpoint: /api/telemetry
# Source lines: 3835-3847 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def get_telemetry() -> Dict[str, Any]:
    """
    Get system telemetry from the HexForge AI server.

    Returns:
        System performance and usage telemetry
    """
    logger.info(f"📈 Getting system telemetry")
    result = hexforge_client.safe_get("api/telemetry")
    if "commands_executed" in result:
        logger.info(f"📊 Commands executed: {result.get('commands_executed', 0)}")
    return result
