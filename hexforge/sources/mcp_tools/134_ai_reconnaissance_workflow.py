# HexForge AI — extracted MCP tool wrapper source
# Tool: ai_reconnaissance_workflow
# HTTP endpoint: /api/intelligence/analyze-target
# Source lines: 4801-4848 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def ai_reconnaissance_workflow(target: str, depth: str = "standard") -> Dict[str, Any]:
    """
    Execute AI-driven reconnaissance workflow with intelligent tool chaining.

    Args:
        target: Target for reconnaissance
        depth: Reconnaissance depth - "surface", "standard", or "deep"

    Returns:
        Comprehensive reconnaissance results with AI-driven insights
    """
    logger.info(f"🕵️  Starting AI reconnaissance workflow for {target} (depth: {depth})")

    # First analyze the target
    analysis_result = hexforge_client.safe_post("api/intelligence/analyze-target", {"target": target})

    if not analysis_result.get("success"):
        return analysis_result

    # Create attack chain for reconnaissance
    objective = "comprehensive" if depth == "deep" else "quick" if depth == "surface" else "comprehensive"
    chain_result = hexforge_client.safe_post("api/intelligence/create-attack-chain", {
        "target": target,
        "objective": objective
    })

    if not chain_result.get("success"):
        return chain_result

    # Execute the reconnaissance
    scan_result = hexforge_client.safe_post("api/intelligence/smart-scan", {
        "target": target,
        "objective": objective,
        "max_tools": 8 if depth == "deep" else 3 if depth == "surface" else 5
    })

    logger.info(f"✅ AI reconnaissance workflow completed for {target}")

    return {
        "success": True,
        "target": target,
        "depth": depth,
        "target_analysis": analysis_result.get("target_profile", {}),
        "attack_chain": chain_result.get("attack_chain", {}),
        "scan_results": scan_result.get("scan_results", {}),
        "timestamp": datetime.now().isoformat()
    }
