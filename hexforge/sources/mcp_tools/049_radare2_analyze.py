# HexForge AI — extracted MCP tool wrapper source
# Tool: radare2_analyze
# HTTP endpoint: /api/tools/radare2
# Source lines: 1827-1851 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def radare2_analyze(binary: str, commands: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Radare2 for binary analysis and reverse engineering with enhanced logging.

    Args:
        binary: Path to the binary file
        commands: Radare2 commands to execute
        additional_args: Additional Radare2 arguments

    Returns:
        Binary analysis results
    """
    data = {
        "binary": binary,
        "commands": commands,
        "additional_args": additional_args
    }
    logger.info(f"🔧 Starting Radare2 analysis: {binary}")
    result = hexforge_client.safe_post("api/tools/radare2", data)
    if result.get("success"):
        logger.info(f"✅ Radare2 analysis completed for {binary}")
    else:
        logger.error(f"❌ Radare2 analysis failed for {binary}")
    return result
