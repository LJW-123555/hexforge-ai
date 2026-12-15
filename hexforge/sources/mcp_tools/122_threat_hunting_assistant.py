# HexForge AI — extracted MCP tool wrapper source
# Tool: threat_hunting_assistant
# HTTP endpoint: None
# Source lines: 4301-4405 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def threat_hunting_assistant(target_environment: str, threat_indicators: str = "", hunt_focus: str = "general") -> Dict[str, Any]:
    """
    AI-powered threat hunting assistant with vulnerability correlation and attack simulation.

    Args:
        target_environment: Environment to hunt in (e.g., "Windows Domain", "Cloud Infrastructure")
        threat_indicators: Known IOCs or suspicious indicators to investigate
        hunt_focus: Focus area (general, apt, ransomware, insider_threat, supply_chain)

    Returns:
        Threat hunting playbook with detection queries, IOCs, and investigation steps

    Example:
        threat_hunting_assistant("Windows Domain", "suspicious_process.exe,192.168.1.100", "apt")
    """
    valid_hunt_focus = ["general", "apt", "ransomware", "insider_threat", "supply_chain"]
    if hunt_focus not in valid_hunt_focus:
        hunt_focus = "general"

    logger.info(f"🔍 Generating threat hunting playbook for {target_environment} | Focus: {hunt_focus}")

    # Parse indicators if provided
    indicators = [i.strip() for i in threat_indicators.split(",") if i.strip()] if threat_indicators else []

    # Generate hunting playbook
    hunting_playbook = {
        "target_environment": target_environment,
        "hunt_focus": hunt_focus,
        "indicators_analyzed": indicators,
        "detection_queries": [],
        "investigation_steps": [],
        "threat_scenarios": [],
        "mitigation_strategies": []
    }

    # Environment-specific detection queries
    if "windows" in target_environment.lower():
        hunting_playbook["detection_queries"] = [
            "Get-WinEvent | Where-Object {$_.Id -eq 4688 -and $_.Message -like '*suspicious*'}",
            "Get-Process | Where-Object {$_.ProcessName -notin @('explorer.exe', 'svchost.exe')}",
            "Get-ItemProperty HKLM:\\Software\\Microsoft\\Windows\\CurrentVersion\\Run",
            "Get-NetTCPConnection | Where-Object {$_.State -eq 'Established' -and $_.RemoteAddress -notlike '10.*'}"
        ]
    elif "cloud" in target_environment.lower():
        hunting_playbook["detection_queries"] = [
            "CloudTrail logs for unusual API calls",
            "Failed authentication attempts from unknown IPs",
            "Privilege escalation events",
            "Data exfiltration indicators"
        ]

    # Focus-specific threat scenarios
    focus_scenarios = {
        "apt": [
            "Spear phishing with weaponized documents",
            "Living-off-the-land techniques",
            "Lateral movement via stolen credentials",
            "Data staging and exfiltration"
        ],
        "ransomware": [
            "Initial access via RDP/VPN",
            "Privilege escalation and persistence",
            "Shadow copy deletion",
            "Encryption and ransom note deployment"
        ],
        "insider_threat": [
            "Unusual data access patterns",
            "After-hours activity",
            "Large data downloads",
            "Access to sensitive systems"
        ]
    }

    hunting_playbook["threat_scenarios"] = focus_scenarios.get(hunt_focus, [
        "Unauthorized access attempts",
        "Suspicious process execution",
        "Network anomalies",
        "Data access violations"
    ])

    # Investigation steps
    hunting_playbook["investigation_steps"] = [
        "1. Validate initial indicators and expand IOC list",
        "2. Run detection queries and analyze results",
        "3. Correlate events across multiple data sources",
        "4. Identify affected systems and user accounts",
        "5. Assess scope and impact of potential compromise",
        "6. Implement containment measures if threat confirmed",
        "7. Document findings and update detection rules"
    ]

    # Correlate with vulnerability intelligence if indicators provided
    if indicators:
        logger.info(f"🧠 Correlating {len(indicators)} indicators with threat intelligence")
        correlation_result = correlate_threat_intelligence(",".join(indicators), "30d", "all")

        if correlation_result.get("success"):
            hunting_playbook["threat_correlation"] = correlation_result.get("threat_intelligence", {})

    logger.info("✅ Threat hunting playbook generated")
    return {
        "success": True,
        "hunting_playbook": hunting_playbook
    }
