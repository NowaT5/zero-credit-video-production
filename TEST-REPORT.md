# Verification report — 1.0.0

Date: 2026-12-02 (Asia/Bangkok). Windows; Python 3.12; installed local FFmpeg/FFprobe n7.1.5. No paid APIs, keys, generation services, purchased credits or external stock were used.

## Unit and integration tests

`python -m unittest discover -s tests -v`: **12 tests passed**. Includes path traversal/URL/missing-file rejection, invalid numeric values, missing dependencies, command failures, source duration, rights assertions, hash mismatch, narration normalization, actual render/decode and refusal to overwrite an output folder.

An initial real-render test exposed variable timing after concat. Output now explicitly sets constant fps; the complete test suite and independent smoke render passed after the correction.

## Real MP4 smoke test

`python scripts/smoke.py NEW_DIRECTORY`: passed using original generated moving test bars, solid color, and two mathematical tone WAVs. Four seconds, 320x180, 24 fps, H.264 yuv420p, AAC stereo 48 kHz. All nine automated QA checks passed, including full decode and non-silent audio. The command regenerates the fixture project and MP4 locally.

Frame samples at one and three seconds visually inspected: bars then the intended solid blue card. This was sample-frame inspection, not complete human playback/listening. Speech intelligibility, editorial approval and delivery loudness certification are not claimed.

## Package checks

`python scripts/check_package.py`: checks exact simple frontmatter, required files and linked references. The bundled general skill validator was attempted but could not import PyYAML in the host runtime. This does not affect the standard-library production scripts. No claim of a successful general YAML-validator run or actual Codex/Claude installation is made.

## Thai TTS — unverified

No TTS inference/model is bundled or tested. The supported narration path is user-provided licensed audio. Synthetic fixture tones do not demonstrate voice quality or commercial Thai-model licensing.

## Stock acquisition — unverified

No stock search/download was performed or implemented. Manifest byte identity and required rights fields were tested; human review of retained license evidence is still required for real external assets.

