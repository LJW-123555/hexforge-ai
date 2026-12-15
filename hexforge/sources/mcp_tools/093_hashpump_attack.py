# HexForge AI — extracted MCP tool wrapper source
# Tool: hashpump_attack
# HTTP endpoint: /api/tools/hashpump
# Source lines: 3316-3344 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def hashpump_attack(signature: str, data: str, key_length: str, append_data: str, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute HashPump for hash length extension attacks with enhanced logging.

    Args:
        signature: Original hash signature
        data: Original data
        key_length: Length of secret key
        append_data: Data to append
        additional_args: Additional HashPump arguments

    Returns:
        Hash length extension attack results
    """
    data = {
        "signature": signature,
        "data": data,
        "key_length": key_length,
        "append_data": append_data,
        "additional_args": additional_args
    }
    logger.info(f"🔐 Starting HashPump attack")
    result = hexforge_client.safe_post("api/tools/hashpump", data)
    if result.get("success"):
        logger.info(f"✅ HashPump attack completed")
    else:
        logger.error(f"❌ HashPump attack failed")
    return result
