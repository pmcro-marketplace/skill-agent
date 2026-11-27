# A2A v1 discovery and PMCR-O extension

A2A agents advertise JSON Agent Cards, usually at `https://HOST/.well-known/agent-card.json`, with `name`, `description`, `version`, `supportedInterfaces`, `skills`, input/output modes and capabilities. Discovery does not run the agent.

PMCR-O defines (project-specific, **not part of Agent Plugins 1.0**) extension namespace `org.pmcro` with an `a2a` relative file pointing to `org.pmcro/a2a.json`. Only a host implementing that extension will use it. Other portable hosts safely ignore it.

To achieve an actual A2A call, implement the client to fetch and validate card/security, select a supported protocol binding, authenticate, send a standard A2A request, process task state and artifacts, and log the actual returned result. This skill does NOT claim this client exists.

Docs: https://a2a-protocol.org/latest/specification/agent-card/ and https://agent-plugins.org/plugin-authors/client-extensions
