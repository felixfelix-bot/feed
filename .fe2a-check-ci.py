#!/usr/bin/env python3
"""Validate workflow YAML + run the suite (worker-side check script)."""
import subprocess
import sys

try:
    import yaml
except ImportError:
    yaml = None

VF = ".github/workflows/validate-feed.yml"
BF = ".github/workflows/build-feed.yml"

if yaml is None:
    print("pyyaml absent — structural check skipped")
else:
    for f in (VF, BF):
        d = yaml.safe_load(open(f))
        assert isinstance(d.get("jobs"), dict), f
        print("YAML OK %s jobs=%s" % (f, list(d["jobs"].keys())))
        if f == VF:
            names = [s.get("name", "?") for s in d["jobs"]["validate"]["steps"]]
            print("  validate steps: %s" % names)

p = subprocess.run(["sh", "tests/test-index-feed.sh"],
                   capture_output=True, text=True, timeout=600)
sys.stdout.write(p.stdout[-2000:])
print("suite exit=%d" % p.returncode)
sys.exit(0 if p.returncode == 0 else 1)
