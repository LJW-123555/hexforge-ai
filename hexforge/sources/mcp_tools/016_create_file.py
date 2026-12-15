# HexForge AI — extracted MCP tool wrapper source
# Tool: create_file
# HTTP endpoint: /api/files/create
# Source lines: 816-840 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def create_file(filename: str, content: str, binary: bool = False) -> Dict[str, Any]:
    """
    Create a file with specified content on the HexForge server.

    Args:
        filename: Name of the file to create
        content: Content to write to the file
        binary: Whether the content is binary data

    Returns:
        File creation results
    """
    data = {
        "filename": filename,
        "content": content,
        "binary": binary
    }
    logger.info(f"📄 Creating file: {filename}")
    result = hexforge_client.safe_post("api/files/create", data)
    if result.get("success"):
        logger.info(f"✅ File created successfully: {filename}")
    else:
        logger.error(f"❌ Failed to create file: {filename}")
    return result
