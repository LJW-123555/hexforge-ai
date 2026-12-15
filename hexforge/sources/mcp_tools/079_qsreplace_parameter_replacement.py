# HexForge AI — extracted MCP tool wrapper source
# Tool: qsreplace_parameter_replacement
# HTTP endpoint: /api/tools/qsreplace
# Source lines: 2743-2768 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def qsreplace_parameter_replacement(urls: str, replacement: str = "FUZZ",
                                   additional_args: str = "") -> Dict[str, Any]:
    """
    Execute qsreplace for query string parameter replacement.

    Args:
        urls: URLs to process
        replacement: Replacement string for parameters
        additional_args: Additional qsreplace arguments

    Returns:
        Parameter replacement results for fuzzing
    """
    data = {
        "urls": urls,
        "replacement": replacement,
        "additional_args": additional_args
    }
    logger.info("🔄 Starting qsreplace parameter replacement")
    result = hexforge_client.safe_post("api/tools/qsreplace", data)
    if result.get("success"):
        logger.info("✅ qsreplace parameter replacement completed")
    else:
        logger.error("❌ qsreplace parameter replacement failed")
    return result
