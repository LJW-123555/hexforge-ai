# HexForge AI — extracted MCP tool wrapper source
# Tool: xxd_hexdump
# HTTP endpoint: /api/tools/xxd
# Source lines: 1927-1953 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def xxd_hexdump(file_path: str, offset: str = "0", length: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Create a hex dump of a file using xxd with enhanced logging.

    Args:
        file_path: Path to the file
        offset: Offset to start reading from
        length: Number of bytes to read
        additional_args: Additional xxd arguments

    Returns:
        Hex dump results
    """
    data = {
        "file_path": file_path,
        "offset": offset,
        "length": length,
        "additional_args": additional_args
    }
    logger.info(f"🔧 Starting XXD hex dump: {file_path}")
    result = hexforge_client.safe_post("api/tools/xxd", data)
    if result.get("success"):
        logger.info(f"✅ XXD hex dump completed for {file_path}")
    else:
        logger.error(f"❌ XXD hex dump failed for {file_path}")
    return result
