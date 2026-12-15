# HexForge AI — extracted MCP tool wrapper source
# Tool: monitor_cve_feeds
# HTTP endpoint: /api/vuln-intel/cve-monitor
# Source lines: 4012-4041 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def monitor_cve_feeds(hours: int = 24, severity_filter: str = "HIGH,CRITICAL", keywords: str = "") -> Dict[str, Any]:
    """
    Monitor CVE databases for new vulnerabilities with AI analysis.

    Args:
        hours: Hours to look back for new CVEs (default: 24)
        severity_filter: Filter by CVSS severity - comma-separated values (LOW,MEDIUM,HIGH,CRITICAL,ALL)
        keywords: Filter CVEs by keywords in description (comma-separated)

    Returns:
        Latest CVEs with exploitability analysis and threat intelligence

    Example:
        monitor_cve_feeds(48, "CRITICAL", "remote code execution")
    """
    data = {
        "hours": hours,
        "severity_filter": severity_filter,
        "keywords": keywords
    }
    logger.info(f"🔍 Monitoring CVE feeds for last {hours} hours | Severity: {severity_filter}")
    result = hexforge_client.safe_post("api/vuln-intel/cve-monitor", data)

    if result.get("success"):
        cve_count = len(result.get("cve_monitoring", {}).get("cves", []))
        exploit_analysis_count = len(result.get("exploitability_analysis", []))
        logger.info(f"✅ Found {cve_count} CVEs with {exploit_analysis_count} exploitability analyses")

    return result
