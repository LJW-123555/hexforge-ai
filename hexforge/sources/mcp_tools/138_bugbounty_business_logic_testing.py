# HexForge AI — extracted MCP tool wrapper source
# Tool: bugbounty_business_logic_testing
# HTTP endpoint: /api/bugbounty/business-logic-workflow
# Source lines: 4974-5001 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def bugbounty_business_logic_testing(domain: str, program_type: str = "web") -> Dict[str, Any]:
    """
    Create business logic testing workflow for advanced bug bounty hunting.

    Args:
        domain: Target domain for bug bounty
        program_type: Type of program (web, api, mobile)

    Returns:
        Business logic testing workflow with manual and automated tests
    """
    data = {
        "domain": domain,
        "program_type": program_type
    }

    logger.info(f"🎯 Creating business logic testing workflow for {domain}")
    result = hexforge_client.safe_post("api/bugbounty/business-logic-workflow", data)

    if result.get("success"):
        workflow = result.get("workflow", {})
        test_count = sum(len(category["tests"]) for category in workflow.get("business_logic_tests", []))
        logger.info(f"✅ Business logic testing workflow created - {test_count} tests")
    else:
        logger.error(f"❌ Failed to create business logic testing workflow for {domain}")

    return result
