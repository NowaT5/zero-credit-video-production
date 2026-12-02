# Narration and TTS boundary

Supported v1.0.0 path: user supplies licensed audio. Normalize with the voiceover command, place result inside project, record rights and hash, then render. A synthetic tone is only an engineering fixture and cannot substitute for spoken narration.

No commercially cleared model is bundled. TTS inference and Thai pronunciation have NOT been tested. If adding local TTS later, first retain exact model version/hash, model card, training/data terms, commercial permission and attribution evidence. Engine license does not clear model weights, voice identity or training corpus. Do not default to a Thai Piper model based on the engine's license. If evidence is missing, use user-provided audio and report the limitation. Never call a paid/trial TTS API as a fallback.

Mixing uses 48 kHz stereo and loudnorm target -16 LUFS, -1.5 dBTP, LRA 11. This is single-pass normalization, not certified measured delivery compliance. Optional music is looped and attenuated; no automatic sidechain ducking. Listen for masking and revise gain. Preserve requested speech content and record any duration changes.
