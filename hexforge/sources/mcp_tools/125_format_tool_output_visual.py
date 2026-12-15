# HexForge AI — extracted MCP tool wrapper source
# Tool: format_tool_output_visual
# HTTP endpoint: /api/visual/tool-output
# Source lines: 4481-4508 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def format_tool_output_visual(tool_name: str, output: str, success: bool = True) -> Dict[str, Any]:
    """
    Format tool output with beautiful visual styling, syntax highlighting, and structure.

    Args:
        tool_name: Name of the security tool
        output: Raw output from the tool
        success: Whether the tool execution was successful

    Returns:
        Beautifully formatted tool output with visual enhancements
    """
    logger.info(f"🎨 Formatting output for {tool_name}")

    data = {
        "tool": tool_name,
        "output": output,
        "success": success
    }

    result = hexforge_client.safe_post("api/visual/tool-output", data)
    if result.get("success"):
        logger.info(f"✅ Tool output formatted successfully for {tool_name}")
    else:
        logger.error(f"❌ Failed to format tool output for {tool_name}")

    return result
