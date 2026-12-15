# HexForge AI — extracted MCP tool wrapper source
# Tool: install_python_package
# HTTP endpoint: /api/python/install
# Source lines: 944-966 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def install_python_package(package: str, env_name: str = "default") -> Dict[str, Any]:
    """
    Install a Python package in a virtual environment on the HexForge server.

    Args:
        package: Name of the Python package to install
        env_name: Name of the virtual environment

    Returns:
        Package installation results
    """
    data = {
        "package": package,
        "env_name": env_name
    }
    logger.info(f"📦 Installing Python package: {package} in env {env_name}")
    result = hexforge_client.safe_post("api/python/install", data)
    if result.get("success"):
        logger.info(f"✅ Package {package} installed successfully")
    else:
        logger.error(f"❌ Failed to install package {package}")
    return result
