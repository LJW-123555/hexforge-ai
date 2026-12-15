# HexForge AI — extracted MCP tool wrapper source
# Tool: httpx_probe
# HTTP endpoint: /api/tools/httpx
# Source lines: 3391-3425 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def httpx_probe(targets: str = "", target_file: str = "", ports: str = "", methods: str = "GET", status_code: str = "", content_length: bool = False, output_file: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute HTTPx for HTTP probing with enhanced logging.

    Args:
        targets: Target URLs or IPs
        target_file: File containing targets
        ports: Ports to probe
        methods: HTTP methods to use
        status_code: Filter by status code
        content_length: Show content length
        output_file: Output file path
        additional_args: Additional HTTPx arguments

    Returns:
        HTTP probing results
    """
    data = {
        "targets": targets,
        "target_file": target_file,
        "ports": ports,
        "methods": methods,
        "status_code": status_code,
        "content_length": content_length,
        "output_file": output_file,
        "additional_args": additional_args
    }
    logger.info(f"🌐 Starting HTTPx probing")
    result = hexforge_client.safe_post("api/tools/httpx", data)
    if result.get("success"):
        logger.info(f"✅ HTTPx probing completed")
    else:
        logger.error(f"❌ HTTPx probing failed")
    return result
