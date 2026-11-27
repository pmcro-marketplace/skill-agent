#!/usr/bin/env python3
"""Scaffold a new four-artifact skill, preview-only unless --write."""
import argparse
import json
import re
from pathlib import Path

p = argparse.ArgumentParser(allow_abbrev=False)
p.add_argument("root", type=Path)
p.add_argument("profile", choices=("pmcro", "grok"))
p.add_argument("request", type=Path)
p.add_argument("--write", action="store_true")
args = p.parse_args()
try:
    data = json.loads(args.request.read_text())
    if not isinstance(data, dict) or set(data) != {"name", "description", "instructions"}:
        raise ValueError("Request must contain name, description, instructions")
    name = data["name"]
    if not isinstance(name, str) or len(name)>64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid name")
    for k in ("description", "instructions"):
        if not isinstance(data[k], str) or not data[k].strip():
            raise ValueError("Missing " + k)
    root = args.root.resolve(strict=True)
    config = root / ("." + args.profile)
    skills = config / "skills"
    if any(p.is_symlink() or not p.is_dir() for p in (config, skills)):
        raise ValueError("Missing or symlinked configuration")
    dest = skills / name
    if dest.exists() or dest.is_symlink():
        raise ValueError("Target exists; replacement refused")
    front = "---\nname: " + name + "\ndescription: " + json.dumps(data["description"]) + "\n---\n"
    content = front + "\n# Purpose\n\n" + data["description"] + "\n\n## When to Use\n\nUse for the named capability.\n\n## When Not to Use\n\nDo not exceed authorized scope.\n\n## Inputs\n\nAuthorized intent.\n\n## Deliverables\n\nEvidence and disposition.\n\n## Workflow\n\n" + data["instructions"] + "\n\n## Validation\n\nRun scripts/validate.py.\n\n## Pitfalls\n\nDo not invent evidence.\n\n## Resources\n\n- scripts/validate.py\n- references/workflow.md\n- assets/request.json\n"
    if args.write:
        dest.mkdir()
        for d in ("scripts", "references", "assets"):
            (dest / d).mkdir()
        (dest / "SKILL.md").write_text(content, encoding="utf-8")
        (dest / "references/workflow.md").write_text("# Workflow\n\n" + data["instructions"] + "\n", encoding="utf-8")
        (dest / "assets/request.json").write_text(json.dumps(data, indent=2) + "\n")
        template = Path(__file__).resolve().parents[1] / "assets/validate.py"
        (dest / "scripts/validate.py").write_text(template.read_text())
    print(json.dumps({"status": "PASS", "operation": "CREATED" if args.write else "PREVIEW",
                      "path": dest.relative_to(root).as_posix(), "runtime_invocation": "NOT_INVOKED"}))
except (ValueError, OSError, TypeError) as error:
    print(json.dumps({"status":"FAIL","error":str(error)}))
    raise SystemExit(1)
