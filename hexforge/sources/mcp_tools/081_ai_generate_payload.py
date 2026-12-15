# HexForge AI — extracted MCP tool wrapper source
# Tool: ai_generate_payload
# HTTP endpoint: /api/ai/generate_payload
# Source lines: 2803-2842 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def ai_generate_payload(attack_type: str, complexity: str = "basic", technology: str = "", url: str = "") -> Dict[str, Any]:
    """
    Generate AI-powered contextual payloads for security testing.

    Args:
        attack_type: Type of attack (xss, sqli, lfi, cmd_injection, ssti, xxe)
        complexity: Complexity level (basic, advanced, bypass)
        technology: Target technology (php, asp, jsp, python, nodejs)
        url: Target URL for context

    Returns:
        Contextual payloads with risk assessment and test cases
    """
    data = {
        "attack_type": attack_type,
        "complexity": complexity,
        "technology": technology,
        "url": url
    }
    logger.info(f"🤖 Generating AI payloads for {attack_type} attack")
    result = hexforge_client.safe_post("api/ai/generate_payload", data)

    if result.get("success"):
        payload_data = result.get("ai_payload_generation", {})
        count = payload_data.get("payload_count", 0)
        logger.info(f"✅ Generated {count} contextual {attack_type} payloads")

        # Log some example payloads for user awareness
        payloads = payload_data.get("payloads", [])
        if payloads:
            logger.info("🎯 Sample payloads generated:")
            for i, payload_info in enumerate(payloads[:3]):  # Show first 3
                risk = payload_info.get("risk_level", "UNKNOWN")
                context = payload_info.get("context", "basic")
                logger.info(f"   ├─ [{risk}] {context}: {payload_info['payload'][:50]}...")
    else:
        logger.error("❌ AI payload generation failed")

    return result
