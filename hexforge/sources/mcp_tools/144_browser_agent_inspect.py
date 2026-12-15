# HexForge AI — extracted MCP tool wrapper source
# Tool: browser_agent_inspect
# HTTP endpoint: /api/tools/browser-agent
# Source lines: 5197-5242 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def browser_agent_inspect(url: str, headless: bool = True, wait_time: int = 5,
                         action: str = "navigate", proxy_port: int = None, active_tests: bool = False) -> Dict[str, Any]:
    """
    AI-powered browser agent for comprehensive web application inspection and security analysis.

    Args:
        url: Target URL to inspect
        headless: Run browser in headless mode
        wait_time: Time to wait after page load
        action: Action to perform (navigate, screenshot, close, status)
        proxy_port: Optional proxy port for request interception
        active_tests: Run lightweight active reflected XSS tests (safe GET-only)

    Returns:
        Browser inspection results with security analysis
    """
    data_payload = {
        "url": url,
        "headless": headless,
        "wait_time": wait_time,
        "action": action,
        "proxy_port": proxy_port,
        "active_tests": active_tests
    }

    logger.info(f"{HexForgeColors.CRIMSON}🌐 Starting Browser Agent {action}: {url}{HexForgeColors.RESET}")
    result = hexforge_client.safe_post("api/tools/browser-agent", data_payload)

    if result.get("success"):
        logger.info(f"{HexForgeColors.SUCCESS}✅ Browser Agent {action} completed for {url}{HexForgeColors.RESET}")

        # Enhanced logging for security analysis
        if action == "navigate" and result.get("result", {}).get("security_analysis"):
            security_analysis = result["result"]["security_analysis"]
            issues_count = security_analysis.get("total_issues", 0)
            security_score = security_analysis.get("security_score", 0)

            if issues_count > 0:
                logger.warning(f"{HexForgeColors.HIGHLIGHT_YELLOW} Security Issues: {issues_count} | Score: {security_score}/100 {HexForgeColors.RESET}")
            else:
                logger.info(f"{HexForgeColors.HIGHLIGHT_GREEN} No security issues found | Score: {security_score}/100 {HexForgeColors.RESET}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ Browser Agent {action} failed for {url}{HexForgeColors.RESET}")

    return result
