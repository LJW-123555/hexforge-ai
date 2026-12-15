# HexForge AI — extracted MCP tool wrapper source
# Tool: checkov_iac_scan
# HTTP endpoint: /api/tools/checkov
# Source lines: 744-776 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def checkov_iac_scan(directory: str = ".", framework: str = "", check: str = "",
                    skip_check: str = "", output_format: str = "json",
                    additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Checkov for infrastructure as code security scanning.

    Args:
        directory: Directory to scan
        framework: Framework to scan (terraform, cloudformation, kubernetes, etc.)
        check: Specific check to run
        skip_check: Check to skip
        output_format: Output format (json, yaml, cli)
        additional_args: Additional Checkov arguments

    Returns:
        Infrastructure as code security scanning results
    """
    data = {
        "directory": directory,
        "framework": framework,
        "check": check,
        "skip_check": skip_check,
        "output_format": output_format,
        "additional_args": additional_args
    }
    logger.info(f"🔍 Starting Checkov IaC scan: {directory}")
    result = hexforge_client.safe_post("api/tools/checkov", data)
    if result.get("success"):
        logger.info(f"✅ Checkov scan completed")
    else:
        logger.error(f"❌ Checkov scan failed")
    return result
