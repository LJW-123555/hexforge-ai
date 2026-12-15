# HexForge AI — extracted MCP tool wrapper source
# Tool: bugbounty_file_upload_testing
# HTTP endpoint: /api/bugbounty/file-upload-testing
# Source lines: 5028-5051 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def bugbounty_file_upload_testing(target_url: str) -> Dict[str, Any]:
    """
    Create file upload vulnerability testing workflow with bypass techniques.

    Args:
        target_url: Target URL with file upload functionality

    Returns:
        File upload testing workflow with malicious files and bypass techniques
    """
    data = {"target_url": target_url}

    logger.info(f"🎯 Creating file upload testing workflow for {target_url}")
    result = hexforge_client.safe_post("api/bugbounty/file-upload-testing", data)

    if result.get("success"):
        workflow = result.get("workflow", {})
        phases = len(workflow.get("test_phases", []))
        logger.info(f"✅ File upload testing workflow created - {phases} test phases")
    else:
        logger.error(f"❌ Failed to create file upload testing workflow for {target_url}")

    return result
