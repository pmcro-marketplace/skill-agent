---
name: configure-mcp
description: Add a known, explicitly provided MCP server to a portable Agent Plugins 1.0.0 mcp.json using Streamable HTTP transport, without inventing endpoints or credentials.
---

# Purpose
Bind an existing MCP server to a portable plugin using the root `mcp.json` format.

# When to Use
When an MCP server URL and intended identity are already known.

# When Not to Use
Do not fabricate servers, infer authentication, write tokens, or claim a successful MCP handshake from configuration alone.

# Inputs
Plugin root, server name, verified HTTPS MCP endpoint. Validation of the remote server must be performed separately.

# Deliverables
Updated `mcp.json` with one Streamable HTTP server entry, keeping other entries intact.

# Workflow
1. Read [MCP integration](references/mcp.md).
2. Confirm endpoint and authorization using the provider or live discovery.
3. Run `python scripts/configure_mcp.py ROOT --name NAME --url HTTPS_URL`.
4. Run plugin structural validation and a real MCP initialize/tools-list using an available MCP client.

# Validation
The script rejects malformed names, non-HTTPS and credential-bearing URLs, overwrite without `--replace`.

# Pitfalls
A reachable HTTPS URL is not necessarily an MCP endpoint; MCP server execution and permission checks are separate.

# Resources
- `scripts/configure_mcp.py`
- `references/mcp.md`
- `assets/mcp-example.json`
