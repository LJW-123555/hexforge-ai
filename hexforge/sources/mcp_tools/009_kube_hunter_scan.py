# HexForge AI — extracted MCP tool wrapper source
# Tool: kube_hunter_scan
# HTTP endpoint: /api/tools/kube-hunter
# Source lines: 586-620 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def kube_hunter_scan(target: str = "", remote: str = "", cidr: str = "",
                    interface: str = "", active: bool = False, report: str = "json",
                    additional_args: str = "") -> Dict[str, Any]:
    """
    Execute kube-hunter for Kubernetes penetration testing.

    Args:
        target: Specific target to scan
        remote: Remote target to scan
        cidr: CIDR range to scan
        interface: Network interface to scan
        active: Enable active hunting (potentially harmful)
        report: Report format (json, yaml)
        additional_args: Additional kube-hunter arguments

    Returns:
        Kubernetes penetration testing results
    """
    data = {
        "target": target,
        "remote": remote,
        "cidr": cidr,
        "interface": interface,
        "active": active,
        "report": report,
        "additional_args": additional_args
    }
    logger.info(f"☁️  Starting kube-hunter Kubernetes scan")
    result = hexforge_client.safe_post("api/tools/kube-hunter", data)
    if result.get("success"):
        logger.info(f"✅ kube-hunter scan completed")
    else:
        logger.error(f"❌ kube-hunter scan failed")
    return result
