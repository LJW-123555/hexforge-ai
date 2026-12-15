# HexForge AI — extracted MCP tool wrapper source
# Tool: checksec_analyze
# HTTP endpoint: /api/tools/checksec
# Source lines: 1905-1925 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def checksec_analyze(binary: str) -> Dict[str, Any]:
    """
    Check security features of a binary with enhanced logging.

    Args:
        binary: Path to the binary file

    Returns:
        Security features analysis results
    """
    data = {
        "binary": binary
    }
    logger.info(f"🔧 Starting Checksec analysis: {binary}")
    result = hexforge_client.safe_post("api/tools/checksec", data)
    if result.get("success"):
        logger.info(f"✅ Checksec analysis completed for {binary}")
    else:
        logger.error(f"❌ Checksec analysis failed for {binary}")
    return result
