# HexForge AI — extracted MCP tool wrapper source
# Tool: terminate_process
# HTTP endpoint: /api/processes/terminate/{pid}
# Source lines: 3888-3905 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def terminate_process(pid: int) -> Dict[str, Any]:
    """
    Terminate a specific running process.

    Args:
        pid: Process ID to terminate

    Returns:
        Success status of the termination operation
    """
    logger.info(f"🛑 Terminating process {pid}")
    result = hexforge_client.safe_post(f"api/processes/terminate/{pid}", {})
    if result.get("success"):
        logger.info(f"✅ Process {pid} terminated successfully")
    else:
        logger.error(f"❌ Failed to terminate process {pid}")
    return result
