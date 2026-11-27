---
name: create-agent-plugin
description: Create a portable Agent Plugins 1.0.0 project with compliant Agent Skills folders and optional MCP and PMCR-O A2A extension configuration. Use when starting a plugin or marketplace capability package.
---

# Purpose
Scaffold a portable Agent Plugins 1.0 plugin; keep client-specific A2A data separate from the standard core.

# When to Use
When creating a new plugin package that will provide procedural skills, an MCP connection, or A2A delegation binding.

# When Not to Use
Do not create a second plugin over an existing one without explicit authorization; do not claim server deployment.

# Inputs
A destination directory and valid plugin name; optionally a skill name.

# Deliverables
`plugin.json`, `skills/<name>/SKILL.md` with populated `scripts/`, `references/`, `assets/`, empty `mcp.json`, and empty extension binding. Generated names must be reviewed for meaningful purpose.

# Workflow
1. Review the [portable format](references/format.md).
2. Run `python scripts/scaffold.py DEST --name NAME [--skill SKILL]`.
3. Edit the generated skill body and resource files for the real capability.
4. Configure real MCP/A2A endpoints with the corresponding sibling skills only when supplied and verified.
5. Validate using the `validate-agent-plugin` workflow.

# Validation
The scaffold tool rejects invalid names, existing nonempty destinations and file path traversal. Follow with validation and functional execution tests.

# Pitfalls
The generated skill is a working example of documentation, not an implemented business-domain agent. Empty MCP and A2A registries are intentional.

# Resources
- `scripts/scaffold.py`
- `references/format.md`
- `assets/plugin-example.json`
