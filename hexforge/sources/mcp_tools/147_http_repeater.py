# HexForge AI — extracted MCP tool wrapper source
# Tool: http_repeater
# HTTP endpoint: /api/tools/http-framework
# Source lines: 5258-5262 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def http_repeater(request_spec: dict) -> Dict[str, Any]:
    """Send a crafted request (Burp Repeater equivalent). request_spec keys: url, method, headers, cookies, data."""
    payload = {"action": "repeater", "request": request_spec}
    return hexforge_client.safe_post("api/tools/http-framework", payload)
