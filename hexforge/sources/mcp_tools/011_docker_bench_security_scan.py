# HexForge AI — extracted MCP tool wrapper source
# Tool: docker_bench_security_scan
# HTTP endpoint: /api/tools/docker-bench-security
# Source lines: 653-681 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def docker_bench_security_scan(checks: str = "", exclude: str = "",
                              output_file: str = "/tmp/docker-bench-results.json",
                              additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Docker Bench for Security for Docker security assessment.

    Args:
        checks: Specific checks to run
        exclude: Checks to exclude
        output_file: Output file path
        additional_args: Additional Docker Bench arguments

    Returns:
        Docker security assessment results
    """
    data = {
        "checks": checks,
        "exclude": exclude,
        "output_file": output_file,
        "additional_args": additional_args
    }
    logger.info(f"🐳 Starting Docker Bench Security assessment")
    result = hexforge_client.safe_post("api/tools/docker-bench-security", data)
    if result.get("success"):
        logger.info(f"✅ Docker Bench Security completed")
    else:
        logger.error(f"❌ Docker Bench Security failed")
    return result
