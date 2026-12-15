# HexForge AI — extracted MCP tool wrapper source
# Tool: nuclei_scan
# HTTP endpoint: /api/tools/nuclei
# Source lines: 370-415 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def nuclei_scan(target: str, severity: str = "", tags: str = "", template: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Nuclei vulnerability scanner with enhanced logging and real-time progress.

    Args:
        target: The target URL or IP
        severity: Filter by severity (critical,high,medium,low,info)
        tags: Filter by tags (e.g. cve,rce,lfi)
        template: Custom template path
        additional_args: Additional Nuclei arguments

    Returns:
        Scan results with discovered vulnerabilities and telemetry
    """
    data = {
        "target": target,
        "severity": severity,
        "tags": tags,
        "template": template,
        "additional_args": additional_args
    }
    logger.info(f"{HexForgeColors.BLOOD_RED}🔬 Starting Nuclei vulnerability scan: {target}{HexForgeColors.RESET}")

    # Use enhanced error handling by default
    data["use_recovery"] = True
    result = hexforge_client.safe_post("api/tools/nuclei", data)

    if result.get("success"):
        logger.info(f"{HexForgeColors.SUCCESS}✅ Nuclei scan completed for {target}{HexForgeColors.RESET}")

        # Enhanced vulnerability reporting
        if result.get("stdout") and "CRITICAL" in result["stdout"]:
            logger.warning(f"{HexForgeColors.CRITICAL} CRITICAL vulnerabilities detected! {HexForgeColors.RESET}")
        elif result.get("stdout") and "HIGH" in result["stdout"]:
            logger.warning(f"{HexForgeColors.FIRE_RED} HIGH severity vulnerabilities found! {HexForgeColors.RESET}")

        # Check for recovery information
        if result.get("recovery_info", {}).get("recovery_applied"):
            recovery_info = result["recovery_info"]
            attempts = recovery_info.get("attempts_made", 1)
            logger.info(f"{HexForgeColors.HIGHLIGHT_YELLOW} Recovery applied: {attempts} attempts made {HexForgeColors.RESET}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ Nuclei scan failed for {target}{HexForgeColors.RESET}")

    return result
