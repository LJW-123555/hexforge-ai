# HexForge AI — extracted MCP tool wrapper source
# Tool: binwalk_analyze
# HTTP endpoint: /api/tools/binwalk
# Source lines: 1853-1877 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def binwalk_analyze(file_path: str, extract: bool = False, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Binwalk for firmware and file analysis with enhanced logging.

    Args:
        file_path: Path to the file to analyze
        extract: Whether to extract discovered files
        additional_args: Additional Binwalk arguments

    Returns:
        Firmware analysis results
    """
    data = {
        "file_path": file_path,
        "extract": extract,
        "additional_args": additional_args
    }
    logger.info(f"🔧 Starting Binwalk analysis: {file_path}")
    result = hexforge_client.safe_post("api/tools/binwalk", data)
    if result.get("success"):
        logger.info(f"✅ Binwalk analysis completed for {file_path}")
    else:
        logger.error(f"❌ Binwalk analysis failed for {file_path}")
    return result
