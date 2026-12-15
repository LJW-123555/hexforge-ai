# HexForge AI — extracted MCP tool wrapper source
# Tool: create_attack_chain_ai
# HTTP endpoint: /api/intelligence/create-attack-chain
# Source lines: 4684-4714 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def create_attack_chain_ai(target: str, objective: str = "comprehensive") -> Dict[str, Any]:
    """
    Create an intelligent attack chain using AI-driven tool sequencing and optimization.

    Args:
        target: Target for the attack chain
        objective: Attack objective - "comprehensive", "quick", or "stealth"

    Returns:
        AI-generated attack chain with success probability and time estimates
    """
    logger.info(f"⚔️  Creating AI-driven attack chain for {target}")

    data = {
        "target": target,
        "objective": objective
    }
    result = hexforge_client.safe_post("api/intelligence/create-attack-chain", data)

    if result.get("success"):
        chain = result.get("attack_chain", {})
        steps = len(chain.get("steps", []))
        success_prob = chain.get("success_probability", 0)
        estimated_time = chain.get("estimated_time", 0)

        logger.info(f"✅ Attack chain created - {steps} steps, {success_prob:.2f} success probability, ~{estimated_time}s")
    else:
        logger.error(f"❌ Attack chain creation failed for {target}")

    return result
