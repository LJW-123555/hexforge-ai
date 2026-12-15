# HexForge AI — extracted MCP tool wrapper source
# Tool: nmap_scan
# HTTP endpoint: /api/tools/nmap
# Source lines: 283-324 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def nmap_scan(target: str, scan_type: str = "-sV", ports: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute an enhanced Nmap scan against a target with real-time logging.

    Args:
        target: The IP address or hostname to scan
        scan_type: Scan type (e.g., -sV for version detection, -sC for scripts)
        ports: Comma-separated list of ports or port ranges
        additional_args: Additional Nmap arguments

    Returns:
        Scan results with enhanced telemetry
    """
    data = {
        "target": target,
        "scan_type": scan_type,
        "ports": ports,
        "additional_args": additional_args
    }
    logger.info(f"{HexForgeColors.FIRE_RED}🔍 Initiating Nmap scan: {target}{HexForgeColors.RESET}")

    # Use enhanced error handling by default
    data["use_recovery"] = True
    result = hexforge_client.safe_post("api/tools/nmap", data)

    if result.get("success"):
        logger.info(f"{HexForgeColors.SUCCESS}✅ Nmap scan completed successfully for {target}{HexForgeColors.RESET}")

        # Check for recovery information
        if result.get("recovery_info", {}).get("recovery_applied"):
            recovery_info = result["recovery_info"]
            attempts = recovery_info.get("attempts_made", 1)
            logger.info(f"{HexForgeColors.HIGHLIGHT_YELLOW} Recovery applied: {attempts} attempts made {HexForgeColors.RESET}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ Nmap scan failed for {target}{HexForgeColors.RESET}")

        # Check for human escalation
        if result.get("human_escalation"):
            logger.error(f"{HexForgeColors.CRITICAL} HUMAN ESCALATION REQUIRED {HexForgeColors.RESET}")

    return result
