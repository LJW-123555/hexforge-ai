# HexForge AI — extracted MCP tool wrapper source
# Tool: api_fuzzer
# HTTP endpoint: /api/tools/api_fuzzer
# Source lines: 2940-2974 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def api_fuzzer(base_url: str, endpoints: str = "", methods: str = "GET,POST,PUT,DELETE", wordlist: str = "/usr/share/wordlists/api/api-endpoints.txt") -> Dict[str, Any]:
    """
    Advanced API endpoint fuzzing with intelligent parameter discovery.

    Args:
        base_url: Base URL of the API
        endpoints: Comma-separated list of specific endpoints to test
        methods: HTTP methods to test (comma-separated)
        wordlist: Wordlist for endpoint discovery

    Returns:
        API fuzzing results with endpoint discovery and vulnerability assessment
    """
    data = {
        "base_url": base_url,
        "endpoints": [e.strip() for e in endpoints.split(",") if e.strip()] if endpoints else [],
        "methods": [m.strip() for m in methods.split(",")],
        "wordlist": wordlist
    }

    logger.info(f"🔍 Starting API fuzzing: {base_url}")
    result = hexforge_client.safe_post("api/tools/api_fuzzer", data)

    if result.get("success"):
        fuzzing_type = result.get("fuzzing_type", "unknown")
        if fuzzing_type == "endpoint_testing":
            endpoint_count = len(result.get("results", []))
            logger.info(f"✅ API endpoint testing completed: {endpoint_count} endpoints tested")
        else:
            logger.info(f"✅ API endpoint discovery completed")
    else:
        logger.error("❌ API fuzzing failed")

    return result
