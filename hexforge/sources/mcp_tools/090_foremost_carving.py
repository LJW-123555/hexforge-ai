# HexForge AI — extracted MCP tool wrapper source
# Tool: foremost_carving
# HTTP endpoint: /api/tools/foremost
# Source lines: 3228-3254 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def foremost_carving(input_file: str, output_dir: str = "/tmp/foremost_output", file_types: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Foremost for file carving with enhanced logging.

    Args:
        input_file: Input file or device to carve
        output_dir: Output directory for carved files
        file_types: File types to carve (jpg,gif,png,etc.)
        additional_args: Additional Foremost arguments

    Returns:
        File carving results
    """
    data = {
        "input_file": input_file,
        "output_dir": output_dir,
        "file_types": file_types,
        "additional_args": additional_args
    }
    logger.info(f"📁 Starting Foremost file carving: {input_file}")
    result = hexforge_client.safe_post("api/tools/foremost", data)
    if result.get("success"):
        logger.info(f"✅ Foremost carving completed")
    else:
        logger.error(f"❌ Foremost carving failed")
    return result
