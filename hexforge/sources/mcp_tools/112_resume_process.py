# HexForge AI — extracted MCP tool wrapper source
# Tool: resume_process
# HTTP endpoint: /api/processes/resume/{pid}
# Source lines: 3926-3943 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def resume_process(pid: int) -> Dict[str, Any]:
    """
    Resume a paused process.

    Args:
        pid: Process ID to resume

    Returns:
        Success status of the resume operation
    """
    logger.info(f"▶️ Resuming process {pid}")
    result = hexforge_client.safe_post(f"api/processes/resume/{pid}", {})
    if result.get("success"):
        logger.info(f"✅ Process {pid} resumed successfully")
    else:
        logger.error(f"❌ Failed to resume process {pid}")
    return result
