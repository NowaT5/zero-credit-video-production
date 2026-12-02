---
name: zero-credit-video-production
description: Produce local MP4 videos from storyboards and licensed local assets without paid APIs or generation credits. Use for offline storyboard editing, audio mixing, rendering and technical QA.
metadata:
  author: NowaT5
  version: "1.0.0"
---

# Zero Credit Video Production

Deliver a real playable MP4 and editable source project. Read [workflow](references/workflow.md), then use `scripts/production.py` with Python 3.10+ from this skill's directory. Resolve the directory from the installed SKILL.md location; never assume the current working directory is the skill.

No paid APIs, trials, metered generation or credit purchases. Local compute, electricity and an existing agent subscription are outside the zero-additional-API-cost claim. Scripts make no network requests and install nothing automatically.

1. Convert the brief to [the storyboard schema](references/schema.md), preserving claims, scene order, brand assets and language. Use the template under `assets/project-template/`. Bake typography into licensed local image/video assets; this renderer does not generate captions or avatars.
2. Run `python scripts/production.py check`. Resolve missing local dependencies using [toolchain](references/toolchain.md).
3. Gather local assets and record per-file SHA-256 and rights evidence. Read [licensing](references/licensing.md). Stock search/download is manual in v1.0.0; do not pretend it happened.
4. Use user-provided narration whose rights are documented. `voiceover SOURCE OUTPUT.wav` normalizes local audio. No TTS model is bundled or pre-approved; do not use an unverified Thai model or silently replace requested narration with tones. See [audio](references/audio.md).
5. Run `validate STORYBOARD.json`, then `manifest STORYBOARD.json` to review the asset register. Each project is self-contained; no asset paths outside its root.
6. Run `render STORYBOARD.json NEW_OUTPUT_DIRECTORY`. It mixes voice/music, trims and letterboxes scenes, hard-cuts in order, renders H.264/AAC MP4, fully decodes it, and writes technical QA and production reports. Output directory must not exist. Failures leave diagnostic partial output; correct the cause and choose another output directory.
7. Review the actual video and listen to its audio using [quality standards](references/quality-standard.md). Automated QA does not establish speech quality, legal clearance, watermark absence or editorial correctness. Do not label manual checks passed without observing them.
8. Deliver MP4, mixed audio, storyboard, assets, manifest, QA and production report. Disclose substitutions, unverified TTS/stock, and manual checks remaining. Never publish or push unless the user authorizes the specific destination.

For a reproducible engineering smoke test, run `python scripts/smoke.py NEW_FIXTURE_DIRECTORY`. This generates original bars, solid color and mathematical tones: it is not a narration or Thai TTS demonstration.
