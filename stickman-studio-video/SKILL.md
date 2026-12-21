---
name: stickman-studio-video
description: Generate and review videos with Stickman Studio (github.com/atharv01h/Stickman-Studio) headless, especially on Linux/VPS. Covers the exact run command and env vars, how to write preplanned_scenes so props, poses, bubbles and cameras match the narration, known engine quirks, and how to review the output frame by frame. Use when asked to make, fix or review a stickman video with that repo.
---

# Stickman Studio video (headless)

Learned 2026-12-21 on an Ubuntu 22.04 ARM VPS (ffmpeg 4.4, no GPU). Read all of this before the first render; each rule below cost at least one wasted render.

## 1. Run it

```bash
export STICKMAN_APPDATA_DIR=<dir that contains models/kokoro>   # REQUIRED, absolute path
export QT_QPA_PLATFORM=offscreen
<repo>/.venv/bin/python main.py --batch job.json                # 1.5-2.5 min for ~25 s of video
```

- Without `STICKMAN_APPDATA_DIR` the app silently creates an empty app-data dir, has no Kokoro voices, and renders a **silent narration** (log shows `All local TTS backends failed ... powershell`). Never write the var inside a single-quoted ssh string with `\$HOME`; use a literal absolute path.
- `job.json` is a list of `{"cis_mode": bool, "status": "pending", "params": {...}}`. `cis_mode:false` = Mode 1 "Moving Stickman" (use this one; it is far better). `true` = Cinematic Illustrated (generic props, split caption band).
- After the run the same file holds `status` and `output_path`. Reset `status` to `pending` and `output_path` to `""` before re-running.
- Mode 1 params that matter: `script`, `script_mode:"use_as_is"`, `preplanned_scenes`, `voice_id:"af_heart"`, `format:"9:16"`, `resolution:"720"`, `style:"s1_rsa_whiteboard"`, `music_style`, `music_volume:0.12`, `sfx_volume:0.5`, `caption_style:"bold_social"`, `use_hardware_encoding:false` on GPU-less hosts.

## 2. Linux / ffmpeg 4.x fixes the repo needs
Upstream is Windows-first. Needed (PR atharv01h/Stickman-Studio#2, branch `fix/linux-render-audio-and-walk-arms`):
- mixer ducking graph (music + SFX were silently dropped; fix = `asplit` voice, `aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo` on both sidechain inputs);
- NVENC must be test-encoded, not just listed (`BrokenPipeError` otherwise);
- bubble fonts need Linux paths (tiny unreadable text otherwise);
- walk/run arms counter-swing.
- `src/utils/system_info.py` imports `winreg` and fails on Linux; the VPS needs a Linux version of it locally (not part of the PR).
If you see `BrokenPipeError`, `No channel layout for input 1`, or microscopic bubble text, one of these is missing.

## 3. Prompting rules: write the scenes yourself
Do not rely on `script_mode:"auto_generate"` or a bare script. The auto planner fills templates (generic "the single insight that changes how you think" filler) and picks props by keyword ("tired" gives a sad face plus battery, "rest/sleep" gives a bed scene), which contradicts the narration. Pass `preplanned_scenes` instead, one dict per beat:

```python
{"id": 1, "duration": 4.0, "narration": "...", "action": "LIFT", "background": "FITNESS_GYM",
 "characters": ["PERSON_A"], "objects": [], "effects": [], "transition": "FADE",
 "camera": "MEDIUM", "emotion": "HAPPY", "caption_style": "highlight"}
```
Also pass `script` = the narrations joined. See `references/example_scenes.py` for a working 8-scene story.

Vocabulary lives in `src/engine/scene_planner.py` (`_VALID_ACTIONS`, `_VALID_BACKGROUNDS`, `_VALID_OBJECTS`, `_VALID_EFFECTS`, `_VALID_CAMERAS`). Rules that held up:
1. **One literal, drawable action per scene**, and narration that says what is visible ("he sprints", "he lifts a heavy crate"). Abstract lines get a generic pose.
2. **Lifting:** `LIFT` (crouch, pick up crate, hold). `HOLD_OBJECT` cycles through `POINT_RIGHT` (arm sticks out). The `LEVER_BOULDER` object is a tiny seesaw icon, not a boulder, so call it a crate.
3. **Thought/speech bubbles** need the `THOUGHT_BUBBLE`/`SPEECH_BUBBLE` effect **and** a quoted phrase (2-40 chars) inside the narration. Thought only if the narration also contains "thought", "wondered", "pondered" or "secretly"; otherwise it becomes speech. Effect alone shows nothing.
4. **Closed eyes:** `emotion:"SLEEP"` works in preplanned scenes. There is no lying-down pose: `SIT` draws a chair, `FALL` is a collapse. Write the narration as "sat down", not "lay down".
5. **Second character:** `characters:["PERSON_A","PERSON_B"]` (B is the red figure). For any two-figure scene use camera `WIDE` or `MEDIUM`. `CLOSE`, `REVEAL`, `PUNCH_IN`, `EXTREME_CLOSE` zoom 1.3x+ and crop a figure at the frame edge.
6. **Transitions:** avoid `WIPE` (white strip across the frame). Use `FADE`, `SNAP_CUT`, `CUT`.
7. **Props that work:** TROPHY, STAR, HEART, CLOCK, LIGHTBULB, CHART. **Avoid `BIRD`** (renders as a faint "v"). `MEDITATE_ZEN` draws pretzel-looped legs; prefer `STAND`/`CELEBRATE`.
8. **Pacing:** about 2.4 words/second; scene length = max(audio length, `duration`). Keep scenes 3-4.5 s and captions come out as 2-4 word chunks.
9. Backgrounds seen working: PARK, HIGHWAY_ROAD (city), FITNESS_GYM, MOUNTAIN, BEDROOM_RETREAT. Pick the background that matches the sentence, not the topic.

## 4. Review the output (do not skip)
- Audio: `ffmpeg -i out.mp4 -af volumedetect -vn -f null -`. Mean around -25 dB is normal; **-91 dB means silent narration** (see §1).
- Frames at exact seconds: `-vf "select='not(mod(n,24))',scale=360:-1,tile=3x2" -fps_mode passthrough`. **Do not use `fps=1`**: it picks frames about 0.5 s late and makes captions look missing. `drawtext` `n` is the output counter, so label tiles yourself.
- Check per second: figures, caption text, nothing cropped at any edge (zoomed cameras), eyes/bubble in dream-type scenes, no stray props.
- The companion `.srt` and the burned-in captions differ by up to ~0.2 s; judge on the burned-in video.
- Known leftover artifacts: thin orange edge strips at the left/top while the camera tilts or pans; captions can sit on feet.

## 5. Git hygiene on that repo
Branch off `main`, one commit per fix, conventional messages. Do not commit the local `system_info.py` rewrite or stray files (`=6.6.0,`, `batch_story.json`). Render from a detached worktree if you must prove committed code.
