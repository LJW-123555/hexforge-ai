# HexForge AI — extracted MCP tool wrapper source
# Tool: analyze_target_intelligence
# HTTP endpoint: /api/intelligence/analyze-target
# Source lines: 4595-4617 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def analyze_target_intelligence(target: str) -> Dict[str, Any]:
    """
    Analyze target using AI-powered intelligence to create comprehensive profile.

    Args:
        target: Target URL, IP address, or domain to analyze

    Returns:
        Comprehensive target profile with technology detection, risk assessment, and recommendations
    """
    logger.info(f"🧠 Analyzing target intelligence for: {target}")

    data = {"target": target}
    result = hexforge_client.safe_post("api/intelligence/analyze-target", data)

    if result.get("success"):
        profile = result.get("target_profile", {})
        logger.info(f"✅ Target analysis completed - Type: {profile.get('target_type')}, Risk: {profile.get('risk_level')}")
    else:
        logger.error(f"❌ Target analysis failed for {target}")

    return result
