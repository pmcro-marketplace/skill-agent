#!/usr/bin/env python3
"""Read-only inspection of the authorized PMCR-O domain."""
import argparse
import json
from pathlib import Path

parser = argparse.ArgumentParser(allow_abbrev=False)
parser.add_argument("target", help="Authorized project root")
parser.add_argument("--profile", choices=("pmcro", "grok"), default="pmcro")
args = parser.parse_args()
root = Path(args.target).resolve()
config = root / ("." + args.profile)
path = config / "skill-creator"
if config.is_symlink() or path.is_symlink() or not path.is_dir():
    print(json.dumps({"status": "FAIL", "domain": "skill-creator", "error": "Missing or symlinked configuration directory"}))
    raise SystemExit(1)
print(json.dumps({"status": "PASS", "domain": "skill-creator", "path": path.relative_to(root).as_posix(), "entries": sorted(p.name for p in path.iterdir() if not p.is_symlink()), "runtime_invocation": "NOT_INVOKED"}))
