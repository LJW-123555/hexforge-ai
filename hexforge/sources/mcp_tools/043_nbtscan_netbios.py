# HexForge AI — extracted MCP tool wrapper source
# Tool: nbtscan_netbios
# HTTP endpoint: /api/tools/nbtscan
# Source lines: 1636-1663 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def nbtscan_netbios(target: str, verbose: bool = False, timeout: int = 2,
                   additional_args: str = "") -> Dict[str, Any]:
    """
    Execute nbtscan for NetBIOS name scanning with enhanced logging.

    Args:
        target: The target IP address or range
        verbose: Enable verbose output
        timeout: Timeout in seconds
        additional_args: Additional nbtscan arguments

    Returns:
        NetBIOS name scanning results
    """
    data = {
        "target": target,
        "verbose": verbose,
        "timeout": timeout,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting nbtscan: {target}")
    result = hexforge_client.safe_post("api/tools/nbtscan", data)
    if result.get("success"):
        logger.info(f"✅ nbtscan completed for {target}")
    else:
        logger.error(f"❌ nbtscan failed for {target}")
    return result
