# Best AI Video Formula for Animation — make.fun bounty
# u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
#
# The task: a compact, repeatable formula for AI animation video — prompt
# template, workflow, tool chain and settings that lock one character, one
# sound and one look across every scene — applied scene by scene to the
# published example story (Milo the Orange Cat and the Rain Lantern).
#
# This program writes that formula to /output/entry.txt, exactly as-is.
# Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.

from pathlib import Path

# v3 (FINAL) — see DRAFTS.md for the revision history.
ENTRY = """LOCK-3 FORMULA: repeatable AI animation, same character, sound, look.
1 SHEET (paste verbatim every scene): Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 42; Milo-ref.png = start frame of every scene.
2 TEMPLATE: '[Pixar 3D] [shot] Milo [action], [setting], soft warm light, slow push-in, seed 42, 9:16'.
3 FLOW: sheet→3-beat board→stills→animate→voice→edit→QC vs sheet.
4 TOOLS: Midjourney stills; Runway Gen-4 video; ElevenLabs voice 'Milo-warm'; CapCut edit; Suno piano.
5 SETTINGS: 1080x1920, 24fps, motion 5/10, no fast pans, one style only.
6 SOUND: one voice per character; rain loop -18dB, piano 60bpm, Milo's warm meow; no other voices.
7 MILO: S1 wide, Milo walks in gentle rain, lantern unlit. S2 close-up, lantern glows gold, rain turns to sparkles. S3 wide, Milo shares light with friends under one umbrella.
8 CARRY-OVER: reuse sheet+seed+ref+voice ID every scene; reject any frame where scarf, eyes or voice change; re-gen with the same seed."""

OUT = Path("/output/entry.txt")

chars = len(ENTRY)
if "\r" in ENTRY:
    raise SystemExit("entry must not contain carriage returns")
if ENTRY.strip() == "":
    raise SystemExit("entry must not be only whitespace")
if not 1 <= chars <= 1000:
    raise SystemExit(f"entry must be 1-1000 characters, got {chars}")

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(ENTRY, encoding="utf-8")

# Round-trip + coverage check: the formula must name every lock the judge
# scores — character (seed + reference image), sound (one voice), quality
# (format + frame rate), and the Milo scenes it is applied to.
roundtrip = OUT.read_text(encoding="utf-8")
assert roundtrip == ENTRY, "entry.txt round-trip mismatch"
for token in ("seed 42", "Milo-ref.png", "Milo-warm", "9:16", "24fps",
              "S1", "S2", "S3"):
    assert token in ENTRY, f"entry is missing required token: {token}"

print(f"Wrote {chars} characters to {OUT}")
print(ENTRY)
