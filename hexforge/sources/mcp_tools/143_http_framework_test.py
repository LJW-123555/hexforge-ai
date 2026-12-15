# HexForge AI — extracted MCP tool wrapper source
# Tool: http_framework_test
# HTTP endpoint: /api/tools/http-framework
# Source lines: 5156-5195 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def http_framework_test(url: str, method: str = "GET", data: dict = {},
                       headers: dict = {}, cookies: dict = {}, action: str = "request") -> Dict[str, Any]:
    """
    Enhanced HTTP testing framework (Burp Suite alternative) for comprehensive web security testing.

    Args:
        url: Target URL to test
        method: HTTP method (GET, POST, PUT, DELETE, etc.)
        data: Request data/parameters
        headers: Custom headers
        cookies: Custom cookies
        action: Action to perform (request, spider, proxy_history, set_rules, set_scope, repeater, intruder)

    Returns:
        HTTP testing results with vulnerability analysis
    """
    data_payload = {
        "url": url,
        "method": method,
        "data": data,
        "headers": headers,
        "cookies": cookies,
        "action": action
    }

    logger.info(f"{HexForgeColors.FIRE_RED}🔥 Starting HTTP Framework {action}: {url}{HexForgeColors.RESET}")
    result = hexforge_client.safe_post("api/tools/http-framework", data_payload)

    if result.get("success"):
        logger.info(f"{HexForgeColors.SUCCESS}✅ HTTP Framework {action} completed for {url}{HexForgeColors.RESET}")

        # Enhanced logging for vulnerabilities found
        if result.get("result", {}).get("vulnerabilities"):
            vuln_count = len(result["result"]["vulnerabilities"])
            logger.info(f"{HexForgeColors.HIGHLIGHT_RED} Found {vuln_count} potential vulnerabilities {HexForgeColors.RESET}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ HTTP Framework {action} failed for {url}{HexForgeColors.RESET}")

    return result
