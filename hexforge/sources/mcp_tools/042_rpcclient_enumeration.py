# HexForge AI — extracted MCP tool wrapper source
# Tool: rpcclient_enumeration
# HTTP endpoint: /api/tools/rpcclient
# Source lines: 1602-1634 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def rpcclient_enumeration(target: str, username: str = "", password: str = "",
                         domain: str = "", commands: str = "enumdomusers;enumdomgroups;querydominfo",
                         additional_args: str = "") -> Dict[str, Any]:
    """
    Execute rpcclient for RPC enumeration with enhanced logging.

    Args:
        target: The target IP address
        username: Username for authentication
        password: Password for authentication
        domain: Domain for authentication
        commands: Semicolon-separated RPC commands
        additional_args: Additional rpcclient arguments

    Returns:
        RPC enumeration results
    """
    data = {
        "target": target,
        "username": username,
        "password": password,
        "domain": domain,
        "commands": commands,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting rpcclient: {target}")
    result = hexforge_client.safe_post("api/tools/rpcclient", data)
    if result.get("success"):
        logger.info(f"✅ rpcclient completed for {target}")
    else:
        logger.error(f"❌ rpcclient failed for {target}")
    return result
