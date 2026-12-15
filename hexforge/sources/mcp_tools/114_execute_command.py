# HexForge AI — extracted MCP tool wrapper source
# Tool: execute_command
# HTTP endpoint: /api/command
# Source lines: 3968-4006 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def execute_command(command: str, use_cache: bool = True) -> Dict[str, Any]:
    """
    Execute an arbitrary command on the HexForge AI server with enhanced logging.

    Args:
        command: The command to execute
        use_cache: Whether to use caching for this command

    Returns:
        Command execution results with enhanced telemetry
    """
    try:
        logger.info(f"⚡ Executing command: {command}")
        result = hexforge_client.execute_command(command, use_cache)
        if "error" in result:
            logger.error(f"❌ Command failed: {result['error']}")
            return {
                "success": False,
                "error": result["error"],
                "stdout": "",
                "stderr": f"Error executing command: {result['error']}"
            }

        if result.get("success"):
            execution_time = result.get("execution_time", 0)
            logger.info(f"✅ Command completed successfully in {execution_time:.2f}s")
        else:
            logger.warning(f"⚠️  Command completed with errors")

        return result
    except Exception as e:
        logger.error(f"💥 Error executing command '{command}': {str(e)}")
        return {
            "success": False,
            "error": str(e),
            "stdout": "",
            "stderr": f"Error executing command: {str(e)}"
        }
