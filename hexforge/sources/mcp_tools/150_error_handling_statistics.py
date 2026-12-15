# HexForge AI — extracted MCP tool wrapper source
# Tool: error_handling_statistics
# HTTP endpoint: /api/error-handling/statistics
# Source lines: 5342-5371 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def error_handling_statistics() -> Dict[str, Any]:
    """
    Get intelligent error handling system statistics and recent error patterns.

    Returns:
        Error handling statistics and patterns
    """
    logger.info(f"{HexForgeColors.ELECTRIC_PURPLE}📊 Retrieving error handling statistics{HexForgeColors.RESET}")
    result = hexforge_client.safe_get("api/error-handling/statistics")

    if result.get("success"):
        stats = result.get("statistics", {})
        total_errors = stats.get("total_errors", 0)
        recent_errors = stats.get("recent_errors_count", 0)

        logger.info(f"{HexForgeColors.SUCCESS}✅ Error statistics retrieved{HexForgeColors.RESET}")
        logger.info(f"  📈 Total Errors: {total_errors}")
        logger.info(f"  🕒 Recent Errors: {recent_errors}")

        # Log error breakdown by type
        error_counts = stats.get("error_counts_by_type", {})
        if error_counts:
            logger.info(f"{HexForgeColors.HIGHLIGHT_BLUE} ERROR BREAKDOWN {HexForgeColors.RESET}")
            for error_type, count in error_counts.items():
                                      logger.info(f"  {HexForgeColors.FIRE_RED}{error_type}: {count}{HexForgeColors.RESET}")
    else:
        logger.error(f"{HexForgeColors.ERROR}❌ Failed to retrieve error statistics{HexForgeColors.RESET}")

    return result
