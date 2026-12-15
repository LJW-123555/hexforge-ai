# HexForge AI — extracted MCP tool wrapper source
# Tool: detect_technologies_ai
# HTTP endpoint: /api/intelligence/technology-detection
# Source lines: 4769-4799 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def detect_technologies_ai(target: str) -> Dict[str, Any]:
    """
    Use AI to detect technologies and provide technology-specific testing recommendations.

    Args:
        target: Target to analyze for technology detection

    Returns:
        Detected technologies with AI-generated testing recommendations
    """
    logger.info(f"🔍 Detecting technologies for {target}")

    data = {"target": target}
    result = hexforge_client.safe_post("api/intelligence/technology-detection", data)

    if result.get("success"):
        technologies = result.get("detected_technologies", [])
        cms = result.get("cms_type")
        recommendations = result.get("technology_recommendations", {})

        tech_info = f"Technologies: {', '.join(technologies)}"
        if cms:
            tech_info += f", CMS: {cms}"

        logger.info(f"✅ Technology detection completed - {tech_info}")
        logger.info(f"📋 Generated {len(recommendations)} technology-specific recommendations")
    else:
        logger.error(f"❌ Technology detection failed for {target}")

    return result
