# HexForge AI — extracted MCP tool wrapper source
# Tool: list_files
# HTTP endpoint: /api/files/list
# Source lines: 890-908 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def list_files(directory: str = ".") -> Dict[str, Any]:
    """
    List files in a directory on the HexForge server.

    Args:
        directory: Directory to list (relative to server's base directory)

    Returns:
        Directory listing results
    """
    logger.info(f"📂 Listing files in directory: {directory}")
    result = hexforge_client.safe_get("api/files/list", {"directory": directory})
    if result.get("success"):
        file_count = len(result.get("files", []))
        logger.info(f"✅ Listed {file_count} files in {directory}")
    else:
        logger.error(f"❌ Failed to list files in {directory}")
    return result
