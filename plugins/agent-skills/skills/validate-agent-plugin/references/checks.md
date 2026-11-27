# Validation scope

- Agent Plugins core: root manifest schema id and known top-level fields; fixed skill and MCP locations.
- Agent Skills: frontmatter name/description, filename, populated scripts/references/assets as **PMCR-O stricter policy**, not an upstream requirement.
- MCP: top-level schema id, server map and streamable-http/stdio/sse transport shape.
- PMCR-O A2A: extension points to a contained JSON file with a dictionary of card bindings.

This tool checks common constraints, **not the full normative JSON Schemas**. For production compliance use the official schemas: https://agent-plugins.org/schemas .
