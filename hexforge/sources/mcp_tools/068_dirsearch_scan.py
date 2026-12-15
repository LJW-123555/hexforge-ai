# HexForge AI — extracted MCP tool wrapper source
# Tool: dirsearch_scan
# HTTP endpoint: /api/tools/dirsearch
# Source lines: 2374-2406 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def dirsearch_scan(url: str, extensions: str = "php,html,js,txt,xml,json",
                  wordlist: str = "/usr/share/wordlists/dirsearch/common.txt",
                  threads: int = 30, recursive: bool = False, additional_args: str = "") -> Dict[str, Any]:
    """
    Execute Dirsearch for advanced directory and file discovery with enhanced logging.

    Args:
        url: The target URL
        extensions: File extensions to search for
        wordlist: Wordlist file to use
        threads: Number of threads to use
        recursive: Enable recursive scanning
        additional_args: Additional Dirsearch arguments

    Returns:
        Advanced directory discovery results
    """
    data = {
        "url": url,
        "extensions": extensions,
        "wordlist": wordlist,
        "threads": threads,
        "recursive": recursive,
        "additional_args": additional_args
    }
    logger.info(f"📁 Starting Dirsearch scan: {url}")
    result = hexforge_client.safe_post("api/tools/dirsearch", data)
    if result.get("success"):
        logger.info(f"✅ Dirsearch scan completed for {url}")
    else:
        logger.error(f"❌ Dirsearch scan failed for {url}")
    return result
