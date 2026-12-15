# HexForge AI — extracted MCP tool wrapper source
# Tool: list_active_processes
# HTTP endpoint: /api/processes/list
# Source lines: 3853-3867 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def list_active_processes() -> Dict[str, Any]:
    """
    List all active processes on the HexForge AI server.

    Returns:
        List of active processes with their status and progress
    """
    logger.info("📊 Listing active processes")
    result = hexforge_client.safe_get("api/processes/list")
    if result.get("success"):
        logger.info(f"✅ Found {result.get('total_count', 0)} active processes")
    else:
        logger.error("❌ Failed to list processes")
    return result
