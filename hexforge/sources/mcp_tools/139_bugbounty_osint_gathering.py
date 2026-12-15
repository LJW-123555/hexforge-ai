# HexForge AI — extracted MCP tool wrapper source
# Tool: bugbounty_osint_gathering
# HTTP endpoint: /api/bugbounty/osint-workflow
# Source lines: 5003-5026 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def bugbounty_osint_gathering(domain: str) -> Dict[str, Any]:
    """
    Create OSINT (Open Source Intelligence) gathering workflow for bug bounty reconnaissance.

    Args:
        domain: Target domain for OSINT gathering

    Returns:
        OSINT gathering workflow with multiple intelligence phases
    """
    data = {"domain": domain}

    logger.info(f"🎯 Creating OSINT gathering workflow for {domain}")
    result = hexforge_client.safe_post("api/bugbounty/osint-workflow", data)

    if result.get("success"):
        workflow = result.get("workflow", {})
        phases = len(workflow.get("osint_phases", []))
        logger.info(f"✅ OSINT workflow created - {phases} intelligence phases")
    else:
        logger.error(f"❌ Failed to create OSINT workflow for {domain}")

    return result
