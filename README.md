# Zero Credit Video Production 1.0.0

Portable Agent Skill by NowaT5. Python standard library + local FFmpeg/FFprobe. No API keys, paid APIs or runtime network requests. MIT covers original code; external tools/media retain their own licenses.

## Install

Copy this entire folder, including scripts, references, assets and tests (not just SKILL.md):

- Codex personal: `~/.agents/skills/zero-credit-video-production/`; project: `.agents/skills/zero-credit-video-production/`. Invoke `$zero-credit-video-production`.
- Claude Code personal: `~/.claude/skills/zero-credit-video-production/`; project: `.claude/skills/zero-credit-video-production/`. Invoke `/zero-credit-video-production`.

Use a fresh session if discovery has not refreshed. On Windows `~` is your user profile. Do not overwrite an existing installation without preserving its changes. Private GitHub sharing requires granting each recipient repository access. Installation into either application has not been tested in this build; portable file structure has been checked.

Sources: [Codex skills](https://developers.openai.com/codex/skills), [Claude Code skills](https://code.claude.com/docs/en/skills).

## Run locally

Install Python 3.10+ and FFmpeg with FFprobe, libx264 and AAC. Put executables on PATH, or set environment variables `FFMPEG` and `FFPROBE` to absolute executable paths. No Python packages are required.

```text
python scripts/production.py check
python scripts/production.py validate /path/to/project/storyboard.json
python scripts/production.py manifest /path/to/project/storyboard.json
python scripts/production.py voiceover /path/to/input.wav /path/to/normalized.wav
python scripts/production.py mix /path/to/project/storyboard.json /path/to/mixed.wav
python scripts/production.py render /path/to/project/storyboard.json /path/to/new-render
python scripts/production.py qa /path/to/new-render/final.mp4 /path/to/project/storyboard.json
python -m unittest discover -s tests -v
python scripts/smoke.py /path/to/new-smoke-project
```

Copy `assets/project-template` into a new project, supply actual assets, then fill its manifest and hashes. Template deliberately fails validation until real, licensed files are supplied. See [schema](references/schema.md). Shell paths containing spaces must be quoted. All script subcommands return nonzero on error; existing media outputs are not overwritten.

Scope: local video/image scenes, source trims, hard cuts, aspect-preserving letterbox, constant frame rate, voiceover and optional looping music, normalization, MP4 and technical QA. No stock downloader, TTS inference, auto subtitles, lip sync, transitions or text compositor. Thai typography must be baked into supplied visuals using a suitable licensed font/shaping engine.
