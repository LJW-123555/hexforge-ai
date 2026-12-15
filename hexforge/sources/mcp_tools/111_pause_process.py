# HexForge AI — extracted MCP tool wrapper source
# Tool: pause_process
# HTTP endpoint: /api/processes/pause/{pid}
# Source lines: 3907-3924 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def pause_process(pid: int) -> Dict[str, Any]:
    """
    Pause a specific running process.

    Args:
        pid: Process ID to pause

    Returns:
        Success status of the pause operation
    """
    logger.info(f"⏸️ Pausing process {pid}")
    result = hexforge_client.safe_post(f"api/processes/pause/{pid}", {})
    if result.get("success"):
        logger.info(f"✅ Process {pid} paused successfully")
    else:
        logger.error(f"❌ Failed to pause process {pid}")
    return result
