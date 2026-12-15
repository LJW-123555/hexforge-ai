# HexForge AI — extracted MCP tool wrapper source
# Tool: enum4linux_ng_advanced
# HTTP endpoint: /api/tools/enum4linux-ng
# Source lines: 1561-1600 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def enum4linux_ng_advanced(target: str, username: str = "", password: str = "",
                           domain: str = "", shares: bool = True, users: bool = True,
                           groups: bool = True, policy: bool = True,
                           additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Enum4linux-ng for advanced SMB enumeration with enhanced logging.

    Args:
        target: The target IP address
        username: Username for authentication
        password: Password for authentication
        domain: Domain for authentication
        shares: Enumerate shares
        users: Enumerate users
        groups: Enumerate groups
        policy: Enumerate policies
        additional_args: Additional Enum4linux-ng arguments

    Returns:
        Advanced SMB enumeration results
    """
    data = {
        "target": target,
        "username": username,
        "password": password,
        "domain": domain,
        "shares": shares,
        "users": users,
        "groups": groups,
        "policy": policy,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting Enum4linux-ng: {target}")
    result = hexforge_client.safe_post("api/tools/enum4linux-ng", data)
    if result.get("success"):
        logger.info(f"✅ Enum4linux-ng completed for {target}")
    else:
        logger.error(f"❌ Enum4linux-ng failed for {target}")
    return result
