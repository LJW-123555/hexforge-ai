# Core components

Shared engines and helper functions live in `hexforge/server.py`; the MCP client is in `hexforge/mcp_server.py`. The tables below index every top-level component.

## Server (`hexforge/server.py`)

| Kind | Name | Lines | Summary |
|---|---|---|---|
| class | `ModernVisualEngine` | 105–439 | Beautiful, modern output formatting with animations and colors |
| class | `TargetType` | 445–453 | Enumeration of different target types for intelligent analysis |
| class | `TechnologyStack` | 455–471 | Common technology stacks for targeted testing |
| class | `TargetProfile` | 474–510 | Comprehensive target analysis profile for intelligent decision making |
| class | `AttackStep` | 513–520 | Individual step in an attack chain |
| class | `AttackChain` | 522–570 | Represents a sequence of attacks for maximum impact |
| class | `IntelligentDecisionEngine` | 572–1542 | AI-powered tool selection and parameter optimization engine |
| class | `ErrorType` | 1558–1570 | Enumeration of different error types for intelligent handling |
| class | `RecoveryAction` | 1572–1580 | Types of recovery actions that can be taken |
| class | `ErrorContext` | 1583–1594 | Context information for error handling decisions |
| class | `RecoveryStrategy` | 1597–1604 | Recovery strategy with configuration |
| class | `IntelligentErrorHandler` | 1606–2199 | Advanced error handling with automatic recovery strategies |
| class | `GracefulDegradation` | 2201–2427 | Ensure system continues operating even with partial tool failures |
| class | `BugBountyTarget` | 2438–2445 | Bug bounty target information |
| class | `BugBountyWorkflowManager` | 2447–2697 | Specialized workflow manager for bug bounty hunting |
| class | `FileUploadTestingFramework` | 2699–2773 | Specialized framework for file upload vulnerability testing |
| class | `CTFChallenge` | 2784–2793 | CTF challenge information |
| class | `CTFWorkflowManager` | 2795–3490 | Specialized workflow manager for CTF competitions |
| class | `CTFToolManager` | 3492–3849 | Advanced tool manager for CTF challenges with comprehensive tool arsenal |
| class | `CTFChallengeAutomator` | 3855–4070 | Advanced automation system for CTF challenge solving |
| class | `CTFTeamCoordinator` | 4072–4217 | Coordinate team efforts in CTF competitions |
| class | `TechnologyDetector` | 4223–4342 | Advanced technology detection system for context-aware parameter selection |
| class | `RateLimitDetector` | 4344–4447 | Intelligent rate limiting detection and automatic timing adjustment |
| class | `FailureRecoverySystem` | 4449–4542 | Intelligent failure recovery with alternative tool selection |
| class | `PerformanceMonitor` | 4544–4633 | Advanced performance monitoring with automatic resource allocation |
| class | `ParameterOptimizer` | 4635–4871 | Advanced parameter optimization system with intelligent context-aware selection |
| class | `ProcessPool` | 4877–5083 | Intelligent process pool with auto-scaling capabilities |
| class | `AdvancedCache` | 5085–5206 | Advanced caching system with intelligent TTL and LRU eviction |
| class | `EnhancedProcessManager` | 5208–5421 | Advanced process management with intelligent resource allocation |
| class | `ResourceMonitor` | 5423–5501 | Advanced resource monitoring with historical tracking |
| class | `PerformanceDashboard` | 5503–5552 | Real-time performance monitoring dashboard |
| class | `ProcessManager` | 5576–5703 | Enhanced process manager for command termination and monitoring |
| class | `PythonEnvironmentManager` | 5705–5744 | Manage Python virtual environments and dependencies |
| class | `CVEIntelligenceManager` | 5753–6615 | Advanced CVE Intelligence and Vulnerability Management System |
| class | `ColoredFormatter` | 6618–6643 | Custom formatter with colors and emojis |
| function | `setup_logging` | 6646–6663 | Setup enhanced logging with colors and formatting |
| class | `HexForgeCache` | 6671–6734 | Advanced caching system for command results |
| class | `TelemetryCollector` | 6739–6781 | Collect and manage system telemetry |
| class | `EnhancedCommandExecutor` | 6786–7006 | Enhanced command executor with caching, progress tracking, and better output handling |
| class | `AIExploitGenerator` | 7030–8511 | AI-powered exploit development and enhancement system |
| class | `VulnerabilityCorrelator` | 8513–8632 | Correlate vulnerabilities for multi-stage attack chain discovery |
| function | `execute_command` | 8639–8665 | Execute a shell command with enhanced features |
| function | `execute_command_with_recovery` | 8667–8880 | Execute a command with intelligent error handling and recovery |
| function | `_rebuild_command_with_params` | 8882–8905 | Rebuild command with new parameters |
| function | `_determine_operation_type` | 8907–8928 | Determine operation type based on tool name |
| class | `FileOperationsManager` | 8931–9022 | Handle file operations with security and validation |
| function | `health_check` | 9030–9140 | Health check endpoint with comprehensive tool detection |
| function | `generic_command` | 9143–9163 | Execute any command provided in the request with enhanced logging |
| function | `create_file` | 9168–9183 | Create a new file |
| function | `modify_file` | 9186–9201 | Modify an existing file |
| function | `delete_file` | 9204–9217 | Delete a file or directory |
| function | `list_files` | 9220–9228 | List files in a directory |
| function | `generate_payload` | 9232–9270 | Generate large payloads for testing |
| function | `cache_stats` | 9274–9276 | Get cache statistics |
| function | `clear_cache` | 9279–9284 | Clear the cache |
| function | `get_telemetry` | 9288–9290 | Get system telemetry |
| function | `list_processes` | 9297–9320 | List all active processes |
| function | `get_process_status` | 9323–9351 | Get status of a specific process |
| function | `terminate_process` | 9354–9373 | Terminate a specific process |
| function | `pause_process` | 9376–9395 | Pause a specific process |
| function | `resume_process` | 9398–9417 | Resume a paused process |
| function | `process_dashboard` | 9420–9470 | Get enhanced process dashboard with visual status using ModernVisualEngine |
| function | `create_vulnerability_card` | 9473–9491 | Create a beautiful vulnerability card using ModernVisualEngine |
| function | `create_summary_report` | 9494–9513 | Create a beautiful summary report using ModernVisualEngine |
| function | `format_tool_output` | 9516–9538 | Format tool output using ModernVisualEngine |
| function | `analyze_target` | 9545–9569 | Analyze target and create comprehensive profile using Intelligent Decision Engine |
| function | `select_optimal_tools` | 9572–9604 | Select optimal tools based on target profile and objective |
| function | `optimize_tool_parameters` | 9607–9640 | Optimize tool parameters based on target profile and context |
| function | `create_attack_chain` | 9643–9675 | Create an intelligent attack chain based on target profile |
| function | `intelligent_smart_scan` | 9678–9827 | Execute an intelligent scan using AI-driven tool selection and parameter optimization with parallel execution |
| function | `execute_nmap_scan` | 9830–9847 | Execute nmap scan with optimized parameters |
| function | `execute_gobuster_scan` | 9849–9862 | Execute gobuster scan with optimized parameters |
| function | `execute_nuclei_scan` | 9864–9881 | Execute nuclei scan with optimized parameters |
| function | `execute_nikto_scan` | 9883–9893 | Execute nikto scan with optimized parameters |
| function | `execute_sqlmap_scan` | 9895–9905 | Execute sqlmap scan with optimized parameters |
| function | `execute_ffuf_scan` | 9907–9923 | Execute ffuf scan with optimized parameters |
| function | `execute_feroxbuster_scan` | 9925–9937 | Execute feroxbuster scan with optimized parameters |
| function | `execute_katana_scan` | 9939–9949 | Execute katana scan with optimized parameters |
| function | `execute_httpx_scan` | 9951–9960 | Execute httpx scan with optimized parameters |
| function | `execute_wpscan_scan` | 9962–9972 | Execute wpscan scan with optimized parameters |
| function | `execute_dirsearch_scan` | 9974–9984 | Execute dirsearch scan with optimized parameters |
| function | `execute_arjun_scan` | 9986–9996 | Execute arjun scan with optimized parameters |
| function | `execute_paramspider_scan` | 9998–10008 | Execute paramspider scan with optimized parameters |
| function | `execute_dalfox_scan` | 10010–10020 | Execute dalfox scan with optimized parameters |
| function | `execute_amass_scan` | 10022–10032 | Execute amass scan with optimized parameters |
| function | `execute_subfinder_scan` | 10034–10044 | Execute subfinder scan with optimized parameters |
| function | `detect_technologies` | 10047–10097 | Detect technologies and create technology-specific testing recommendations |
| function | `create_reconnaissance_workflow` | 10104–10139 | Create comprehensive reconnaissance workflow for bug bounty hunting |
| function | `create_vulnerability_hunting_workflow` | 10142–10175 | Create vulnerability hunting workflow prioritized by impact |
| function | `create_business_logic_workflow` | 10178–10206 | Create business logic testing workflow |
| function | `create_osint_workflow` | 10209–10236 | Create OSINT gathering workflow |
| function | `create_file_upload_testing` | 10239–10267 | Create file upload vulnerability testing workflow |
| function | `create_comprehensive_bugbounty_assessment` | 10270–10326 | Create comprehensive bug bounty assessment combining all workflows |
| function | `nmap` | 10333–10380 | Execute nmap scan with enhanced logging, caching, and intelligent error handling |
| function | `gobuster` | 10383–10432 | Execute gobuster with enhanced logging and intelligent error handling |
| function | `nuclei` | 10435–10488 | Execute Nuclei vulnerability scanner with enhanced logging and intelligent error handling |
| function | `prowler` | 10495–10536 | Execute Prowler for AWS security assessment |
| function | `trivy` | 10539–10580 | Execute Trivy for container/filesystem vulnerability scanning |
| function | `scout_suite` | 10587–10624 | Execute Scout Suite for multi-cloud security assessment |
| function | `cloudmapper` | 10627–10657 | Execute CloudMapper for AWS network visualization and security analysis |
| function | `pacu` | 10660–10709 | Execute Pacu for AWS exploitation framework |
| function | `kube_hunter` | 10712–10753 | Execute kube-hunter for Kubernetes penetration testing |
| function | `kube_bench` | 10756–10789 | Execute kube-bench for CIS Kubernetes benchmark checks |
| function | `docker_bench_security` | 10792–10822 | Execute Docker Bench for Security for Docker security assessment |
| function | `clair` | 10825–10856 | Execute Clair for container vulnerability analysis |
| function | `falco` | 10859–10889 | Execute Falco for runtime security monitoring |
| function | `checkov` | 10892–10926 | Execute Checkov for infrastructure as code security scanning |
| function | `terrascan` | 10929–10960 | Execute Terrascan for infrastructure as code security scanning |
| function | `dirb` | 10963–10990 | Execute dirb with enhanced logging |
| function | `nikto` | 10993–11019 | Execute nikto with enhanced logging |
| function | `sqlmap` | 11022–11052 | Execute sqlmap with enhanced logging |
| function | `metasploit` | 11055–11096 | Execute metasploit module with enhanced logging |
| function | `hydra` | 11099–11148 | Execute hydra with enhanced logging |
| function | `john` | 11151–11187 | Execute john with enhanced logging |
| function | `wpscan` | 11190–11216 | Execute wpscan with enhanced logging |
| function | `enum4linux` | 11219–11242 | Execute enum4linux with enhanced logging |
| function | `ffuf` | 11245–11285 | Execute FFuf web fuzzer with enhanced logging |
| function | `netexec` | 11288–11331 | Execute NetExec (formerly CrackMapExec) with enhanced logging |
| function | `amass` | 11334–11366 | Execute Amass for subdomain enumeration with enhanced logging |
| function | `hashcat` | 11369–11410 | Execute Hashcat for password cracking with enhanced logging |
| function | `subfinder` | 11413–11447 | Execute Subfinder for passive subdomain enumeration with enhanced logging |
| function | `smbmap` | 11450–11488 | Execute SMBMap for SMB share enumeration with enhanced logging |
| function | `rustscan` | 11495–11528 | Execute Rustscan for ultra-fast port scanning with enhanced logging |
| function | `masscan` | 11531–11571 | Execute Masscan for high-speed Internet-scale port scanning with intelligent rate limiting |
| function | `nmap_advanced` | 11574–11626 | Execute advanced Nmap scans with custom NSE scripts and optimized timing |
| function | `autorecon` | 11629–11662 | Execute AutoRecon for comprehensive automated reconnaissance |
| function | `enum4linux_ng` | 11665–11717 | Execute Enum4linux-ng for advanced SMB enumeration with enhanced logging |
| function | `rpcclient` | 11720–11761 | Execute rpcclient for RPC enumeration with enhanced logging |
| function | `nbtscan` | 11764–11793 | Execute nbtscan for NetBIOS name scanning with enhanced logging |
| function | `arp_scan` | 11796–11830 | Execute arp-scan for network discovery with enhanced logging |
| function | `responder` | 11833–11872 | Execute Responder for credential harvesting with enhanced logging |
| function | `volatility` | 11875–11914 | Execute Volatility for memory forensics with enhanced logging |
| function | `msfvenom` | 11917–11959 | Execute MSFVenom to generate payloads with enhanced logging |
| function | `gdb` | 11966–12012 | Execute GDB for binary analysis and debugging with enhanced logging |
| function | `radare2` | 12015–12055 | Execute Radare2 for binary analysis and reverse engineering with enhanced logging |
| function | `binwalk` | 12058–12090 | Execute Binwalk for firmware and file analysis with enhanced logging |
| function | `ropgadget` | 12093–12123 | Search for ROP gadgets in a binary using ROPgadget with enhanced logging |
| function | `checksec` | 12126–12148 | Check security features of a binary with enhanced logging |
| function | `xxd` | 12151–12184 | Create a hex dump of a file using xxd with enhanced logging |
| function | `strings` | 12187–12216 | Extract strings from a binary file with enhanced logging |
| function | `objdump` | 12219–12253 | Analyze a binary using objdump with enhanced logging |
| function | `ghidra` | 12260–12297 | Execute Ghidra for advanced binary analysis and reverse engineering |
| function | `pwntools` | 12300–12372 | Execute Pwntools for exploit development and automation |
| function | `one_gadget` | 12375–12398 | Execute one_gadget to find one-shot RCE gadgets in libc |
| function | `libc_database` | 12401–12439 | Execute libc-database for libc identification and offset lookup |
| function | `gdb_peda` | 12442–12501 | Execute GDB with PEDA for enhanced debugging and exploitation |
| function | `angr` | 12504–12592 | Execute angr for symbolic execution and binary analysis |
| function | `ropper` | 12595–12639 | Execute ropper for advanced ROP/JOP gadget searching |
| function | `pwninit` | 12642–12676 | Execute pwninit for CTF binary exploitation setup |
| function | `feroxbuster` | 12683–12711 | Execute Feroxbuster for recursive content discovery with enhanced logging |
| function | `dotdotpwn` | 12714–12743 | Execute DotDotPwn for directory traversal testing with enhanced logging |
| function | `xsser` | 12746–12776 | Execute XSSer for XSS vulnerability testing with enhanced logging |
| function | `wfuzz` | 12779–12806 | Execute Wfuzz for web application fuzzing with enhanced logging |
| function | `dirsearch` | 12813–12842 | Execute Dirsearch for advanced directory and file discovery with enhanced logging |
| function | `katana` | 12845–12880 | Execute Katana for next-generation crawling and spidering with enhanced logging |
| function | `gau` | 12883–12917 | Execute Gau (Get All URLs) for URL discovery from multiple sources with enhanced logging |
| function | `waybackurls` | 12920–12950 | Execute Waybackurls for historical URL discovery with enhanced logging |
| function | `arjun` | 12953–12989 | Execute Arjun for HTTP parameter discovery with enhanced logging |
| function | `paramspider` | 12992–13023 | Execute ParamSpider for parameter mining from web archives with enhanced logging |
| function | `x8` | 13026–13058 | Execute x8 for hidden parameter discovery with enhanced logging |
| function | `jaeles` | 13061–13093 | Execute Jaeles for advanced vulnerability scanning with custom signatures |
| function | `dalfox` | 13096–13138 | Execute Dalfox for advanced XSS vulnerability scanning with enhanced logging |
| function | `httpx` | 13141–13188 | Execute httpx for fast HTTP probing and technology detection |
| function | `anew` | 13191–13217 | Execute anew for appending new lines to files (useful for data processing) |
| function | `qsreplace` | 13220–13243 | Execute qsreplace for query string parameter replacement |
| function | `uro` | 13246–13276 | Execute uro for filtering out similar URLs |
| class | `HTTPTestingFramework` | 13286–13626 | Advanced HTTP testing framework as Burp Suite alternative |
| class | `BrowserAgent` | 13628–14038 | AI-powered browser agent for web application testing and inspection |
| function | `http_framework_endpoint` | 14045–14138 | Enhanced HTTP testing framework (Burp Suite alternative) |
| function | `browser_agent_endpoint` | 14141–14227 | AI-powered browser agent for web application inspection |
| function | `burpsuite_alternative` | 14230–14321 | Comprehensive Burp Suite alternative combining HTTP framework and browser agent |
| function | `zap` | 14324–14371 | Execute OWASP ZAP with enhanced logging |
| function | `wafw00f` | 14374–14400 | Execute wafw00f to identify and fingerprint WAF products with enhanced logging |
| function | `fierce` | 14403–14433 | Execute fierce for DNS reconnaissance with enhanced logging |
| function | `dnsenum` | 14436–14470 | Execute dnsenum for DNS enumeration with enhanced logging |
| function | `install_python_package` | 14474–14501 | Install a Python package in a virtual environment |
| function | `execute_python_script` | 14504–14539 | Execute a Python script in a virtual environment |
| class | `AIPayloadGenerator` | 14545–14749 | AI-powered payload generation system with contextual intelligence |
| function | `ai_generate_payload` | 14755–14782 | Generate AI-powered contextual payloads for security testing |
| function | `ai_test_payload` | 14785–14840 | Test generated payload against target with AI analysis |
| function | `api_fuzzer` | 14847–14901 | Advanced API endpoint fuzzing with intelligent parameter discovery |
| function | `graphql_scanner` | 14904–15008 | Advanced GraphQL security scanning and introspection |
| function | `jwt_analyzer` | 15011–15126 | Advanced JWT token analysis and vulnerability testing |
| function | `api_schema_analyzer` | 15129–15234 | Analyze API schemas and identify potential security issues |
| function | `volatility3` | 15241–15278 | Execute Volatility3 for advanced memory forensics with enhanced logging |
| function | `foremost` | 15281–15318 | Execute Foremost for file carving with enhanced logging |
| function | `steghide` | 15321–15367 | Execute Steghide for steganography analysis with enhanced logging |
| function | `exiftool` | 15370–15406 | Execute ExifTool for metadata extraction with enhanced logging |
| function | `hashpump` | 15409–15438 | Execute HashPump for hash length extension attacks with enhanced logging |
| function | `hakrawler` | 15445–15495 | Execute Hakrawler for web endpoint discovery with enhanced logging |
| function | `cve_monitor` | 15502–15553 | Monitor CVE databases for new vulnerabilities with AI analysis |
| function | `exploit_generate` | 15556–15626 | Generate exploits from vulnerability data using AI |
| function | `discover_attack_chains` | 15629–15703 | Discover multi-stage attack possibilities |
| function | `threat_intelligence_feeds` | 15706–15838 | Aggregate and correlate threat intelligence from multiple sources |
| function | `zero_day_research` | 15841–15977 | Automated zero-day vulnerability research using AI analysis |
| function | `advanced_payload_generation` | 15980–16115 | Generate advanced payloads with AI-powered evasion techniques |
| function | `create_ctf_challenge_workflow` | 16122–16159 | Create specialized workflow for CTF challenge |
| function | `auto_solve_ctf_challenge` | 16162–16199 | Attempt to automatically solve a CTF challenge |
| function | `create_ctf_team_strategy` | 16202–16239 | Create optimal team strategy for CTF competition |
| function | `suggest_ctf_tools` | 16242–16276 | Suggest optimal tools for CTF challenge based on description and category |
| function | `ctf_cryptography_solver` | 16279–16374 | Advanced cryptography challenge solver with multiple attack methods |
| function | `ctf_forensics_analyzer` | 16377–16517 | Advanced forensics challenge analyzer with multiple investigation techniques |
| function | `ctf_binary_analyzer` | 16520–16693 | Advanced binary analysis for reverse engineering and pwn challenges |
| function | `execute_command_async` | 16700–16724 | Execute command asynchronously using enhanced process management |
| function | `get_async_task_result` | 16727–16745 | Get result of asynchronous task |
| function | `get_process_pool_stats` | 16748–16762 | Get process pool statistics and performance metrics |
| function | `get_cache_stats` | 16765–16779 | Get advanced cache statistics |
| function | `clear_process_cache` | 16782–16796 | Clear the advanced cache |
| function | `get_resource_usage` | 16799–16815 | Get current system resource usage and trends |
| function | `get_performance_dashboard` | 16818–16848 | Get performance dashboard data |
| function | `terminate_process_gracefully` | 16851–16877 | Terminate process with graceful degradation |
| function | `configure_auto_scaling` | 16880–16903 | Configure auto-scaling settings |
| function | `manual_scale_pool` | 16906–16947 | Manually scale the process pool |
| function | `process_health_check` | 16950–17039 | Comprehensive health check of the process management system |
| function | `get_error_statistics` | 17050–17061 | Get error handling statistics |
| function | `test_error_recovery` | 17064–17107 | Test error recovery system with simulated failures |
| function | `get_fallback_chains` | 17110–17135 | Get available fallback tool chains |
| function | `execute_with_recovery_endpoint` | 17138–17168 | Execute a command with intelligent error handling and recovery |
| function | `classify_error_endpoint` | 17171–17200 | Classify an error message |
| function | `get_parameter_adjustments` | 17203–17233 | Get parameter adjustments for a tool and error type |
| function | `get_alternative_tools` | 17236–17256 | Get alternative tools for a given tool |

## MCP client (`hexforge/mcp_server.py`)

| Kind | Name | Lines | Summary |
|---|---|---|---|
| class | `HexForgeColors` | 31–92 | Enhanced color palette matching the server's ModernVisualEngine.COLORS |
| class | `ColoredFormatter` | 97–122 | Enhanced formatter with colors and emojis for MCP client - matches server styling |
| class | `HexForgeClient` | 147–265 | Enhanced client for communicating with the HexForge AI API Server |
| function | `setup_mcp_server` | 267–5414 | Set up the MCP server with all enhanced tool functions |
| function | `parse_args` | 5416–5424 | Parse command line arguments. |
| function | `main` | 5426–5467 | Main entry point for the MCP server. |
