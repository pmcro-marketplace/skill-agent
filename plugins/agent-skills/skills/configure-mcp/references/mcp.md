# MCP binding

Agent Plugins 1.0 places MCP server definitions in `mcp.json` with the schema https://agent-plugins.org/schemas/1.0.0/mcp.schema.json. For an existing remote endpoint, use `type: streamable-http` and the actual HTTPS MCP URL. Never put authentication tokens in package files. Clients must perform the MCP handshake to prove functionality.

Docs: https://agent-plugins.org/plugin-authors/mcp-servers and https://modelcontextprotocol.io/specification
