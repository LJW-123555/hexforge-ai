# HexForge AI — extracted MCP tool wrapper source
# Tool: discover_attack_chains
# HTTP endpoint: /api/vuln-intel/attack-chains
# Source lines: 4082-4114 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def discover_attack_chains(target_software: str, attack_depth: int = 3, include_zero_days: bool = False) -> Dict[str, Any]:
    """
    Discover multi-stage attack chains for target software with vulnerability correlation.

    Args:
        target_software: Target software/system (e.g., "Apache HTTP Server", "Windows Server 2019")
        attack_depth: Maximum number of stages in attack chain (1-5)
        include_zero_days: Include potential zero-day vulnerabilities in analysis

    Returns:
        Attack chains with vulnerability combinations, success probabilities, and exploit availability

    Example:
        discover_attack_chains("Apache HTTP Server 2.4", 4, True)
    """
    data = {
        "target_software": target_software,
        "attack_depth": min(max(attack_depth, 1), 5),  # Clamp between 1-5
        "include_zero_days": include_zero_days
    }
    logger.info(f"🔗 Discovering attack chains for {target_software} | Depth: {attack_depth} | Zero-days: {include_zero_days}")
    result = hexforge_client.safe_post("api/vuln-intel/attack-chains", data)

    if result.get("success"):
        chains = result.get("attack_chain_discovery", {}).get("attack_chains", [])
        enhanced_chains = result.get("attack_chain_discovery", {}).get("enhanced_chains", [])

        logger.info(f"📊 Found {len(chains)} attack chains")
        if enhanced_chains:
            logger.info(f"🎯 Enhanced {len(enhanced_chains)} chains with exploit analysis")

    return result
