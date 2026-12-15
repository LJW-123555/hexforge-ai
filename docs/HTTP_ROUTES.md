# HTTP route source index

HexForge AI defines **156 Flask routes** in [`hexforge/server.py`](../hexforge/server.py). Every handler's extracted source is linked below.

| # | Methods | Route | Handler | Description | Source |
|---:|---|---|---|---|---|
| 1 | GET | `/health` | `health_check` | Health check endpoint with comprehensive tool detection | [001_health_check.py](../hexforge/sources/http_routes/001_health_check.py) |
| 2 | POST | `/api/command` | `generic_command` | Execute any command provided in the request with enhanced logging | [002_generic_command.py](../hexforge/sources/http_routes/002_generic_command.py) |
| 3 | POST | `/api/files/create` | `create_file` | Create a new file | [003_create_file.py](../hexforge/sources/http_routes/003_create_file.py) |
| 4 | POST | `/api/files/modify` | `modify_file` | Modify an existing file | [004_modify_file.py](../hexforge/sources/http_routes/004_modify_file.py) |
| 5 | DELETE | `/api/files/delete` | `delete_file` | Delete a file or directory | [005_delete_file.py](../hexforge/sources/http_routes/005_delete_file.py) |
| 6 | GET | `/api/files/list` | `list_files` | List files in a directory | [006_list_files.py](../hexforge/sources/http_routes/006_list_files.py) |
| 7 | POST | `/api/payloads/generate` | `generate_payload` | Generate large payloads for testing | [007_generate_payload.py](../hexforge/sources/http_routes/007_generate_payload.py) |
| 8 | GET | `/api/cache/stats` | `cache_stats` | Get cache statistics | [008_cache_stats.py](../hexforge/sources/http_routes/008_cache_stats.py) |
| 9 | POST | `/api/cache/clear` | `clear_cache` | Clear the cache | [009_clear_cache.py](../hexforge/sources/http_routes/009_clear_cache.py) |
| 10 | GET | `/api/telemetry` | `get_telemetry` | Get system telemetry | [010_get_telemetry.py](../hexforge/sources/http_routes/010_get_telemetry.py) |
| 11 | GET | `/api/processes/list` | `list_processes` | List all active processes | [011_list_processes.py](../hexforge/sources/http_routes/011_list_processes.py) |
| 12 | GET | `/api/processes/status/<int:pid>` | `get_process_status` | Get status of a specific process | [012_get_process_status.py](../hexforge/sources/http_routes/012_get_process_status.py) |
| 13 | POST | `/api/processes/terminate/<int:pid>` | `terminate_process` | Terminate a specific process | [013_terminate_process.py](../hexforge/sources/http_routes/013_terminate_process.py) |
| 14 | POST | `/api/processes/pause/<int:pid>` | `pause_process` | Pause a specific process | [014_pause_process.py](../hexforge/sources/http_routes/014_pause_process.py) |
| 15 | POST | `/api/processes/resume/<int:pid>` | `resume_process` | Resume a paused process | [015_resume_process.py](../hexforge/sources/http_routes/015_resume_process.py) |
| 16 | GET | `/api/processes/dashboard` | `process_dashboard` | Get enhanced process dashboard with visual status using ModernVisualEngine | [016_process_dashboard.py](../hexforge/sources/http_routes/016_process_dashboard.py) |
| 17 | POST | `/api/visual/vulnerability-card` | `create_vulnerability_card` | Create a beautiful vulnerability card using ModernVisualEngine | [017_create_vulnerability_card.py](../hexforge/sources/http_routes/017_create_vulnerability_card.py) |
| 18 | POST | `/api/visual/summary-report` | `create_summary_report` | Create a beautiful summary report using ModernVisualEngine | [018_create_summary_report.py](../hexforge/sources/http_routes/018_create_summary_report.py) |
| 19 | POST | `/api/visual/tool-output` | `format_tool_output` | Format tool output using ModernVisualEngine | [019_format_tool_output.py](../hexforge/sources/http_routes/019_format_tool_output.py) |
| 20 | POST | `/api/intelligence/analyze-target` | `analyze_target` | Analyze target and create comprehensive profile using Intelligent Decision Engine | [020_analyze_target.py](../hexforge/sources/http_routes/020_analyze_target.py) |
| 21 | POST | `/api/intelligence/select-tools` | `select_optimal_tools` | Select optimal tools based on target profile and objective | [021_select_optimal_tools.py](../hexforge/sources/http_routes/021_select_optimal_tools.py) |
| 22 | POST | `/api/intelligence/optimize-parameters` | `optimize_tool_parameters` | Optimize tool parameters based on target profile and context | [022_optimize_tool_parameters.py](../hexforge/sources/http_routes/022_optimize_tool_parameters.py) |
| 23 | POST | `/api/intelligence/create-attack-chain` | `create_attack_chain` | Create an intelligent attack chain based on target profile | [023_create_attack_chain.py](../hexforge/sources/http_routes/023_create_attack_chain.py) |
| 24 | POST | `/api/intelligence/smart-scan` | `intelligent_smart_scan` | Execute an intelligent scan using AI-driven tool selection and parameter optimization with parallel execution | [024_intelligent_smart_scan.py](../hexforge/sources/http_routes/024_intelligent_smart_scan.py) |
| 25 | POST | `/api/intelligence/technology-detection` | `detect_technologies` | Detect technologies and create technology-specific testing recommendations | [025_detect_technologies.py](../hexforge/sources/http_routes/025_detect_technologies.py) |
| 26 | POST | `/api/bugbounty/reconnaissance-workflow` | `create_reconnaissance_workflow` | Create comprehensive reconnaissance workflow for bug bounty hunting | [026_create_reconnaissance_workflow.py](../hexforge/sources/http_routes/026_create_reconnaissance_workflow.py) |
| 27 | POST | `/api/bugbounty/vulnerability-hunting-workflow` | `create_vulnerability_hunting_workflow` | Create vulnerability hunting workflow prioritized by impact | [027_create_vulnerability_hunting_workflow.py](../hexforge/sources/http_routes/027_create_vulnerability_hunting_workflow.py) |
| 28 | POST | `/api/bugbounty/business-logic-workflow` | `create_business_logic_workflow` | Create business logic testing workflow | [028_create_business_logic_workflow.py](../hexforge/sources/http_routes/028_create_business_logic_workflow.py) |
| 29 | POST | `/api/bugbounty/osint-workflow` | `create_osint_workflow` | Create OSINT gathering workflow | [029_create_osint_workflow.py](../hexforge/sources/http_routes/029_create_osint_workflow.py) |
| 30 | POST | `/api/bugbounty/file-upload-testing` | `create_file_upload_testing` | Create file upload vulnerability testing workflow | [030_create_file_upload_testing.py](../hexforge/sources/http_routes/030_create_file_upload_testing.py) |
| 31 | POST | `/api/bugbounty/comprehensive-assessment` | `create_comprehensive_bugbounty_assessment` | Create comprehensive bug bounty assessment combining all workflows | [031_create_comprehensive_bugbounty_assessment.py](../hexforge/sources/http_routes/031_create_comprehensive_bugbounty_assessment.py) |
| 32 | POST | `/api/tools/nmap` | `nmap` | Execute nmap scan with enhanced logging, caching, and intelligent error handling | [032_nmap.py](../hexforge/sources/http_routes/032_nmap.py) |
| 33 | POST | `/api/tools/gobuster` | `gobuster` | Execute gobuster with enhanced logging and intelligent error handling | [033_gobuster.py](../hexforge/sources/http_routes/033_gobuster.py) |
| 34 | POST | `/api/tools/nuclei` | `nuclei` | Execute Nuclei vulnerability scanner with enhanced logging and intelligent error handling | [034_nuclei.py](../hexforge/sources/http_routes/034_nuclei.py) |
| 35 | POST | `/api/tools/prowler` | `prowler` | Execute Prowler for AWS security assessment | [035_prowler.py](../hexforge/sources/http_routes/035_prowler.py) |
| 36 | POST | `/api/tools/trivy` | `trivy` | Execute Trivy for container/filesystem vulnerability scanning | [036_trivy.py](../hexforge/sources/http_routes/036_trivy.py) |
| 37 | POST | `/api/tools/scout-suite` | `scout_suite` | Execute Scout Suite for multi-cloud security assessment | [037_scout_suite.py](../hexforge/sources/http_routes/037_scout_suite.py) |
| 38 | POST | `/api/tools/cloudmapper` | `cloudmapper` | Execute CloudMapper for AWS network visualization and security analysis | [038_cloudmapper.py](../hexforge/sources/http_routes/038_cloudmapper.py) |
| 39 | POST | `/api/tools/pacu` | `pacu` | Execute Pacu for AWS exploitation framework | [039_pacu.py](../hexforge/sources/http_routes/039_pacu.py) |
| 40 | POST | `/api/tools/kube-hunter` | `kube_hunter` | Execute kube-hunter for Kubernetes penetration testing | [040_kube_hunter.py](../hexforge/sources/http_routes/040_kube_hunter.py) |
| 41 | POST | `/api/tools/kube-bench` | `kube_bench` | Execute kube-bench for CIS Kubernetes benchmark checks | [041_kube_bench.py](../hexforge/sources/http_routes/041_kube_bench.py) |
| 42 | POST | `/api/tools/docker-bench-security` | `docker_bench_security` | Execute Docker Bench for Security for Docker security assessment | [042_docker_bench_security.py](../hexforge/sources/http_routes/042_docker_bench_security.py) |
| 43 | POST | `/api/tools/clair` | `clair` | Execute Clair for container vulnerability analysis | [043_clair.py](../hexforge/sources/http_routes/043_clair.py) |
| 44 | POST | `/api/tools/falco` | `falco` | Execute Falco for runtime security monitoring | [044_falco.py](../hexforge/sources/http_routes/044_falco.py) |
| 45 | POST | `/api/tools/checkov` | `checkov` | Execute Checkov for infrastructure as code security scanning | [045_checkov.py](../hexforge/sources/http_routes/045_checkov.py) |
| 46 | POST | `/api/tools/terrascan` | `terrascan` | Execute Terrascan for infrastructure as code security scanning | [046_terrascan.py](../hexforge/sources/http_routes/046_terrascan.py) |
| 47 | POST | `/api/tools/dirb` | `dirb` | Execute dirb with enhanced logging | [047_dirb.py](../hexforge/sources/http_routes/047_dirb.py) |
| 48 | POST | `/api/tools/nikto` | `nikto` | Execute nikto with enhanced logging | [048_nikto.py](../hexforge/sources/http_routes/048_nikto.py) |
| 49 | POST | `/api/tools/sqlmap` | `sqlmap` | Execute sqlmap with enhanced logging | [049_sqlmap.py](../hexforge/sources/http_routes/049_sqlmap.py) |
| 50 | POST | `/api/tools/metasploit` | `metasploit` | Execute metasploit module with enhanced logging | [050_metasploit.py](../hexforge/sources/http_routes/050_metasploit.py) |
| 51 | POST | `/api/tools/hydra` | `hydra` | Execute hydra with enhanced logging | [051_hydra.py](../hexforge/sources/http_routes/051_hydra.py) |
| 52 | POST | `/api/tools/john` | `john` | Execute john with enhanced logging | [052_john.py](../hexforge/sources/http_routes/052_john.py) |
| 53 | POST | `/api/tools/wpscan` | `wpscan` | Execute wpscan with enhanced logging | [053_wpscan.py](../hexforge/sources/http_routes/053_wpscan.py) |
| 54 | POST | `/api/tools/enum4linux` | `enum4linux` | Execute enum4linux with enhanced logging | [054_enum4linux.py](../hexforge/sources/http_routes/054_enum4linux.py) |
| 55 | POST | `/api/tools/ffuf` | `ffuf` | Execute FFuf web fuzzer with enhanced logging | [055_ffuf.py](../hexforge/sources/http_routes/055_ffuf.py) |
| 56 | POST | `/api/tools/netexec` | `netexec` | Execute NetExec (formerly CrackMapExec) with enhanced logging | [056_netexec.py](../hexforge/sources/http_routes/056_netexec.py) |
| 57 | POST | `/api/tools/amass` | `amass` | Execute Amass for subdomain enumeration with enhanced logging | [057_amass.py](../hexforge/sources/http_routes/057_amass.py) |
| 58 | POST | `/api/tools/hashcat` | `hashcat` | Execute Hashcat for password cracking with enhanced logging | [058_hashcat.py](../hexforge/sources/http_routes/058_hashcat.py) |
| 59 | POST | `/api/tools/subfinder` | `subfinder` | Execute Subfinder for passive subdomain enumeration with enhanced logging | [059_subfinder.py](../hexforge/sources/http_routes/059_subfinder.py) |
| 60 | POST | `/api/tools/smbmap` | `smbmap` | Execute SMBMap for SMB share enumeration with enhanced logging | [060_smbmap.py](../hexforge/sources/http_routes/060_smbmap.py) |
| 61 | POST | `/api/tools/rustscan` | `rustscan` | Execute Rustscan for ultra-fast port scanning with enhanced logging | [061_rustscan.py](../hexforge/sources/http_routes/061_rustscan.py) |
| 62 | POST | `/api/tools/masscan` | `masscan` | Execute Masscan for high-speed Internet-scale port scanning with intelligent rate limiting | [062_masscan.py](../hexforge/sources/http_routes/062_masscan.py) |
| 63 | POST | `/api/tools/nmap-advanced` | `nmap_advanced` | Execute advanced Nmap scans with custom NSE scripts and optimized timing | [063_nmap_advanced.py](../hexforge/sources/http_routes/063_nmap_advanced.py) |
| 64 | POST | `/api/tools/autorecon` | `autorecon` | Execute AutoRecon for comprehensive automated reconnaissance | [064_autorecon.py](../hexforge/sources/http_routes/064_autorecon.py) |
| 65 | POST | `/api/tools/enum4linux-ng` | `enum4linux_ng` | Execute Enum4linux-ng for advanced SMB enumeration with enhanced logging | [065_enum4linux_ng.py](../hexforge/sources/http_routes/065_enum4linux_ng.py) |
| 66 | POST | `/api/tools/rpcclient` | `rpcclient` | Execute rpcclient for RPC enumeration with enhanced logging | [066_rpcclient.py](../hexforge/sources/http_routes/066_rpcclient.py) |
| 67 | POST | `/api/tools/nbtscan` | `nbtscan` | Execute nbtscan for NetBIOS name scanning with enhanced logging | [067_nbtscan.py](../hexforge/sources/http_routes/067_nbtscan.py) |
| 68 | POST | `/api/tools/arp-scan` | `arp_scan` | Execute arp-scan for network discovery with enhanced logging | [068_arp_scan.py](../hexforge/sources/http_routes/068_arp_scan.py) |
| 69 | POST | `/api/tools/responder` | `responder` | Execute Responder for credential harvesting with enhanced logging | [069_responder.py](../hexforge/sources/http_routes/069_responder.py) |
| 70 | POST | `/api/tools/volatility` | `volatility` | Execute Volatility for memory forensics with enhanced logging | [070_volatility.py](../hexforge/sources/http_routes/070_volatility.py) |
| 71 | POST | `/api/tools/msfvenom` | `msfvenom` | Execute MSFVenom to generate payloads with enhanced logging | [071_msfvenom.py](../hexforge/sources/http_routes/071_msfvenom.py) |
| 72 | POST | `/api/tools/gdb` | `gdb` | Execute GDB for binary analysis and debugging with enhanced logging | [072_gdb.py](../hexforge/sources/http_routes/072_gdb.py) |
| 73 | POST | `/api/tools/radare2` | `radare2` | Execute Radare2 for binary analysis and reverse engineering with enhanced logging | [073_radare2.py](../hexforge/sources/http_routes/073_radare2.py) |
| 74 | POST | `/api/tools/binwalk` | `binwalk` | Execute Binwalk for firmware and file analysis with enhanced logging | [074_binwalk.py](../hexforge/sources/http_routes/074_binwalk.py) |
| 75 | POST | `/api/tools/ropgadget` | `ropgadget` | Search for ROP gadgets in a binary using ROPgadget with enhanced logging | [075_ropgadget.py](../hexforge/sources/http_routes/075_ropgadget.py) |
| 76 | POST | `/api/tools/checksec` | `checksec` | Check security features of a binary with enhanced logging | [076_checksec.py](../hexforge/sources/http_routes/076_checksec.py) |
| 77 | POST | `/api/tools/xxd` | `xxd` | Create a hex dump of a file using xxd with enhanced logging | [077_xxd.py](../hexforge/sources/http_routes/077_xxd.py) |
| 78 | POST | `/api/tools/strings` | `strings` | Extract strings from a binary file with enhanced logging | [078_strings.py](../hexforge/sources/http_routes/078_strings.py) |
| 79 | POST | `/api/tools/objdump` | `objdump` | Analyze a binary using objdump with enhanced logging | [079_objdump.py](../hexforge/sources/http_routes/079_objdump.py) |
| 80 | POST | `/api/tools/ghidra` | `ghidra` | Execute Ghidra for advanced binary analysis and reverse engineering | [080_ghidra.py](../hexforge/sources/http_routes/080_ghidra.py) |
| 81 | POST | `/api/tools/pwntools` | `pwntools` | Execute Pwntools for exploit development and automation | [081_pwntools.py](../hexforge/sources/http_routes/081_pwntools.py) |
| 82 | POST | `/api/tools/one-gadget` | `one_gadget` | Execute one_gadget to find one-shot RCE gadgets in libc | [082_one_gadget.py](../hexforge/sources/http_routes/082_one_gadget.py) |
| 83 | POST | `/api/tools/libc-database` | `libc_database` | Execute libc-database for libc identification and offset lookup | [083_libc_database.py](../hexforge/sources/http_routes/083_libc_database.py) |
| 84 | POST | `/api/tools/gdb-peda` | `gdb_peda` | Execute GDB with PEDA for enhanced debugging and exploitation | [084_gdb_peda.py](../hexforge/sources/http_routes/084_gdb_peda.py) |
| 85 | POST | `/api/tools/angr` | `angr` | Execute angr for symbolic execution and binary analysis | [085_angr.py](../hexforge/sources/http_routes/085_angr.py) |
| 86 | POST | `/api/tools/ropper` | `ropper` | Execute ropper for advanced ROP/JOP gadget searching | [086_ropper.py](../hexforge/sources/http_routes/086_ropper.py) |
| 87 | POST | `/api/tools/pwninit` | `pwninit` | Execute pwninit for CTF binary exploitation setup | [087_pwninit.py](../hexforge/sources/http_routes/087_pwninit.py) |
| 88 | POST | `/api/tools/feroxbuster` | `feroxbuster` | Execute Feroxbuster for recursive content discovery with enhanced logging | [088_feroxbuster.py](../hexforge/sources/http_routes/088_feroxbuster.py) |
| 89 | POST | `/api/tools/dotdotpwn` | `dotdotpwn` | Execute DotDotPwn for directory traversal testing with enhanced logging | [089_dotdotpwn.py](../hexforge/sources/http_routes/089_dotdotpwn.py) |
| 90 | POST | `/api/tools/xsser` | `xsser` | Execute XSSer for XSS vulnerability testing with enhanced logging | [090_xsser.py](../hexforge/sources/http_routes/090_xsser.py) |
| 91 | POST | `/api/tools/wfuzz` | `wfuzz` | Execute Wfuzz for web application fuzzing with enhanced logging | [091_wfuzz.py](../hexforge/sources/http_routes/091_wfuzz.py) |
| 92 | POST | `/api/tools/dirsearch` | `dirsearch` | Execute Dirsearch for advanced directory and file discovery with enhanced logging | [092_dirsearch.py](../hexforge/sources/http_routes/092_dirsearch.py) |
| 93 | POST | `/api/tools/katana` | `katana` | Execute Katana for next-generation crawling and spidering with enhanced logging | [093_katana.py](../hexforge/sources/http_routes/093_katana.py) |
| 94 | POST | `/api/tools/gau` | `gau` | Execute Gau (Get All URLs) for URL discovery from multiple sources with enhanced logging | [094_gau.py](../hexforge/sources/http_routes/094_gau.py) |
| 95 | POST | `/api/tools/waybackurls` | `waybackurls` | Execute Waybackurls for historical URL discovery with enhanced logging | [095_waybackurls.py](../hexforge/sources/http_routes/095_waybackurls.py) |
| 96 | POST | `/api/tools/arjun` | `arjun` | Execute Arjun for HTTP parameter discovery with enhanced logging | [096_arjun.py](../hexforge/sources/http_routes/096_arjun.py) |
| 97 | POST | `/api/tools/paramspider` | `paramspider` | Execute ParamSpider for parameter mining from web archives with enhanced logging | [097_paramspider.py](../hexforge/sources/http_routes/097_paramspider.py) |
| 98 | POST | `/api/tools/x8` | `x8` | Execute x8 for hidden parameter discovery with enhanced logging | [098_x8.py](../hexforge/sources/http_routes/098_x8.py) |
| 99 | POST | `/api/tools/jaeles` | `jaeles` | Execute Jaeles for advanced vulnerability scanning with custom signatures | [099_jaeles.py](../hexforge/sources/http_routes/099_jaeles.py) |
| 100 | POST | `/api/tools/dalfox` | `dalfox` | Execute Dalfox for advanced XSS vulnerability scanning with enhanced logging | [100_dalfox.py](../hexforge/sources/http_routes/100_dalfox.py) |
| 101 | POST | `/api/tools/httpx` | `httpx` | Execute httpx for fast HTTP probing and technology detection | [101_httpx.py](../hexforge/sources/http_routes/101_httpx.py) |
| 102 | POST | `/api/tools/anew` | `anew` | Execute anew for appending new lines to files (useful for data processing) | [102_anew.py](../hexforge/sources/http_routes/102_anew.py) |
| 103 | POST | `/api/tools/qsreplace` | `qsreplace` | Execute qsreplace for query string parameter replacement | [103_qsreplace.py](../hexforge/sources/http_routes/103_qsreplace.py) |
| 104 | POST | `/api/tools/uro` | `uro` | Execute uro for filtering out similar URLs | [104_uro.py](../hexforge/sources/http_routes/104_uro.py) |
| 105 | POST | `/api/tools/http-framework` | `http_framework_endpoint` | Enhanced HTTP testing framework (Burp Suite alternative) | [105_http_framework_endpoint.py](../hexforge/sources/http_routes/105_http_framework_endpoint.py) |
| 106 | POST | `/api/tools/browser-agent` | `browser_agent_endpoint` | AI-powered browser agent for web application inspection | [106_browser_agent_endpoint.py](../hexforge/sources/http_routes/106_browser_agent_endpoint.py) |
| 107 | POST | `/api/tools/burpsuite-alternative` | `burpsuite_alternative` | Comprehensive Burp Suite alternative combining HTTP framework and browser agent | [107_burpsuite_alternative.py](../hexforge/sources/http_routes/107_burpsuite_alternative.py) |
| 108 | POST | `/api/tools/zap` | `zap` | Execute OWASP ZAP with enhanced logging | [108_zap.py](../hexforge/sources/http_routes/108_zap.py) |
| 109 | POST | `/api/tools/wafw00f` | `wafw00f` | Execute wafw00f to identify and fingerprint WAF products with enhanced logging | [109_wafw00f.py](../hexforge/sources/http_routes/109_wafw00f.py) |
| 110 | POST | `/api/tools/fierce` | `fierce` | Execute fierce for DNS reconnaissance with enhanced logging | [110_fierce.py](../hexforge/sources/http_routes/110_fierce.py) |
| 111 | POST | `/api/tools/dnsenum` | `dnsenum` | Execute dnsenum for DNS enumeration with enhanced logging | [111_dnsenum.py](../hexforge/sources/http_routes/111_dnsenum.py) |
| 112 | POST | `/api/python/install` | `install_python_package` | Install a Python package in a virtual environment | [112_install_python_package.py](../hexforge/sources/http_routes/112_install_python_package.py) |
| 113 | POST | `/api/python/execute` | `execute_python_script` | Execute a Python script in a virtual environment | [113_execute_python_script.py](../hexforge/sources/http_routes/113_execute_python_script.py) |
| 114 | POST | `/api/ai/generate_payload` | `ai_generate_payload` | Generate AI-powered contextual payloads for security testing | [114_ai_generate_payload.py](../hexforge/sources/http_routes/114_ai_generate_payload.py) |
| 115 | POST | `/api/ai/test_payload` | `ai_test_payload` | Test generated payload against target with AI analysis | [115_ai_test_payload.py](../hexforge/sources/http_routes/115_ai_test_payload.py) |
| 116 | POST | `/api/tools/api_fuzzer` | `api_fuzzer` | Advanced API endpoint fuzzing with intelligent parameter discovery | [116_api_fuzzer.py](../hexforge/sources/http_routes/116_api_fuzzer.py) |
| 117 | POST | `/api/tools/graphql_scanner` | `graphql_scanner` | Advanced GraphQL security scanning and introspection | [117_graphql_scanner.py](../hexforge/sources/http_routes/117_graphql_scanner.py) |
| 118 | POST | `/api/tools/jwt_analyzer` | `jwt_analyzer` | Advanced JWT token analysis and vulnerability testing | [118_jwt_analyzer.py](../hexforge/sources/http_routes/118_jwt_analyzer.py) |
| 119 | POST | `/api/tools/api_schema_analyzer` | `api_schema_analyzer` | Analyze API schemas and identify potential security issues | [119_api_schema_analyzer.py](../hexforge/sources/http_routes/119_api_schema_analyzer.py) |
| 120 | POST | `/api/tools/volatility3` | `volatility3` | Execute Volatility3 for advanced memory forensics with enhanced logging | [120_volatility3.py](../hexforge/sources/http_routes/120_volatility3.py) |
| 121 | POST | `/api/tools/foremost` | `foremost` | Execute Foremost for file carving with enhanced logging | [121_foremost.py](../hexforge/sources/http_routes/121_foremost.py) |
| 122 | POST | `/api/tools/steghide` | `steghide` | Execute Steghide for steganography analysis with enhanced logging | [122_steghide.py](../hexforge/sources/http_routes/122_steghide.py) |
| 123 | POST | `/api/tools/exiftool` | `exiftool` | Execute ExifTool for metadata extraction with enhanced logging | [123_exiftool.py](../hexforge/sources/http_routes/123_exiftool.py) |
| 124 | POST | `/api/tools/hashpump` | `hashpump` | Execute HashPump for hash length extension attacks with enhanced logging | [124_hashpump.py](../hexforge/sources/http_routes/124_hashpump.py) |
| 125 | POST | `/api/tools/hakrawler` | `hakrawler` | Execute Hakrawler for web endpoint discovery with enhanced logging | [125_hakrawler.py](../hexforge/sources/http_routes/125_hakrawler.py) |
| 126 | POST | `/api/vuln-intel/cve-monitor` | `cve_monitor` | Monitor CVE databases for new vulnerabilities with AI analysis | [126_cve_monitor.py](../hexforge/sources/http_routes/126_cve_monitor.py) |
| 127 | POST | `/api/vuln-intel/exploit-generate` | `exploit_generate` | Generate exploits from vulnerability data using AI | [127_exploit_generate.py](../hexforge/sources/http_routes/127_exploit_generate.py) |
| 128 | POST | `/api/vuln-intel/attack-chains` | `discover_attack_chains` | Discover multi-stage attack possibilities | [128_discover_attack_chains.py](../hexforge/sources/http_routes/128_discover_attack_chains.py) |
| 129 | POST | `/api/vuln-intel/threat-feeds` | `threat_intelligence_feeds` | Aggregate and correlate threat intelligence from multiple sources | [129_threat_intelligence_feeds.py](../hexforge/sources/http_routes/129_threat_intelligence_feeds.py) |
| 130 | POST | `/api/vuln-intel/zero-day-research` | `zero_day_research` | Automated zero-day vulnerability research using AI analysis | [130_zero_day_research.py](../hexforge/sources/http_routes/130_zero_day_research.py) |
| 131 | POST | `/api/ai/advanced-payload-generation` | `advanced_payload_generation` | Generate advanced payloads with AI-powered evasion techniques | [131_advanced_payload_generation.py](../hexforge/sources/http_routes/131_advanced_payload_generation.py) |
| 132 | POST | `/api/ctf/create-challenge-workflow` | `create_ctf_challenge_workflow` | Create specialized workflow for CTF challenge | [132_create_ctf_challenge_workflow.py](../hexforge/sources/http_routes/132_create_ctf_challenge_workflow.py) |
| 133 | POST | `/api/ctf/auto-solve-challenge` | `auto_solve_ctf_challenge` | Attempt to automatically solve a CTF challenge | [133_auto_solve_ctf_challenge.py](../hexforge/sources/http_routes/133_auto_solve_ctf_challenge.py) |
| 134 | POST | `/api/ctf/team-strategy` | `create_ctf_team_strategy` | Create optimal team strategy for CTF competition | [134_create_ctf_team_strategy.py](../hexforge/sources/http_routes/134_create_ctf_team_strategy.py) |
| 135 | POST | `/api/ctf/suggest-tools` | `suggest_ctf_tools` | Suggest optimal tools for CTF challenge based on description and category | [135_suggest_ctf_tools.py](../hexforge/sources/http_routes/135_suggest_ctf_tools.py) |
| 136 | POST | `/api/ctf/cryptography-solver` | `ctf_cryptography_solver` | Advanced cryptography challenge solver with multiple attack methods | [136_ctf_cryptography_solver.py](../hexforge/sources/http_routes/136_ctf_cryptography_solver.py) |
| 137 | POST | `/api/ctf/forensics-analyzer` | `ctf_forensics_analyzer` | Advanced forensics challenge analyzer with multiple investigation techniques | [137_ctf_forensics_analyzer.py](../hexforge/sources/http_routes/137_ctf_forensics_analyzer.py) |
| 138 | POST | `/api/ctf/binary-analyzer` | `ctf_binary_analyzer` | Advanced binary analysis for reverse engineering and pwn challenges | [138_ctf_binary_analyzer.py](../hexforge/sources/http_routes/138_ctf_binary_analyzer.py) |
| 139 | POST | `/api/process/execute-async` | `execute_command_async` | Execute command asynchronously using enhanced process management | [139_execute_command_async.py](../hexforge/sources/http_routes/139_execute_command_async.py) |
| 140 | GET | `/api/process/get-task-result/<task_id>` | `get_async_task_result` | Get result of asynchronous task | [140_get_async_task_result.py](../hexforge/sources/http_routes/140_get_async_task_result.py) |
| 141 | GET | `/api/process/pool-stats` | `get_process_pool_stats` | Get process pool statistics and performance metrics | [141_get_process_pool_stats.py](../hexforge/sources/http_routes/141_get_process_pool_stats.py) |
| 142 | GET | `/api/process/cache-stats` | `get_cache_stats` | Get advanced cache statistics | [142_get_cache_stats.py](../hexforge/sources/http_routes/142_get_cache_stats.py) |
| 143 | POST | `/api/process/clear-cache` | `clear_process_cache` | Clear the advanced cache | [143_clear_process_cache.py](../hexforge/sources/http_routes/143_clear_process_cache.py) |
| 144 | GET | `/api/process/resource-usage` | `get_resource_usage` | Get current system resource usage and trends | [144_get_resource_usage.py](../hexforge/sources/http_routes/144_get_resource_usage.py) |
| 145 | GET | `/api/process/performance-dashboard` | `get_performance_dashboard` | Get performance dashboard data | [145_get_performance_dashboard.py](../hexforge/sources/http_routes/145_get_performance_dashboard.py) |
| 146 | POST | `/api/process/terminate-gracefully/<int:pid>` | `terminate_process_gracefully` | Terminate process with graceful degradation | [146_terminate_process_gracefully.py](../hexforge/sources/http_routes/146_terminate_process_gracefully.py) |
| 147 | POST | `/api/process/auto-scaling` | `configure_auto_scaling` | Configure auto-scaling settings | [147_configure_auto_scaling.py](../hexforge/sources/http_routes/147_configure_auto_scaling.py) |
| 148 | POST | `/api/process/scale-pool` | `manual_scale_pool` | Manually scale the process pool | [148_manual_scale_pool.py](../hexforge/sources/http_routes/148_manual_scale_pool.py) |
| 149 | GET | `/api/process/health-check` | `process_health_check` | Comprehensive health check of the process management system | [149_process_health_check.py](../hexforge/sources/http_routes/149_process_health_check.py) |
| 150 | GET | `/api/error-handling/statistics` | `get_error_statistics` | Get error handling statistics | [150_get_error_statistics.py](../hexforge/sources/http_routes/150_get_error_statistics.py) |
| 151 | POST | `/api/error-handling/test-recovery` | `test_error_recovery` | Test error recovery system with simulated failures | [151_test_error_recovery.py](../hexforge/sources/http_routes/151_test_error_recovery.py) |
| 152 | GET | `/api/error-handling/fallback-chains` | `get_fallback_chains` | Get available fallback tool chains | [152_get_fallback_chains.py](../hexforge/sources/http_routes/152_get_fallback_chains.py) |
| 153 | POST | `/api/error-handling/execute-with-recovery` | `execute_with_recovery_endpoint` | Execute a command with intelligent error handling and recovery | [153_execute_with_recovery_endpoint.py](../hexforge/sources/http_routes/153_execute_with_recovery_endpoint.py) |
| 154 | POST | `/api/error-handling/classify-error` | `classify_error_endpoint` | Classify an error message | [154_classify_error_endpoint.py](../hexforge/sources/http_routes/154_classify_error_endpoint.py) |
| 155 | POST | `/api/error-handling/parameter-adjustments` | `get_parameter_adjustments` | Get parameter adjustments for a tool and error type | [155_get_parameter_adjustments.py](../hexforge/sources/http_routes/155_get_parameter_adjustments.py) |
| 156 | GET | `/api/error-handling/alternative-tools` | `get_alternative_tools` | Get alternative tools for a given tool | [156_get_alternative_tools.py](../hexforge/sources/http_routes/156_get_alternative_tools.py) |
