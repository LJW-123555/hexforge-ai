# HexForge AI — extracted MCP tool wrapper source
# Tool: smbmap_scan
# HTTP endpoint: /api/tools/smbmap
# Source lines: 1373-1401 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def smbmap_scan(target: str, username: str = "", password: str = "", domain: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute SMBMap for SMB share enumeration with enhanced logging.

    Args:
        target: The target IP address
        username: Username for authentication
        password: Password for authentication
        domain: Domain for authentication
        additional_args: Additional SMBMap arguments

    Returns:
        SMB share enumeration results
    """
    data = {
        "target": target,
        "username": username,
        "password": password,
        "domain": domain,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting SMBMap: {target}")
    result = hexforge_client.safe_post("api/tools/smbmap", data)
    if result.get("success"):
        logger.info(f"✅ SMBMap completed for {target}")
    else:
        logger.error(f"❌ SMBMap failed for {target}")
    return result
