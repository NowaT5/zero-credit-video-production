# Local dependencies

Python 3.10+; FFmpeg/FFprobe from a trusted distribution linked by https://ffmpeg.org/download.html. Required encoder/filter capabilities are checked by `check`. Existing locally installed binaries may be used; never install packages globally or change other repos just to run this skill. Set FFMPEG/FFPROBE if PATH discovery fails.

Standard library only. Windows, Linux and macOS paths are supported by pathlib/subprocess argument arrays; only Windows execution has been tested for this release. No shell evaluation, auto downloads, credentials, Remotion or HyperFrames dependency. FFmpeg filter reference: https://ffmpeg.org/ffmpeg-filters.html . Local hardware time, storage, electricity and the agent subscription are not claimed to be free.
