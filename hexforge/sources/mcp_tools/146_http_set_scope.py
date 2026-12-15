# HexForge AI — extracted MCP tool wrapper source
# Tool: http_set_scope
# HTTP endpoint: /api/tools/http-framework
# Source lines: 5252-5256 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def http_set_scope(host: str, include_subdomains: bool = True) -> Dict[str, Any]:
    """Define in-scope host (and optionally subdomains) so out-of-scope requests are skipped."""
    payload = {"action": "set_scope", "host": host, "include_subdomains": include_subdomains}
    return hexforge_client.safe_post("api/tools/http-framework", payload)
