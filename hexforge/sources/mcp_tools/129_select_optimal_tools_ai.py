# HexForge AI — extracted MCP tool wrapper source
# Tool: select_optimal_tools_ai
# HTTP endpoint: /api/intelligence/select-tools
# Source lines: 4619-4645 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def select_optimal_tools_ai(target: str, objective: str = "comprehensive") -> Dict[str, Any]:
    """
    Use AI to select optimal security tools based on target analysis and testing objective.

    Args:
        target: Target to analyze
        objective: Testing objective - "comprehensive", "quick", or "stealth"

    Returns:
        AI-selected optimal tools with effectiveness ratings and target profile
    """
    logger.info(f"🎯 Selecting optimal tools for {target} with objective: {objective}")

    data = {
        "target": target,
        "objective": objective
    }
    result = hexforge_client.safe_post("api/intelligence/select-tools", data)

    if result.get("success"):
        tools = result.get("selected_tools", [])
        logger.info(f"✅ AI selected {len(tools)} optimal tools: {', '.join(tools[:3])}{'...' if len(tools) > 3 else ''}")
    else:
        logger.error(f"❌ Tool selection failed for {target}")

    return result
