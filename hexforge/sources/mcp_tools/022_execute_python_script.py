# HexForge AI — extracted MCP tool wrapper source
# Tool: execute_python_script
# HTTP endpoint: /api/python/execute
# Source lines: 968-994 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def execute_python_script(script: str, env_name: str = "default", filename: str = "") -> Dict[str, Any]:
    """
    Execute a Python script in a virtual environment on the HexForge server.

    Args:
        script: Python script content to execute
        env_name: Name of the virtual environment
        filename: Custom script filename (auto-generated if empty)

    Returns:
        Script execution results
    """
    data = {
        "script": script,
        "env_name": env_name
    }
    if filename:
        data["filename"] = filename

    logger.info(f"🐍 Executing Python script in env {env_name}")
    result = hexforge_client.safe_post("api/python/execute", data)
    if result.get("success"):
        logger.info(f"✅ Python script executed successfully")
    else:
        logger.error(f"❌ Python script execution failed")
    return result
