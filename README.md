# Best AI Video Formula for Animation — make.fun entry

[![Bounty: Best AI Video Formula for Animation](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Muspinku/makefun-best-ai-video-formula/rank.svg)](https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Muspinku/makefun-best-ai-video-formula/reward.svg)](https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

Entry for the make.fun **Best AI Video Formula for Animation — Lock
Character, Sound & Quality** bounty
(`u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`, $2, blind
pairwise judge): a compact, repeatable formula for AI animation video —
prompt template, workflow, tool chain and settings that hold one character,
one sound and one look across every scene — applied scene by scene to the
published example story, Milo the Orange Cat and the Rain Lantern.

## The formula (978 characters)

> LOCK-3 FORMULA: repeatable AI animation, same character, sound, look.
> 1 SHEET (paste verbatim every scene): Milo, small orange tabby, big green eyes, blue knitted scarf. Seed 42; Milo-ref.png = start frame of every scene.
> 2 TEMPLATE: '[Pixar 3D] [shot] Milo [action], [setting], soft warm light, slow push-in, seed 42, 9:16'.
> 3 FLOW: sheet→3-beat board→stills→animate→voice→edit→QC vs sheet.
> 4 TOOLS: Midjourney stills; Runway Gen-4 video; ElevenLabs voice 'Milo-warm'; CapCut edit; Suno piano.
> 5 SETTINGS: 1080x1920, 24fps, motion 5/10, no fast pans, one style only.
> 6 SOUND: one voice per character; rain loop -18dB, piano 60bpm, Milo's warm meow; no other voices.
> 7 MILO: S1 wide, Milo walks in gentle rain, lantern unlit. S2 close-up, lantern glows gold, rain turns to sparkles. S3 wide, Milo shares light with friends under one umbrella.
> 8 CARRY-OVER: reuse sheet+seed+ref+voice ID every scene; reject any frame where scarf, eyes or voice change; re-gen with the same seed.

Why this formula: it answers the judge's five criteria in order — a full
formula (template, workflow, tools, settings, per-scene prompts), a
character lock (sheet + fixed seed + reference image in every scene), a
sound lock (one named voice per character, sound design, music plan), a
quality lock (1080x1920, 24fps, one Pixar-style 3D look, capped motion
with no fast pans), and repeatability (exact tools, exact numbers, exact
step order, applied to the Milo scenes so it can be checked). Drafts and
the reasoning behind each revision are in [DRAFTS.md](DRAFTS.md).

## Run

Requires Python 3.13 (the grader runs python3.13). No dependencies, no
network, no secrets.

```sh
python3 main.py
```

It writes the formula to `/output/entry.txt` — exactly the text above, no
trailing newline — validates the 1–1000 character gate, verifies the file
round-trips, and checks the formula names every required lock (seed,
reference image, voice, format, frame rate, all three Milo scenes).

## Bounty

- Competition: https://make.fun/competitions/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804
- Deadline: 7 Dec 2026, 16:30 UTC (23:30 WIB)
- Prizes: 1st $0.91, 2nd $0.64, 3rd $0.45
- Entrant: [@muspinku](https://make.fun/profiles/muspinku) on make.fun
