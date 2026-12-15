# HexForge AI — extracted MCP tool wrapper source
# Tool: netexec_scan
# HTTP endpoint: /api/tools/netexec
# Source lines: 1253-1285 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def netexec_scan(target: str, protocol: str = "smb", username: str = "", password: str = "", hash_value: str = "", module: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute NetExec (formerly CrackMapExec) for network enumeration with enhanced logging.

    Args:
        target: The target IP or network
        protocol: Protocol to use (smb, ssh, winrm, etc.)
        username: Username for authentication
        password: Password for authentication
        hash_value: Hash for pass-the-hash attacks
        module: NetExec module to execute
        additional_args: Additional NetExec arguments

    Returns:
        Network enumeration results
    """
    data = {
        "target": target,
        "protocol": protocol,
        "username": username,
        "password": password,
        "hash": hash_value,
        "module": module,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting NetExec {protocol} scan: {target}")
    result = hexforge_client.safe_post("api/tools/netexec", data)
    if result.get("success"):
        logger.info(f"✅ NetExec scan completed for {target}")
    else:
        logger.error(f"❌ NetExec scan failed for {target}")
    return result
