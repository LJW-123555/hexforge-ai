# HexForge AI — extracted MCP tool wrapper source
# Tool: http_intruder
# HTTP endpoint: /api/tools/http-framework
# Source lines: 5264-5279 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def http_intruder(url: str, method: str = "GET", location: str = "query", params: list = None,
                  payloads: list = None, base_data: dict = None, max_requests: int = 100) -> Dict[str, Any]:
    """Simple Intruder (sniper) fuzzing. Iterates payloads over each param individually.
    location: query|body|headers|cookie."""
    payload = {
        "action": "intruder",
        "url": url,
        "method": method,
        "location": location,
        "params": params or [],
        "payloads": payloads or [],
        "base_data": base_data or {},
        "max_requests": max_requests
    }
    return hexforge_client.safe_post("api/tools/http-framework", payload)
