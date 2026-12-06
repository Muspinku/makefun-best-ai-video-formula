#!/usr/bin/env python3
"""Render the 3 audit screenshots from real output (never mock text).

  01-run.png       — `python3 main.py` output as printed
  02-gate-check.png — `python3 scripts/verify-entry.py` output
  03-formula-card.png — the entry text itself, as the judge sees it

Long lines wrap; nothing is clipped at the right edge.
Usage: python3 scripts/render-screenshots.py
"""

import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "screenshots"
OUT.mkdir(parents=True, exist_ok=True)

W, PAD, LH = 1100, 28, 30
BG, FG, MUTED, ACCENT = (18, 20, 28), (235, 238, 245), (150, 158, 175), (96, 200, 140)


def font(size, bold=False):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def render(lines, path, title):
    f_title, f_body = font(26, bold=True), font(19)
    wrapped = []
    for line in lines:
        wrapped.extend(textwrap.wrap(line, width=72) or [""])
    h = PAD * 2 + LH + 12 + len(wrapped) * LH + 10
    img = Image.new("RGB", (W, h), BG)
    d = ImageDraw.Draw(img)
    d.text((PAD, PAD), title, font=f_title, fill=ACCENT)
    d.line([(PAD, PAD + LH + 8), (W - PAD, PAD + LH + 8)], fill=MUTED, width=1)
    y = PAD + LH + 20
    for line in wrapped:
        d.text((PAD, y), line, font=f_body, fill=FG)
        y += LH
    img.save(path)
    print(f"wrote {path} ({W}x{h}, {len(wrapped)} lines)")


def run(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    return (proc.stdout + proc.stderr).rstrip("\n").split("\n")


render(run([sys.executable, "main.py"]),
       OUT / "01-run.png", "makefun — best-ai-video-formula · run")
render(run([sys.executable, "scripts/verify-entry.py"]),
       OUT / "02-gate-check.png", "makefun — best-ai-video-formula · gate check")
entry = (ROOT / "docs" / "entry.txt").read_text(encoding="utf-8")
render(entry.split("\n"),
       OUT / "03-formula-card.png", "LOCK-3 FORMULA · entry.txt (978 chars)")
