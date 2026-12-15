# HexForge AI — extracted MCP tool wrapper source
# Tool: bugbounty_comprehensive_assessment
# HTTP endpoint: /api/bugbounty/comprehensive-assessment
# Source lines: 5053-5089 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def bugbounty_comprehensive_assessment(domain: str, scope: str = "",
                                     priority_vulns: str = "rce,sqli,xss,idor,ssrf",
                                     include_osint: bool = True,
                                     include_business_logic: bool = True) -> Dict[str, Any]:
    """
    Create comprehensive bug bounty assessment combining all specialized workflows.

    Args:
        domain: Target domain for bug bounty
        scope: Comma-separated list of in-scope domains/IPs
        priority_vulns: Comma-separated list of priority vulnerability types
        include_osint: Include OSINT gathering workflow
        include_business_logic: Include business logic testing workflow

    Returns:
        Comprehensive bug bounty assessment with all workflows and summary
    """
    data = {
        "domain": domain,
        "scope": scope.split(",") if scope else [],
        "priority_vulns": priority_vulns.split(",") if priority_vulns else [],
        "include_osint": include_osint,
        "include_business_logic": include_business_logic
    }

    logger.info(f"🎯 Creating comprehensive bug bounty assessment for {domain}")
    result = hexforge_client.safe_post("api/bugbounty/comprehensive-assessment", data)

    if result.get("success"):
        assessment = result.get("assessment", {})
        summary = assessment.get("summary", {})
        logger.info(f"✅ Comprehensive assessment created - {summary.get('workflow_count', 0)} workflows, ~{summary.get('total_estimated_time', 0)}s")
    else:
        logger.error(f"❌ Failed to create comprehensive assessment for {domain}")

    return result
