---
name: skill-create
description: Scaffold a new four-artifact skill in an authorized agent profile.
---

# Purpose

Scaffold a new four-artifact skill in an authorized agent profile.

## When to Use

Use for an authorized skill package operation.

## When Not to Use

Do not overwrite existing skills or claim runtime execution.

## Inputs

Explicit skill directory or authorized root, profile and request.

## Deliverables

Validated or newly generated skill with actual operation evidence.

## Workflow

1. Resolve scope and read references/contract.md.
2. Review assets/request.json.
3. Run `python3 scripts/create.py ROOT PROFILE REQUEST [--write]`.
4. Check returned status. Write only after authorization.
5. Reflect on the result.

## Validation

Every skill must contain SKILL.md and populated scripts, references and assets directories.

## Pitfalls

A structural check does not prove behavioral correctness or installation.

## Resources

- scripts/
- references/contract.md
- assets/request.json
