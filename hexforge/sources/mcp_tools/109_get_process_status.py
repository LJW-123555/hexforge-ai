# HexForge AI — extracted MCP tool wrapper source
# Tool: get_process_status
# HTTP endpoint: /api/processes/status/{pid}
# Source lines: 3869-3886 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def get_process_status(pid: int) -> Dict[str, Any]:
    """
    Get the status of a specific process.

    Args:
        pid: Process ID to check

    Returns:
        Process status information including progress and runtime
    """
    logger.info(f"🔍 Checking status of process {pid}")
    result = hexforge_client.safe_get(f"api/processes/status/{pid}")
    if result.get("success"):
        logger.info(f"✅ Process {pid} status retrieved")
    else:
        logger.error(f"❌ Process {pid} not found or error occurred")
    return result
