# Agent Skills — Agent Plugins 1.0 + MCP + A2A

This private plugin contains **four usable Agent Skills**, each with a local, dependency-light Python script, reference material and an asset. It follows the Agent Plugins **1.0.0** manifest and fixed component layout.

| Layer | Purpose | Status in this package |
| --- | --- | --- |
| Agent Skills | Procedural instructions and scripts | Implemented |
| Agent Plugins 1.0 | Portable `plugin.json`, `skills/`, `mcp.json` | Packaged |
| MCP | Configures a verified Streamable HTTP MCP endpoint | Script implemented; **no live MCP server configured** |
| A2A | Validates an Agent Card and writes `org.pmcro` binding | Script implemented; **no remote agent configured or invoked** |

`org.pmcro` is a **project-defined client extension**, not part of Agent Plugins core and not a registered or universally supported A2A extension. Other Agent Plugins clients may ignore it. A runtime implementing this extension still needs to discover an Agent Card, authenticate, send A2A messages and handle task/artifact results. This plugin does not deploy an A2A server or MCP server.

## Use

```sh
python skills/create-agent-plugin/scripts/scaffold.py /tmp/example --name example-plugin
python skills/validate-agent-plugin/scripts/validate.py /tmp/example
python skills/configure-mcp/scripts/configure_mcp.py /tmp/example --name my-server --url https://your-verified-host.example/mcp
python skills/connect-a2a/scripts/connect_a2a.py /tmp/example --name remote-agent --card-url https://your-verified-agent.example/.well-known/agent-card.json
python skills/validate-agent-plugin/scripts/validate.py /tmp/example
```

`configure_mcp.py` only validates the syntax of the URL; inspect/verify the endpoint and authentication in a real MCP client. `connect_a2a.py` fetches the Agent Card, validates required fields and can refuse a failed discovery; **it does not send an A2A task**. The example domains above are placeholders; do not use them as live connections.

## Sources

- https://agent-plugins.org/specification
- https://agentskills.io/specification
- https://modelcontextprotocol.io/specification
- https://a2a-protocol.org/latest/specification/agent-card/

Python 3.10+ required for bundled scripts. No external Python packages are required. For full JSON Schema validation, use the official published schemas and a conforming validator in addition to the bundled structural checks.
