# HexForge AI — extracted MCP tool wrapper source
# Tool: create_scan_summary
# HTTP endpoint: /api/visual/summary-report
# Source lines: 4510-4544 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def create_scan_summary(target: str, tools_used: str, vulnerabilities_found: int = 0,
                       execution_time: float = 0.0, findings: str = "") -> Dict[str, Any]:
    """
    Create a comprehensive scan summary report with beautiful visual formatting.

    Args:
        target: Target that was scanned
        tools_used: Comma-separated list of tools used
        vulnerabilities_found: Number of vulnerabilities discovered
        execution_time: Total execution time in seconds
        findings: Additional findings or notes

    Returns:
        Beautiful scan summary report with visual enhancements
    """
    logger.info(f"📊 Creating scan summary for {target}")

    tools_list = [tool.strip() for tool in tools_used.split(",")]

    summary_data = {
        "target": target,
        "tools_used": tools_list,
        "execution_time": execution_time,
        "vulnerabilities": [{"severity": "info"}] * vulnerabilities_found,  # Mock data for count
        "findings": findings
    }

    result = hexforge_client.safe_post("api/visual/summary-report", summary_data)
    if result.get("success"):
        logger.info("✅ Scan summary created successfully")
    else:
        logger.error("❌ Failed to create scan summary")

    return result
