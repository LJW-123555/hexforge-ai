# HexForge AI — extracted MCP tool wrapper source
# Tool: gobuster_scan
# HTTP endpoint: /api/tools/gobuster
# Source lines: 326-368 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def gobuster_scan(url: str, mode: str = "dir", wordlist: str = "/usr/share/wordlists/dirb/common.txt", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Gobuster to find directories, DNS subdomains, or virtual hosts with enhanced logging.

    Args:
        url: The target URL
        mode: Scan mode (dir, dns, fuzz, vhost)
        wordlist: Path to wordlist file
        additional_args: Additional Gobuster arguments

    Returns:
        Scan results with enhanced telemetry
    """
    data = {
        "url": url,
        "mode": mode,
        "wordlist": wordlist,
        "additional_args": additional_args
    }
    logger.info(f"{HexForgeColors.CRIMSON}📁 Starting Gobuster {mode} scan: {url}{HexForgeColors.RESET}")

    # Use enhanced error handling by default
    data["use_recovery"] = True
    result = hexforge_client.safe_post("api/tools/gobuster", data)

    if result.get("success"):
        logger.info(f"{HexForgeColors.SUCCESS}✅ Gobuster scan completed for {url}{HexForgeColors.RESET}")

        # Check for recovery information
        if result.get("recovery_info", {}).get("recovery_applied"):
            recovery_info = result["recovery_info"]
            attempts = recovery_info.get("attempts_made", 1)
            logger.info(f"{HexForgeColors.HIGHLIGHT_YELLOW} Recovery applied: {attempts} attempts made {HexForgeColors.RESET}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ Gobuster scan failed for {url}{HexForgeColors.RESET}")

        # Check for alternative tool suggestion
        if result.get("alternative_tool_suggested"):
            alt_tool = result["alternative_tool_suggested"]
            logger.info(f"{HexForgeColors.HIGHLIGHT_BLUE} Alternative tool suggested: {alt_tool} {HexForgeColors.RESET}")

    return result
