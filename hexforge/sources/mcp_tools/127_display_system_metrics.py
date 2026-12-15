# HexForge AI — extracted MCP tool wrapper source
# Tool: display_system_metrics
# HTTP endpoint: /api/telemetry
# Source lines: 4546-4589 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def display_system_metrics() -> Dict[str, Any]:
    """
    Display current system metrics and performance indicators with visual formatting.

    Returns:
        System metrics with beautiful visual presentation
    """
    logger.info("📈 Fetching system metrics")

    # Get telemetry data
    telemetry_result = hexforge_client.safe_get("api/telemetry")

    if telemetry_result.get("success", True):
        logger.info("✅ System metrics retrieved successfully")

        # Format the metrics for better display
        metrics = telemetry_result.get("system_metrics", {})
        stats = {
            "cpu_percent": metrics.get("cpu_percent", 0),
            "memory_percent": metrics.get("memory_percent", 0),
            "disk_usage": metrics.get("disk_usage", 0),
            "uptime_seconds": telemetry_result.get("uptime_seconds", 0),
            "commands_executed": telemetry_result.get("commands_executed", 0),
            "success_rate": telemetry_result.get("success_rate", "0%")
        }

        return {
            "success": True,
            "metrics": stats,
            "formatted_display": f"""
🖥️  System Performance Metrics:
├─ CPU Usage: {stats['cpu_percent']:.1f}%
├─ Memory Usage: {stats['memory_percent']:.1f}%
├─ Disk Usage: {stats['disk_usage']:.1f}%
├─ Uptime: {stats['uptime_seconds']:.0f}s
├─ Commands Executed: {stats['commands_executed']}
└─ Success Rate: {stats['success_rate']}
""",
            "timestamp": telemetry_result.get("timestamp", "")
        }
    else:
        logger.error("❌ Failed to retrieve system metrics")
        return telemetry_result
