# HexForge AI — extracted MCP tool wrapper source
# Tool: ropgadget_search
# HTTP endpoint: /api/tools/ropgadget
# Source lines: 1879-1903 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def ropgadget_search(binary: str, gadget_type: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Search for ROP gadgets in a binary using ROPgadget with enhanced logging.

    Args:
        binary: Path to the binary file
        gadget_type: Type of gadgets to search for
        additional_args: Additional ROPgadget arguments

    Returns:
        ROP gadget search results
    """
    data = {
        "binary": binary,
        "gadget_type": gadget_type,
        "additional_args": additional_args
    }
    logger.info(f"🔧 Starting ROPgadget search: {binary}")
    result = hexforge_client.safe_post("api/tools/ropgadget", data)
    if result.get("success"):
        logger.info(f"✅ ROPgadget search completed for {binary}")
    else:
        logger.error(f"❌ ROPgadget search failed for {binary}")
    return result
