# HexForge AI — extracted MCP tool wrapper source
# Tool: ai_generate_attack_suite
# HTTP endpoint: None
# Source lines: 2879-2934 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def ai_generate_attack_suite(target_url: str, attack_types: str = "xss,sqli,lfi") -> Dict[str, Any]:
    """
    Generate comprehensive attack suite with multiple payload types.

    Args:
        target_url: Target URL for testing
        attack_types: Comma-separated list of attack types

    Returns:
        Comprehensive attack suite with multiple payload types
    """
    attack_list = [attack.strip() for attack in attack_types.split(",")]
    results = {
        "target_url": target_url,
        "attack_types": attack_list,
        "payload_suites": {},
        "summary": {
            "total_payloads": 0,
            "high_risk_payloads": 0,
            "test_cases": 0
        }
    }

    logger.info(f"🚀 Generating comprehensive attack suite for {target_url}")
    logger.info(f"🎯 Attack types: {', '.join(attack_list)}")

    for attack_type in attack_list:
        logger.info(f"🤖 Generating {attack_type} payloads...")

        # Generate payloads for this attack type
        payload_result = self.ai_generate_payload(attack_type, "advanced", "", target_url)

        if payload_result.get("success"):
            payload_data = payload_result.get("ai_payload_generation", {})
            results["payload_suites"][attack_type] = payload_data

            # Update summary
            results["summary"]["total_payloads"] += payload_data.get("payload_count", 0)
            results["summary"]["test_cases"] += len(payload_data.get("test_cases", []))

            # Count high-risk payloads
            for payload_info in payload_data.get("payloads", []):
                if payload_info.get("risk_level") == "HIGH":
                    results["summary"]["high_risk_payloads"] += 1

    logger.info(f"✅ Attack suite generated:")
    logger.info(f"   ├─ Total payloads: {results['summary']['total_payloads']}")
    logger.info(f"   ├─ High-risk payloads: {results['summary']['high_risk_payloads']}")
    logger.info(f"   └─ Test cases: {results['summary']['test_cases']}")

    return {
        "success": True,
        "attack_suite": results,
        "timestamp": time.time()
    }
