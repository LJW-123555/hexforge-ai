"""Stdlib unittest suite for HexForge AI."""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from hexforge import __version__, catalog  # noqa: E402


class CatalogTests(unittest.TestCase):
    def test_counts(self) -> None:
        info = catalog.summary()
        c = info["counts"]
        self.assertEqual(__version__, "1.0.0")
        self.assertEqual(c["mcp_tool_definitions"], 151)
        self.assertEqual(c["mcp_tool_unique_names"], 150)
        self.assertEqual(c["http_routes"], 156)
        self.assertEqual(c["server_all_functions"], 448)
        self.assertEqual(c["server_all_classes"], 44)
        self.assertEqual(c["mcp_all_functions"], 160)
        self.assertEqual(c["mcp_all_classes"], 3)
        self.assertEqual(info["method_counts"]["POST"], 139)
        self.assertEqual(info["method_counts"]["GET"], 16)
        self.assertEqual(info["method_counts"]["DELETE"], 1)

    def test_extracted_sources_match_entries(self) -> None:
        all_tools = catalog.load_catalog()["mcp_tools"]
        all_routes = catalog.load_catalog()["http_routes"]
        self.assertEqual(len(list((ROOT / "hexforge" / "sources" / "mcp_tools").glob("*.py"))), 151)
        self.assertEqual(len(list((ROOT / "hexforge" / "sources" / "http_routes").glob("*.py"))), 156)

        nmap = catalog.get_tool("nmap_scan")
        self.assertIsNotNone(nmap)
        self.assertEqual(nmap["endpoint"], "/api/tools/nmap")
        self.assertIn("def nmap_scan", catalog.read_source(nmap))

        # The duplicate httpx_probe is preserved as two distinct definitions.
        httpx_defs = catalog.get_tools("httpx_probe")
        self.assertEqual(len(httpx_defs), 2)
        self.assertNotEqual(httpx_defs[0]["line_start"], httpx_defs[1]["line_start"])

        cmd = catalog.get_tool("execute_command")
        self.assertEqual(cmd["endpoint"], "/api/command")
        self.assertIn("def execute_command", catalog.read_source(cmd))

        # No dict.get() / result.get("success") junk in extracted endpoint calls.
        for tool in all_tools:
            for call in tool["endpoint_calls"]:
                self.assertNotEqual(call["endpoint"], "/success")
                self.assertIn(call["method"], ("safe_get", "safe_post"))

        route = catalog.get_route("/api/command")
        self.assertIsNotNone(route)
        self.assertEqual(route["handler"], "generic_command")
        self.assertIn("def generic_command", catalog.read_source(route))

        # Four local-only strategy tools have no HTTP endpoint.
        no_ep = sorted(t["name"] for t in all_tools if not t["endpoint"])
        self.assertEqual(
            no_ep,
            sorted(
                [
                    "ai_generate_attack_suite",
                    "comprehensive_api_audit",
                    "threat_hunting_assistant",
                    "bugbounty_authentication_bypass_testing",
                ]
            ),
        )
        self.assertEqual(len(all_routes), 156)

    def test_endpoint_anomalies_recorded(self) -> None:
        # The project defines two httpx_probe wrappers and burpsuite_scan calls
        # /api/tools/burpsuite while the server registers /api/tools/burpsuite-alternative.
        self.assertEqual(len(catalog.get_tools("httpx_probe")), 2)
        self.assertIsNone(catalog.get_route("/api/tools/burpsuite"))
        self.assertIsNotNone(catalog.get_route("/api/tools/burpsuite-alternative"))
        self.assertEqual(catalog.get_tool("burpsuite_scan")["endpoint"], "/api/tools/burpsuite")

    def test_cli_catalog_json(self) -> None:
        proc = subprocess.run(
            [sys.executable, "-m", "hexforge", "catalog", "--json", "--tools", "--limit", "3"],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=30,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["summary"]["counts"]["mcp_tool_definitions"], 151)
        self.assertEqual(len(data["mcp_tools"]), 3)


class CoreModuleTests(unittest.TestCase):
    def test_mcp_client_renamed(self) -> None:
        from hexforge import mcp_server

        self.assertTrue(hasattr(mcp_server, "HexForgeColors"))
        self.assertTrue(hasattr(mcp_server, "HexForgeClient"))
        self.assertTrue(callable(mcp_server.setup_mcp_server))
        self.assertEqual(mcp_server.DEFAULT_HEXFORGE_SERVER, "http://127.0.0.1:8888")
        self.assertEqual(mcp_server.__doc__.splitlines()[1].strip(), "HexForge AI MCP Client - Enhanced AI Agent Communication Interface".strip())

        old = ("Hex" + "Strike", "hex" + "strike", "HEX" + "STRIKE")
        for rel in ("hexforge/server.py", "hexforge/mcp_server.py"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            for token in old:
                self.assertNotIn(token, text, f"{token} remains in {rel}")

    def test_server_imports_and_route_map(self) -> None:
        from hexforge import server

        self.assertTrue(hasattr(server, "HexForgeCache"))
        rules = list(server.app.url_map.iter_rules())
        self.assertGreaterEqual(len(rules), 157)  # 156 API routes + Flask static
        client = server.app.test_client()
        resp = client.get("/api/cache/stats")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertIn("hit_rate", data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
