# HexForge AI — extracted MCP tool wrapper source
# Tool: modify_file
# HTTP endpoint: /api/files/modify
# Source lines: 842-866 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def modify_file(filename: str, content: str, append: bool = False) -> Dict[str, Any]:
    """
    Modify an existing file on the HexForge server.

    Args:
        filename: Name of the file to modify
        content: Content to write or append
        append: Whether to append to the file (True) or overwrite (False)

    Returns:
        File modification results
    """
    data = {
        "filename": filename,
        "content": content,
        "append": append
    }
    logger.info(f"✏️  Modifying file: {filename}")
    result = hexforge_client.safe_post("api/files/modify", data)
    if result.get("success"):
        logger.info(f"✅ File modified successfully: {filename}")
    else:
        logger.error(f"❌ Failed to modify file: {filename}")
    return result
