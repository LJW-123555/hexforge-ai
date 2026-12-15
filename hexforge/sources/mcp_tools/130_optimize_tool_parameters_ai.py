# HexForge AI — extracted MCP tool wrapper source
# Tool: optimize_tool_parameters_ai
# HTTP endpoint: /api/intelligence/optimize-parameters
# Source lines: 4647-4682 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def optimize_tool_parameters_ai(target: str, tool: str, context: str = "{}") -> Dict[str, Any]:
    """
    Use AI to optimize tool parameters based on target profile and context.

    Args:
        target: Target to test
        tool: Security tool to optimize
        context: JSON string with additional context (stealth, aggressive, etc.)

    Returns:
        AI-optimized parameters for maximum effectiveness
    """
    import json

    logger.info(f"⚙️  Optimizing parameters for {tool} against {target}")

    try:
        context_dict = json.loads(context) if context != "{}" else {}
    except:
        context_dict = {}

    data = {
        "target": target,
        "tool": tool,
        "context": context_dict
    }
    result = hexforge_client.safe_post("api/intelligence/optimize-parameters", data)

    if result.get("success"):
        params = result.get("optimized_parameters", {})
        logger.info(f"✅ Parameters optimized for {tool} - {len(params)} parameters configured")
    else:
        logger.error(f"❌ Parameter optimization failed for {tool}")

    return result
