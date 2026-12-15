# HexForge AI — extracted MCP tool wrapper source
# Tool: get_process_dashboard
# HTTP endpoint: /api/processes/dashboard
# Source lines: 3945-3966 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def get_process_dashboard() -> Dict[str, Any]:
    """
    Get enhanced process dashboard with visual status indicators.

    Returns:
        Real-time dashboard with progress bars, system metrics, and process status
    """
    logger.info("📊 Getting process dashboard")
    result = hexforge_client.safe_get("api/processes/dashboard")
    if result.get("success", True) and "total_processes" in result:
        total = result.get("total_processes", 0)
        logger.info(f"✅ Dashboard retrieved: {total} active processes")

        # Log visual summary for better UX
        if total > 0:
            logger.info("📈 Active Processes Summary:")
            for proc in result.get("processes", [])[:3]:  # Show first 3
                logger.info(f"   ├─ PID {proc['pid']}: {proc['progress_bar']} {proc['progress_percent']}")
    else:
        logger.error("❌ Failed to get process dashboard")
    return result
