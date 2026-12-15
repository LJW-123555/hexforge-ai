# HexForge AI — extracted MCP tool wrapper source
# Tool: test_error_recovery
# HTTP endpoint: /api/error-handling/test-recovery
# Source lines: 5373-5412 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def test_error_recovery(tool_name: str, error_type: str = "timeout",
                       target: str = "example.com") -> Dict[str, Any]:
    """
    Test the intelligent error recovery system with simulated failures.

    Args:
        tool_name: Name of tool to simulate error for
        error_type: Type of error to simulate (timeout, permission_denied, network_unreachable, etc.)
        target: Target for the simulated test

    Returns:
        Recovery strategy and system response
    """
    data_payload = {
        "tool_name": tool_name,
        "error_type": error_type,
        "target": target
    }

    logger.info(f"{HexForgeColors.RUBY}🧪 Testing error recovery for {tool_name} with {error_type}{HexForgeColors.RESET}")
    result = hexforge_client.safe_post("api/error-handling/test-recovery", data_payload)

    if result.get("success"):
        recovery_strategy = result.get("recovery_strategy", {})
        action = recovery_strategy.get("action", "unknown")
        success_prob = recovery_strategy.get("success_probability", 0)

        logger.info(f"{HexForgeColors.SUCCESS}✅ Error recovery test completed{HexForgeColors.RESET}")
        logger.info(f"  🔧 Recovery Action: {action}")
        logger.info(f"  📊 Success Probability: {success_prob:.2%}")

        # Log alternative tools if available
        alternatives = result.get("alternative_tools", [])
        if alternatives:
            logger.info(f"  🔄 Alternative Tools: {', '.join(alternatives)}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ Error recovery test failed{HexForgeColors.RESET}")

    return result
