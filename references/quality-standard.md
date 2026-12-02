# QA scope

Automated: H.264/AAC, dimensions, fps, yuv420p, 48 kHz audio, runtime tolerance, full decode without reported error, and non-silent audio. Render requests MP4 faststart, CRF 19 and 192 kbps AAC. No claim that MP4 bitrate equals the encoder target exactly.

Manual: watch every scene; verify sequence, trims, aspect ratio, legibility, brand, claims, Thai spelling/shaping, black/frozen frames, watermarks, narration intelligibility, audio masking and rights evidence. The fixture's solid color is intentional. The script lists these as pending and does not automatically pass them. Technical pass is not production acceptance. No automated perceptual black/freeze detector or LUFS conformance certification in v1.0.0.
