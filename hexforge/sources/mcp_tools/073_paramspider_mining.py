# HexForge AI — extracted MCP tool wrapper source
# Tool: paramspider_mining
# HTTP endpoint: /api/tools/paramspider
# Source lines: 2539-2569 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def paramspider_mining(domain: str, level: int = 2,
                      exclude: str = "png,jpg,gif,jpeg,swf,woff,svg,pdf,css,ico",
                      output: str = "", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute ParamSpider for parameter mining from web archives with enhanced logging.

    Args:
        domain: The target domain
        level: Mining level depth
        exclude: File extensions to exclude
        output: Output file path
        additional_args: Additional ParamSpider arguments

    Returns:
        Parameter mining results from web archives
    """
    data = {
        "domain": domain,
        "level": level,
        "exclude": exclude,
        "output": output,
        "additional_args": additional_args
    }
    logger.info(f"🕷️  Starting ParamSpider mining: {domain}")
    result = hexforge_client.safe_post("api/tools/paramspider", data)
    if result.get("success"):
        logger.info(f"✅ ParamSpider mining completed for {domain}")
    else:
        logger.error(f"❌ ParamSpider mining failed for {domain}")
    return result
