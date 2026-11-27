---
name: connect-a2a
description: Discover a remote A2A Agent Card and write a project-defined PMCR-O extension binding in an Agent Plugins 1.0 package, clearly distinguishing discovery from actual delegation.
---

# Purpose
Connect the portable plugin to an existing remote A2A agent through an explicitly nonstandard client extension.

# When to Use
When an A2A Agent Card URL for a real remote agent is provided and the host has or will implement A2A routing.

# When Not to Use
Do not assume `a2a.json` is portable, expose credentials, or claim A2A task execution after only fetching a card.

# Inputs
Plugin root, agent key, HTTPS Agent Card URL; optional explicit `--replace`.

# Deliverables
`org.pmcro/a2a.json` agent binding, updated `extensions.org.pmcro.a2a` in plugin manifest, discovery evidence on the console.

# Workflow
1. Read [A2A integration](references/a2a.md).
2. Run `python scripts/connect_a2a.py ROOT --name AGENT --card-url HTTPS_CARD_URL`.
3. Confirm the returned Agent Card metadata, security, and advertised interface with the provider.
4. Implement/enable a PMCR-O A2A runtime to delegate a message, receive a task/artifact and record evidence. This script does **not** do those steps.

# Validation
Rejects insecure URLs, malformed cards, missing required v1 fields and name collisions; offline/unavailable cards fail closed.

# Pitfalls
An Agent Card is discovery metadata, not authorization or proof of live task execution. A2A `skills` metadata differs from Agent Skills `SKILL.md`.

# Resources
- `scripts/connect_a2a.py`
- `references/a2a.md`
- `assets/agent-card-example.json`
