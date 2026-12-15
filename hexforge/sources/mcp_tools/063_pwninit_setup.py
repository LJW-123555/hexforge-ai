# HexForge AI — extracted MCP tool wrapper source
# Tool: pwninit_setup
# HTTP endpoint: /api/tools/pwninit
# Source lines: 2233-2262 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def pwninit_setup(binary: str, libc: str = "", ld: str = "",
                 template_type: str = "python", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute pwninit for CTF binary exploitation setup.

    Args:
        binary: Binary file to set up
        libc: Libc file to use
        ld: Loader file to use
        template_type: Template type (python, c)
        additional_args: Additional pwninit arguments

    Returns:
        CTF binary exploitation setup results
    """
    data = {
        "binary": binary,
        "libc": libc,
        "ld": ld,
        "template_type": template_type,
        "additional_args": additional_args
    }
    logger.info(f"🔧 Starting pwninit setup: {binary}")
    result = hexforge_client.safe_post("api/tools/pwninit", data)
    if result.get("success"):
        logger.info(f"✅ pwninit setup completed")
    else:
        logger.error(f"❌ pwninit setup failed")
    return result
