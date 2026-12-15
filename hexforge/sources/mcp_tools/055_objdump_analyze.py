# HexForge AI — extracted MCP tool wrapper source
# Tool: objdump_analyze
# HTTP endpoint: /api/tools/objdump
# Source lines: 1981-2005 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def objdump_analyze(binary: str, disassemble: bool = True, additional_args: str = "") -> Dict[str, Any]:
    """
    Analyze a binary using objdump with enhanced logging.

    Args:
        binary: Path to the binary file
        disassemble: Whether to disassemble the binary
        additional_args: Additional objdump arguments

    Returns:
        Binary analysis results
    """
    data = {
        "binary": binary,
        "disassemble": disassemble,
        "additional_args": additional_args
    }
    logger.info(f"🔧 Starting Objdump analysis: {binary}")
    result = hexforge_client.safe_post("api/tools/objdump", data)
    if result.get("success"):
        logger.info(f"✅ Objdump analysis completed for {binary}")
    else:
        logger.error(f"❌ Objdump analysis failed for {binary}")
    return result
