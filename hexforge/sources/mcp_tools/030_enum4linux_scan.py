# HexForge AI — extracted MCP tool wrapper source
# Tool: enum4linux_scan
# HTTP endpoint: /api/tools/enum4linux
# Source lines: 1199-1221 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def enum4linux_scan(target: str, additional_args: str = "-a") -> Dict[str, Any]:
    """
    Execute Enum4linux for SMB enumeration with enhanced logging.

    Args:
        target: The target IP address
        additional_args: Additional Enum4linux arguments

    Returns:
        SMB enumeration results
    """
    data = {
        "target": target,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting Enum4linux: {target}")
    result = hexforge_client.safe_post("api/tools/enum4linux", data)
    if result.get("success"):
        logger.info(f"✅ Enum4linux completed for {target}")
    else:
        logger.error(f"❌ Enum4linux failed for {target}")
    return result
