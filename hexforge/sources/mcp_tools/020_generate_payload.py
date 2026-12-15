# HexForge AI — extracted MCP tool wrapper source
# Tool: generate_payload
# HTTP endpoint: /api/payloads/generate
# Source lines: 910-938 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def generate_payload(payload_type: str = "buffer", size: int = 1024, pattern: str = "A", filename: str = "") -> Dict[str, Any]:
    """
    Generate large payloads for testing and exploitation.

    Args:
        payload_type: Type of payload (buffer, cyclic, random)
        size: Size of the payload in bytes
        pattern: Pattern to use for buffer payloads
        filename: Custom filename (auto-generated if empty)

    Returns:
        Payload generation results
    """
    data = {
        "type": payload_type,
        "size": size,
        "pattern": pattern
    }
    if filename:
        data["filename"] = filename

    logger.info(f"🎯 Generating {payload_type} payload: {size} bytes")
    result = hexforge_client.safe_post("api/payloads/generate", data)
    if result.get("success"):
        logger.info(f"✅ Payload generated successfully")
    else:
        logger.error(f"❌ Failed to generate payload")
    return result
