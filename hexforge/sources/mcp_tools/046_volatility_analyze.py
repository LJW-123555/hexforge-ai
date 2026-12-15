# HexForge AI — extracted MCP tool wrapper source
# Tool: volatility_analyze
# HTTP endpoint: /api/tools/volatility
# Source lines: 1735-1761 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def volatility_analyze(memory_file: str, plugin: str, profile: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Volatility for memory forensics analysis with enhanced logging.

    Args:
        memory_file: Path to memory dump file
        plugin: Volatility plugin to use
        profile: Memory profile to use
        additional_args: Additional Volatility arguments

    Returns:
        Memory forensics analysis results
    """
    data = {
        "memory_file": memory_file,
        "plugin": plugin,
        "profile": profile,
        "additional_args": additional_args
    }
    logger.info(f"🧠 Starting Volatility analysis: {plugin}")
    result = hexforge_client.safe_post("api/tools/volatility", data)
    if result.get("success"):
        logger.info(f"✅ Volatility analysis completed")
    else:
        logger.error(f"❌ Volatility analysis failed")
    return result
