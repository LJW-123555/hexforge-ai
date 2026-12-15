# HexForge AI — extracted MCP tool wrapper source
# Tool: anew_data_processing
# HTTP endpoint: /api/tools/anew
# Source lines: 2716-2741 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def anew_data_processing(input_data: str, output_file: str = "",
                        additional_args: str = "") -> Dict[str, Any]:
    """
    Execute anew for appending new lines to files (useful for data processing).

    Args:
        input_data: Input data to process
        output_file: Output file path
        additional_args: Additional anew arguments

    Returns:
        Data processing results with unique line filtering
    """
    data = {
        "input_data": input_data,
        "output_file": output_file,
        "additional_args": additional_args
    }
    logger.info("📝 Starting anew data processing")
    result = hexforge_client.safe_post("api/tools/anew", data)
    if result.get("success"):
        logger.info("✅ anew data processing completed")
    else:
        logger.error("❌ anew data processing failed")
    return result
