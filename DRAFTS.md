# Drafts — Best AI Video Formula for Animation

Gate: `/output/entry.txt`, UTF-8, 1–1000 characters, not only whitespace.
Judge (blind pairwise, most important first): (1) full formula — prompt
template, workflow, tool chain, settings, per-scene prompts; (2) character
lock — sheet, fixed seed, reference image every scene; (3) sound lock —
one voice per character, sound design, music plan; (4) quality lock —
resolution, one style, motion settings, smooth motion; (5) clarity and
repeatability — specific tools/settings/step order, applied scene by scene
to the published Milo story.

## v1 — 998 chars (rejected: no headroom)

Single-paragraph formula, all 8 steps in one block. Complete, but 998/1000
left no room to fix anything — any edit would break the gate. Also hard
for the judge to parse: no line breaks between steps.

## v2 — 955 chars (revised: structure + headroom)

Same content, tightened wording, one numbered step per line (9 lines).
45 chars of headroom. Weakness left: motion smoothness was only implied
("slow push-in" in the template, "motion 5/10" in settings) and the QC
step did not say what it checks against.

## v3 — 978 chars (FINAL)

- Step 3: `edit→QC` became `edit→QC vs sheet` — the check is explicit:
  every scene is compared against the character sheet.
- Step 5: added `no fast pans` — motion smoothness is now a stated rule,
  not an implication.
- Added a coverage self-check in `main.py`: the program refuses to emit
  a formula missing `seed 42`, `Milo-ref.png`, `Milo-warm`, `9:16`,
  `24fps`, or the S1/S2/S3 scene prompts, and verifies the file
  round-trips byte-identically.

## Why this formula should win

- Every judge criterion is hit in order, in the open: template (step 2),
  workflow (step 3), tools (step 4), settings (step 5), per-scene prompts
  (step 7), character lock (step 1), sound lock (step 6), carry-over rule
  (step 8).
- It names concrete, rerunnable choices — real tools, a named voice,
  exact numbers (seed 42, 1080x1920, 24fps, motion 5/10, −18dB, 60bpm) —
  not generic advice like "be consistent".
- It is applied to the published Milo story scene by scene (S1/S2/S3),
  so the judge can check the formula against a concrete result.
- The failure mode is handled: reject-and-regenerate with the same seed
  when the scarf, eyes or voice drift, instead of accepting drift.
