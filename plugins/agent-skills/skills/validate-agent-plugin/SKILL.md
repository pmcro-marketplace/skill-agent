---
name: validate-agent-plugin
description: Check Agent Plugins 1.0.0 manifests, skill metadata and layout, MCP configuration, and optional PMCR-O A2A binding structure before installing or packaging a plugin.
---

# Purpose
Perform deterministic portable plugin structure checks, separating syntax from runtime connectivity.

# When to Use
Before packaging, installation, or changes to a plugin's skills, MCP servers, or A2A bindings.

# When Not to Use
Do not substitute static validation for an actual MCP handshake, remote A2A invocation, or full official JSON Schema validation.

# Inputs
Path to the plugin root.

# Deliverables
PASS or FAIL with actionable diagnostics and an exit status of 0 or 1.

# Workflow
1. Run `python scripts/validate.py PATH`.
2. Resolve failures before packaging. Use [checks](references/checks.md) to interpret output.
3. Test actual tools and agents separately; record NOT_INVOKED if not executed.

# Validation
Script checks the manifest schema, skill names/frontmatter, populated supporting directories (PMCR-O policy), MCP schema and transport shapes, and optional extension structure.

# Pitfalls
Static checks do not establish live endpoint reachability, authorization, schema conformance or streaming behavior.

# Resources
- `scripts/validate.py`
- `references/checks.md`
- `assets/example-report.json`
