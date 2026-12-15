# HexForge AI — extracted MCP tool wrapper source
# Tool: correlate_threat_intelligence
# HTTP endpoint: /api/vuln-intel/threat-feeds
# Source lines: 4153-4197 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def correlate_threat_intelligence(indicators: str, timeframe: str = "30d", sources: str = "all") -> Dict[str, Any]:
    """
    Correlate threat intelligence across multiple sources with advanced analysis.

    Args:
        indicators: Comma-separated IOCs (IPs, domains, hashes, CVEs, etc.)
        timeframe: Time window for correlation (7d, 30d, 90d, 1y)
        sources: Intelligence sources to query (cve, exploit-db, github, twitter, all)

    Returns:
        Correlated threat intelligence with attribution, timeline, and threat scoring

    Example:
        correlate_threat_intelligence("CVE-2024-1234,192.168.1.100,malware.exe", "90d", "all")
    """
    # Validate timeframe
    valid_timeframes = ["7d", "30d", "90d", "1y"]
    if timeframe not in valid_timeframes:
        timeframe = "30d"

    # Parse indicators
    indicator_list = [i.strip() for i in indicators.split(",") if i.strip()]

    if not indicator_list:
        logger.error("❌ No valid indicators provided")
        return {"success": False, "error": "No valid indicators provided"}

    data = {
        "indicators": indicator_list,
        "timeframe": timeframe,
        "sources": sources
    }
    logger.info(f"🧠 Correlating threat intelligence for {len(indicator_list)} indicators | Timeframe: {timeframe}")
    result = hexforge_client.safe_post("api/vuln-intel/threat-feeds", data)

    if result.get("success"):
        threat_intel = result.get("threat_intelligence", {})
        correlations = len(threat_intel.get("correlations", []))
        threat_score = threat_intel.get("threat_score", 0)

        logger.info(f"📊 Found {correlations} threat correlations")
        logger.info(f"🎯 Overall Threat Score: {threat_score:.1f}/100")

    return result
