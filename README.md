# Zero Credit Video Production

`0creditvdo` turns a storyboard into an MP4 using scene-specific footage or artwork, local narration and original music. It uses no paid APIs or generation credits.

## Start with Codex

From Codex in your local video project, paste this setup request once.

```text
Download https://github.com/NowaT5/zero-credit-video-production/releases/download/v1.2.0/0creditvdo-v1.2.0.zip
Install the 0creditvdo folder under .agents/skills/0creditvdo in this project.
Read the included README and references/toolchain.md, set up the local dependencies, and run scripts/storyboard_only.py check.
```

Attach just your storyboard or paste its text, then send:

```text
$0creditvdo
Produce an MP4 from this storyboard. Find or create visuals for each scene.
Create the narration and music, then check the actual pictures and spoken lines.
Return final.mp4 and qa.json.
```

Live-action briefs use scene-specific footage or matching visuals. Thai narration uses MakHam locally. Initial tool and voice downloads are covered in the bundled setup guide. For Claude Code, install the folder under `.claude/skills/0creditvdo` and use `/0creditvdo`.

[Download the complete v1.2.0 Skill and source package](https://github.com/NowaT5/zero-credit-video-production/releases/download/v1.2.0/0creditvdo-v1.2.0.zip). The ZIP contains the newer workflow and tests. The commands below document the older asset-led scripts tracked in this repository.

## Legacy asset-led editing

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

Asset-led editor scope: local video/image scenes, source trims, hard cuts, aspect-preserving letterbox, constant frame rate, voiceover and optional looping music, normalization, MP4 and technical QA. No stock downloader, TTS inference, auto subtitles, lip sync, transitions or text compositor. Thai typography must be baked into supplied visuals using a suitable licensed font/shaping engine.
