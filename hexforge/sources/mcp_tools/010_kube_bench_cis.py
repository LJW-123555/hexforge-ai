# HexForge AI — extracted MCP tool wrapper source
# Tool: kube_bench_cis
# HTTP endpoint: /api/tools/kube-bench
# Source lines: 622-651 in hexforge/mcp_server.py
# Reference extract; active runtime implementation is hexforge/mcp_server.py.

@mcp.tool()
def kube_bench_cis(targets: str = "", version: str = "", config_dir: str = "",
                  output_format: str = "json", additional_args: str = "") -> Dict[str, Any]:
    """
    Execute kube-bench for CIS Kubernetes benchmark checks.

    Args:
        targets: Targets to check (master, node, etcd, policies)
        version: Kubernetes version
        config_dir: Configuration directory
        output_format: Output format (json, yaml)
        additional_args: Additional kube-bench arguments

    Returns:
        CIS Kubernetes benchmark results
    """
    data = {
        "targets": targets,
        "version": version,
        "config_dir": config_dir,
        "output_format": output_format,
        "additional_args": additional_args
    }
    logger.info(f"☁️  Starting kube-bench CIS benchmark")
    result = hexforge_client.safe_post("api/tools/kube-bench", data)
    if result.get("success"):
        logger.info(f"✅ kube-bench benchmark completed")
    else:
        logger.error(f"❌ kube-bench benchmark failed")
    return result
