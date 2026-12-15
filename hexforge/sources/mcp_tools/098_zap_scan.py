# HexForge AI — extracted MCP tool wrapper source
# Tool: zap_scan
# HTTP endpoint: /api/tools/zap
# Source lines: 3497-3533 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def zap_scan(target: str = "", scan_type: str = "baseline", api_key: str = "", daemon: bool = False, port: str = "8090", host: str = "0.0.0.0", format_type: str = "xml", output_file: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute OWASP ZAP with enhanced logging.

    Args:
        target: Target URL
        scan_type: Type of scan (baseline, full, api)
        api_key: ZAP API key
        daemon: Run in daemon mode
        port: Port for ZAP daemon
        host: Host for ZAP daemon
        format_type: Output format (xml, json, html)
        output_file: Output file path
        additional_args: Additional ZAP arguments

    Returns:
        ZAP scan results
    """
    data = {
        "target": target,
        "scan_type": scan_type,
        "api_key": api_key,
        "daemon": daemon,
        "port": port,
        "host": host,
        "format": format_type,
        "output_file": output_file,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting ZAP scan: {target}")
    result = hexforge_client.safe_post("api/tools/zap", data)
    if result.get("success"):
        logger.info(f"✅ ZAP scan completed for {target}")
    else:
        logger.error(f"❌ ZAP scan failed for {target}")
    return result
