# HexForge AI — extracted MCP tool wrapper source
# Tool: responder_credential_harvest
# HTTP endpoint: /api/tools/responder
# Source lines: 1698-1733 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def responder_credential_harvest(interface: str = "eth0", analyze: bool = False,
                               wpad: bool = True, force_wpad_auth: bool = False,
                               fingerprint: bool = False, duration: int = 300,
                               additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Responder for credential harvesting with enhanced logging.

    Args:
        interface: Network interface to use
        analyze: Analyze mode only
        wpad: Enable WPAD rogue proxy
        force_wpad_auth: Force WPAD authentication
        fingerprint: Fingerprint mode
        duration: Duration to run in seconds
        additional_args: Additional Responder arguments

    Returns:
        Credential harvesting results
    """
    data = {
        "interface": interface,
        "analyze": analyze,
        "wpad": wpad,
        "force_wpad_auth": force_wpad_auth,
        "fingerprint": fingerprint,
        "duration": duration,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting Responder on interface: {interface}")
    result = hexforge_client.safe_post("api/tools/responder", data)
    if result.get("success"):
        logger.info(f"✅ Responder completed")
    else:
        logger.error(f"❌ Responder failed")
    return result
