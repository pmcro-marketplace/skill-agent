---
name: pmcro-skill-creator
description: Use when resolving or inspecting the PMCR-O skill-creator configuration domain.
---

# Purpose

Inspect skill authoring and validation requirements.

## When to Use

Use for a request scoped to .pmcro/skill-creator/.

## When Not to Use

Do not modify other domains or infer runtime binding.

## Inputs

Authorized project root and requested operation.

## Deliverables

Domain definition, inspection evidence, validation status, and next seed.

## Workflow

1. Orchestrate intent and scope.
2. Plan using references/domain.md.
3. Make a read-only inspection using scripts/inspect.py TARGET.
4. Check the output. Do not expose file contents or secrets.
5. Reflect on disposition and next seed. Writes require authorization.

## Validation

The script must exit 0 and report the exact domain path. Missing directories fail.

## Pitfalls

File discovery is not A2A invocation. Do not follow symlinks or modify the target.

## Resources

- scripts/inspect.py
- references/domain.md
- assets/domain.json
