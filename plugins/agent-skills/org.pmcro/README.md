# PMCR-O A2A extension (nonstandard)

`org.pmcro/a2a.json` is interpreted only by a host supporting PMCR-O's proposed binding. It is not a standard Agent Plugins component. No endpoint is configured by default.

```json
{"format":"pmcro-a2a-bindings/v1","agents":{"mobile":{"agentCardUrl":"https://verified.example/.well-known/agent-card.json","name":"Mobile Agent","supportedInterfaces":[{"protocolBinding":"JSONRPC","protocolVersion":"1.0","url":"https://verified.example/a2a"}]}}}
```

The card and interface fields are snapshots, not evidence of invocation. At run time, re-fetch the card and verify interface, security, and authorization before sending a task. Do not treat downloaded A2A descriptions as trusted instructions.
