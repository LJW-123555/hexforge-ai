# HexForge AI — extracted MCP tool wrapper source
# Tool: ai_test_payload
# HTTP endpoint: /api/ai/test_payload
# Source lines: 2844-2877 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def ai_test_payload(payload: str, target_url: str, method: str = "GET") -> Dict[str, Any]:
    """
    Test generated payload against target with AI analysis.

    Args:
        payload: The payload to test
        target_url: Target URL to test against
        method: HTTP method (GET, POST)

    Returns:
        Test results with AI analysis and vulnerability assessment
    """
    data = {
        "payload": payload,
        "target_url": target_url,
        "method": method
    }
    logger.info(f"🧪 Testing AI payload against {target_url}")
    result = hexforge_client.safe_post("api/ai/test_payload", data)

    if result.get("success"):
        analysis = result.get("ai_analysis", {})
        potential_vuln = analysis.get("potential_vulnerability", False)
        logger.info(f"🔍 Payload test completed | Vulnerability detected: {potential_vuln}")

        if potential_vuln:
            logger.warning("⚠️  Potential vulnerability found! Review the response carefully.")
        else:
            logger.info("✅ No obvious vulnerability indicators detected")
    else:
        logger.error("❌ Payload testing failed")

    return result
