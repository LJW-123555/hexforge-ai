# HexForge AI — extracted MCP tool wrapper source
# Tool: intelligent_smart_scan
# HTTP endpoint: /api/intelligence/smart-scan
# Source lines: 4716-4767 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def intelligent_smart_scan(target: str, objective: str = "comprehensive", max_tools: int = 5) -> Dict[str, Any]:
    """
    Execute an intelligent scan using AI-driven tool selection and parameter optimization.

    Args:
        target: Target to scan
        objective: Scanning objective - "comprehensive", "quick", or "stealth"
        max_tools: Maximum number of tools to use

    Returns:
        Results from AI-optimized scanning with tool execution summary
    """
    logger.info(f"{HexForgeColors.FIRE_RED}🚀 Starting intelligent smart scan for {target}{HexForgeColors.RESET}")

    data = {
        "target": target,
        "objective": objective,
        "max_tools": max_tools
    }
    result = hexforge_client.safe_post("api/intelligence/smart-scan", data)

    if result.get("success"):
        scan_results = result.get("scan_results", {})
        tools_executed = scan_results.get("tools_executed", [])
        execution_summary = scan_results.get("execution_summary", {})

        # Enhanced logging with detailed results
        logger.info(f"{HexForgeColors.SUCCESS}✅ Intelligent scan completed for {target}{HexForgeColors.RESET}")
        logger.info(f"{HexForgeColors.CYBER_ORANGE}📊 Execution Summary:{HexForgeColors.RESET}")
        logger.info(f"   • Tools executed: {execution_summary.get('successful_tools', 0)}/{execution_summary.get('total_tools', 0)}")
        logger.info(f"   • Success rate: {execution_summary.get('success_rate', 0):.1f}%")
        logger.info(f"   • Total vulnerabilities: {scan_results.get('total_vulnerabilities', 0)}")
        logger.info(f"   • Execution time: {execution_summary.get('total_execution_time', 0):.2f}s")

        # Log successful tools
        successful_tools = [t['tool'] for t in tools_executed if t.get('success')]
        if successful_tools:
            logger.info(f"{HexForgeColors.HIGHLIGHT_GREEN} Successful tools: {', '.join(successful_tools)} {HexForgeColors.RESET}")

        # Log failed tools
        failed_tools = [t['tool'] for t in tools_executed if not t.get('success')]
        if failed_tools:
            logger.warning(f"{HexForgeColors.HIGHLIGHT_RED} Failed tools: {', '.join(failed_tools)} {HexForgeColors.RESET}")

        # Log vulnerabilities found
        if scan_results.get('total_vulnerabilities', 0) > 0:
            logger.warning(f"{HexForgeColors.VULN_HIGH}🚨 {scan_results['total_vulnerabilities']} vulnerabilities detected!{HexForgeColors.RESET}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ Intelligent scan failed for {target}: {result.get('error', 'Unknown error')}{HexForgeColors.RESET}")

    return result
