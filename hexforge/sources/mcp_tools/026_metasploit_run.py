# HexForge AI — extracted MCP tool wrapper source
# Tool: metasploit_run
# HTTP endpoint: /api/tools/metasploit
# Source lines: 1076-1098 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def metasploit_run(module: str, options: Dict[str, Any] = {}) -> Dict[str, Any]:
    """
    Execute a Metasploit module with enhanced logging.

    Args:
        module: The Metasploit module to use
        options: Dictionary of module options

    Returns:
        Metasploit execution results
    """
    data = {
        "module": module,
        "options": options
    }
    logger.info(f"🚀 Starting Metasploit module: {module}")
    result = hexforge_client.safe_post("api/tools/metasploit", data)
    if result.get("success"):
        logger.info(f"✅ Metasploit module completed: {module}")
    else:
        logger.error(f"❌ Metasploit module failed: {module}")
    return result
