# HexForge AI — extracted MCP tool wrapper source
# Tool: httpx_probe
# HTTP endpoint: /api/tools/httpx
# Source lines: 2675-2714 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def httpx_probe(target: str, probe: bool = True, tech_detect: bool = False,
               status_code: bool = False, content_length: bool = False,
               title: bool = False, web_server: bool = False, threads: int = 50,
               additional_args: str = "") -> Dict[str, Any]:
    """
    Execute httpx for fast HTTP probing and technology detection.

    Args:
        target: Target file or single URL
        probe: Enable probing
        tech_detect: Enable technology detection
        status_code: Show status codes
        content_length: Show content length
        title: Show page titles
        web_server: Show web server
        threads: Number of threads
        additional_args: Additional httpx arguments

    Returns:
        Fast HTTP probing results with technology detection
    """
    data = {
        "target": target,
        "probe": probe,
        "tech_detect": tech_detect,
        "status_code": status_code,
        "content_length": content_length,
        "title": title,
        "web_server": web_server,
        "threads": threads,
        "additional_args": additional_args
    }
    logger.info(f"🌍 Starting httpx probe: {target}")
    result = hexforge_client.safe_post("api/tools/httpx", data)
    if result.get("success"):
        logger.info(f"✅ httpx probe completed for {target}")
    else:
        logger.error(f"❌ httpx probe failed for {target}")
    return result
