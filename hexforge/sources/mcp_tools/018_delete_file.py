# HexForge AI — extracted MCP tool wrapper source
# Tool: delete_file
# HTTP endpoint: /api/files/delete
# Source lines: 868-888 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def delete_file(filename: str) -> Dict[str, Any]:
    """
    Delete a file or directory on the HexForge server.

    Args:
        filename: Name of the file or directory to delete

    Returns:
        File deletion results
    """
    data = {
        "filename": filename
    }
    logger.info(f"🗑️  Deleting file: {filename}")
    result = hexforge_client.safe_post("api/files/delete", data)
    if result.get("success"):
        logger.info(f"✅ File deleted successfully: {filename}")
    else:
        logger.error(f"❌ Failed to delete file: {filename}")
    return result
