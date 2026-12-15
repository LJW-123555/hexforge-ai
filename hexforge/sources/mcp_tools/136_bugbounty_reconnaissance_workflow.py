# HexForge AI — extracted MCP tool wrapper source
# Tool: bugbounty_reconnaissance_workflow
# HTTP endpoint: /api/bugbounty/reconnaissance-workflow
# Source lines: 4910-4941 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def bugbounty_reconnaissance_workflow(domain: str, scope: str = "", out_of_scope: str = "",
                                    program_type: str = "web") -> Dict[str, Any]:
    """
    Create comprehensive reconnaissance workflow for bug bounty hunting.

    Args:
        domain: Target domain for bug bounty
        scope: Comma-separated list of in-scope domains/IPs
        out_of_scope: Comma-separated list of out-of-scope domains/IPs
        program_type: Type of program (web, api, mobile, iot)

    Returns:
        Comprehensive reconnaissance workflow with phases and tools
    """
    data = {
        "domain": domain,
        "scope": scope.split(",") if scope else [],
        "out_of_scope": out_of_scope.split(",") if out_of_scope else [],
        "program_type": program_type
    }

    logger.info(f"🎯 Creating reconnaissance workflow for {domain}")
    result = hexforge_client.safe_post("api/bugbounty/reconnaissance-workflow", data)

    if result.get("success"):
        workflow = result.get("workflow", {})
        logger.info(f"✅ Reconnaissance workflow created - {workflow.get('tools_count', 0)} tools, ~{workflow.get('estimated_time', 0)}s")
    else:
        logger.error(f"❌ Failed to create reconnaissance workflow for {domain}")

    return result
