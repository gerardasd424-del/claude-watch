---
description: Watch a video (URL or local path). Downloads with yt-dlp, extracts frames with ffmpeg, transcribes from captions or Whisper, and answers questions about what's in the video.
argument-hint: <video-url-or-path> [question]
allowed-tools: [Bash, Read, AskUserQuestion]
---

Invoke the `watch` skill (defined in SKILL.md) with the user's arguments: $ARGUMENTS

Follow every step in SKILL.md, from the Step 0 preflight through the Step 5 cleanup. Answering the user is not the last step: the report fill and the vault steps come after it. If the user provided no arguments, ask them for a video URL or local path before proceeding.
