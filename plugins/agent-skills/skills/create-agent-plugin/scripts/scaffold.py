#!/usr/bin/env python3
"""Scaffold an Agent Plugins 1.0.0 package (standard library only)."""
import argparse,json,re,sys
from pathlib import Path
NAME=re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
def write(p,data):
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(data if isinstance(data,str) else json.dumps(data,indent=2)+"\n",encoding='utf-8')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('dest');ap.add_argument('--name',required=True);ap.add_argument('--skill',default='example-workflow');ns=ap.parse_args()
 for n in (ns.name,ns.skill):
  if not NAME.fullmatch(n) or len(n)>64:ap.error('names must be 1-64 lowercase kebab-case characters without consecutive hyphens')
 d=Path(ns.dest).resolve()
 if d.exists() and any(d.iterdir()):ap.error('destination exists and is not empty; refusing to overwrite')
 write(d/'plugin.json',{'$schema':'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json','name':ns.name,'version':'0.1.0','description':f'{ns.name} plugin; replace this description with its real capability.','extensions':{'org.pmcro':{'a2a':'./org.pmcro/a2a.json'}}})
 write(d/'mcp.json',{'$schema':'https://agent-plugins.org/schemas/1.0.0/mcp.schema.json','mcpServers':{}})
 write(d/'org.pmcro/a2a.json',{'format':'pmcro-a2a-bindings/v1','agents':{}})
 skill=d/'skills'/ns.skill
 write(skill/'SKILL.md',f"""---
name: {ns.skill}
description: Use this workflow to demonstrate and customize the {ns.name} plugin; replace with a concrete description before release.
---

# Purpose
Describe the real capability.

# When to Use
When performing the named workflow.

# When Not to Use
When the workflow is unrelated.

# Inputs
Explicit task requirements.

# Deliverables
Observable output.

# Workflow
1. Read references/guide.md.
2. Run scripts/check.py.
3. Adapt and validate actual operation.

# Validation
Verify the generated output against the real requirements.

# Pitfalls
This is a starter and not a deployed agent.

# Resources
- scripts/check.py
- references/guide.md
- assets/example.json
""")
 write(skill/'scripts/check.py','print("Scaffold script executed; implement domain validation before claiming success.")\n')
 write(skill/'references/guide.md','# Starter reference\n\nReplace with domain-specific documentation.\n')
 write(skill/'assets/example.json',{'example':True})
 write(d/'README.md',f'# {ns.name}\n\nPortable Agent Plugins 1.0.0 scaffold; requires customization and separate integration tests.\n')
 print('CREATED',d)
if __name__=='__main__':main()
