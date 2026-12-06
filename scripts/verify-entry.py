#!/usr/bin/env python3
"""Repeatable local gate verifier for the best-ai-video-formula entry.

Runs main.py, then checks every condition the sealed scorer and the
judge brief imply, and exits 0 only when all pass:
  1. main.py exits 0 with no stderr (no console error)
  2. /output/entry.txt is valid UTF-8
  3. 1-1000 characters (code points) AND 1-1000 bytes (safe either way)
  4. not only whitespace, no carriage returns, no trailing newline
  5. output is byte-identical across two runs (deterministic)
  6. entry names every lock the judge scores (coverage tokens)
  7. entry covers all five judge criteria (keyword spot-checks)

Usage: python3 scripts/verify-entry.py
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path("/output/entry.txt")

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, ok, detail))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" — {detail}" if detail else ""))


def main():
    for run in (1, 2):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "main.py")],
            capture_output=True, text=True, cwd=ROOT,
        )
        check(f"run {run} exit 0, no stderr", proc.returncode == 0
              and proc.stderr == "",
              f"exit={proc.returncode} stderr={proc.stderr.strip()!r}")
        raw = OUT.read_bytes()
        if run == 1:
            first = raw
        else:
            check("deterministic output", raw == first,
                  f"{len(raw)} bytes both runs")

    text = OUT.read_text(encoding="utf-8")
    chars = len(text)
    check("utf-8 decodes", True)
    check("1-1000 characters", 1 <= chars <= 1000, f"{chars} chars")
    check("1-1000 bytes", 1 <= len(text.encode("utf-8")) <= 1000,
          f"{len(text.encode('utf-8'))} bytes")
    check("not only whitespace", text.strip() != "")
    check("no carriage returns", "\r" not in text)
    check("no trailing newline", not text.endswith("\n"))

    for token in ("seed 42", "Milo-ref.png", "Milo-warm", "9:16", "24fps",
                  "S1", "S2", "S3"):
        check(f"coverage token {token!r}", token in text)

    for label, words in {
        "criterion 1 (template/workflow/tools/settings/scenes)":
            ("TEMPLATE", "FLOW", "TOOLS", "SETTINGS", "MILO"),
        "criterion 2 (character lock)": ("SHEET", "seed 42", "Milo-ref.png"),
        "criterion 3 (sound lock)": ("voice", "rain loop", "piano"),
        "criterion 4 (quality lock)": ("1080x1920", "24fps", "motion 5/10"),
        "criterion 5 (repeatability)": ("CARRY-OVER", "re-gen"),
    }.items():
        missing = [w for w in words if w not in text]
        check(label, not missing,
              "missing: " + ", ".join(missing) if missing else "all present")

    failed = [c for c in CHECKS if not c[1]]
    print(f"\nGATE: {'PASS' if not failed else 'FAIL'} "
          f"({len(CHECKS) - len(failed)}/{len(CHECKS)} checks)")
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())
