# HexForge AI — extracted MCP tool wrapper source
# Tool: http_set_rules
# HTTP endpoint: /api/tools/http-framework
# Source lines: 5245-5250 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def http_set_rules(rules: list) -> Dict[str, Any]:
    """Set match/replace rules used to rewrite parts of URL/query/headers/body before sending.
    Rule format: {'where':'url|query|headers|body','pattern':'regex','replacement':'string'}"""
    payload = {"action": "set_rules", "rules": rules}
    return hexforge_client.safe_post("api/tools/http-framework", payload)
