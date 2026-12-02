# Zero Credit Video Production 1.0.0

Portable Agent Skill by NowaT5. Python standard library + local FFmpeg/FFprobe. No API keys, paid APIs or runtime network requests. MIT covers original code; external tools/media retain their own licenses.

## Start with Codex

Open Codex in a local folder for your video work. Paste this setup prompt:

```text
Download https://github.com/NowaT5/zero-credit-video-production/releases/download/v1.0.0/0creditvdo-v1.0.0.zip
Extract the 0creditvdo folder into .agents/skills/0creditvdo in this project. Read SKILL.md and run scripts/production.py check. Report any missing Python or FFmpeg components.
```

The download is public. The package already names the folder and skill `0creditvdo`. Start a new session if the skill does not appear. [Codex skill discovery](https://developers.openai.com/codex/skills)

Prepare a storyboard with the scene order and timings, local images or video clips, and a recorded narration file. Music is optional. Use assets you have permission to use. Attach the files or place them in the project and point Codex to them. Then paste:

```text
$0creditvdo
Use the supplied storyboard, visuals and narration. Render the final MP4 with FFmpeg and run technical QA. Return the final.mp4 and qa.json paths. Tell me if any required media is missing.
```

Play the final MP4 and review the scene order, text and sound before using it. The renderer uses supplied narration. Thai TTS inference and stock acquisition have yet to be verified. See [TEST-REPORT.md](TEST-REPORT.md).

For manual installation, extract the whole folder into `~/.agents/skills/0creditvdo/` for Codex or `~/.claude/skills/0creditvdo/` for Claude Code. Invoke `$0creditvdo` in Codex or `/0creditvdo` in Claude Code. [Download the ZIP](https://github.com/NowaT5/zero-credit-video-production/releases/download/v1.0.0/0creditvdo-v1.0.0.zip)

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
