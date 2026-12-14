---
name: music-synced-ai-short
description: Plan and produce a short AI film (desi superhero parody, reel or short) cut to a music track, with consistent characters, using Google Flow via flow-mcp (free stills, cheap 360p video drafts). Use when the user wants an AI short, reel, "Desi <hero>" episode, or music-synced clips from characters. Covers beat-mapping a YouTube song, casting, character locking, shot list, drafts, and assembly.
---

# Music-synced AI short

A proven pipeline from "Desi Iron Man Part 1" (2026-11-24). Read `references/learnings.md` once at the start; it holds the gotchas that cost the most time.

## 0. Pre-flight (do this first, in parallel)
- `flow_status`: you need signed in, in a project, and credits > 0. If the user has no Flow setup, see learnings §Setup.
- If the account has no credits, Higgsfield can't generate anything. Check `mcp__higgsfield__balance` once and never plan around it. Never suggest a second account to get another free trial.
- Beat map (a Haiku subagent is fine): `yt-dlp -x --audio-format wav` into a new scratch dir, then
  `python -I ~/.claude/skills/music-synced-ai-short/scripts/analyze_track.py track.wav analysis.json`
  (needs librosa, numpy and scipy in a venv). Output: BPM, beats, bars, onset peaks, per-second RMS. The sections in the report come from librosa segmentation.
- Reference research (optional, Haiku): `yt-dlp --flat-playlist --dump-json` on the reference playlist. Get views, length and cuts per minute with ffmpeg `select='gt(scene,0.35)'`. Subtitles are often HTTP 429, so don't wait on them.

## 1. Cast (stop for approval)
- Original characters only; the named IP is a loose vibe. Desi twist: a "loha"/"jugaad" origin, the setting, a villain archetype.
- Usually 3: hero (underdog), villain (oppressor), ally/comic relief. An AI voice needs no image.
- Ask once, in one AskUserQuestion: approve the cast, AI face or own photo, style (default photoreal).

## 2. Characters in Flow (free)
1. Draw each portrait with `flow_generate` type `image`, 3:4, max_credits 0. Put the full look, including clothes, in one prompt.
2. Show each image (Read the file) and stop for approval.
3. `flow_character` with `image` set to that file, plus `look` (only what the picture shows) and `personality`. Reference it as `asset:<Name>`.
4. For a costume or suit, generate an image with `reference_images:["asset:Hero"]` plus `outfit:"..."`. Then a second image with `reference_previous:true` (helmet on). Save the face-visible one as its own character ("Hero Mk-1").

## 3. Shot list (write to `~/flow-mcp-out/<Project>/shotlist.md`)
- Pick a section of the song of about 60–90 s: a quiet intro, then the drop for the reveal or action.
- Intro: 1 cut per 2 bars. After the drop: 1 cut per bar. Put hard hits on the onset peaks.
- Flow's minimum clip is 3 s: always generate 3 s and trim to the slot in assembly.
- Columns: #, slot (s), length, character asset, shot (one action, one camera move).
- Hook in the first 2 s: a close-up of an iconic detail (eyes or lamp igniting) plus a title added in the edit.
- End with the villain as a cliffhanger plus a "Part 2" card. Put the title and end cards in the edit, never in a prompt.
- Cost line: N × 3 s. 360p = 3 credits per clip, 720p = 9 (Omni 1.2 Flash).

## 4. Drafts → finals
- ASK the aspect ratio first (cinematic = `16:9`; Shorts/Reels = `9:16`). Never assume vertical from reference videos. Send ONE `flow_generate` call per act, `duration:3`, `resolution:"360p"`, `model:"Omni 1.2 Flash"`, `max_credits:4`, `reference_images` up to 3 assets.
- Prompt order: timed action ("0.0-1.5 s: ... 1.5-3.0 s: ..."), then shot and camera, location, style, light, then "Sound: ..., no dialogue".
- Scene numbers keep counting across the whole project; record the shot → scene-NN mapping.
- `flow_wait` until finished. Look at frames from the middle of each move, not just the first and last frame. Show the results and redo failures one at a time.
- User's preferred workflow: 360p clips ARE the finals; enhance/upscale and grade them in the edit (no 720p re-generation). Flow's own free `download_quality:"upscaled"` (1080p) is an option.

## 5. Assembly
- `flow_assemble` (or ffmpeg): trim each clip to its slot, put the track section underneath, and mute the clips' own audio.
- Warn the user once that a copyrighted song may be claimed or muted on YouTube or Instagram.
