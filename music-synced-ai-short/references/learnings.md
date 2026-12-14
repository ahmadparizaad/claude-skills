# Learnings: Desi Iron Man Part 1 (2026-11-24)

## Tools and accounts
- **Higgsfield**: the old account was on an Ultra MCP trial with 0 credits and auto-renew cancelled. A new account is Free with 0 of 10 credits. Top-ups weren't offered; only the $45/yr Ultra annual plan was. Don't build a plan around Higgsfield without credits. The character-sheet workflow there (casting read → face on soul_2 → flat-lay → gpt_image_2_6 sheet) works well but costs credits.
- **Google Flow via flow-mcp** (github.com/GTAI-1/flow-mcp, cloned to `~/flow-mcp`): images cost 0 credits. The account had 1,050 credits. Omni 1.2 Flash at 720p costs 3 credits per second, and 360p costs a third of that. Minimum clip is 3 s.
- The user prefers Higgsfield's **MCP** over its CLI.

## Setup (flow-mcp)
- `git clone` to `~/flow-mcp`, then `npm ci`, then `npm run build`. Then `claude mcp add --scope user flow -- node ~/flow-mcp/dist/index.js`.
- npm blocks the install scripts for onnxruntime-node, protobufjs and sharp. They're only needed for Kokoro narration, so Flow works without them.
- Sign-in: the user runs `! cd ~/flow-mcp && npm run login` and signs into Google in that Chrome window. Then `/mcp` → reconnect flow.
- The source was reviewed: it only talks to Google, Hugging Face and localhost. It drives the Flow website through the Chrome DevTools Protocol (CDP) on port 9333. Automating the site likely breaks Google's terms of service, so tell the user once.

## Debugging Flow failures
- `waiting for getByRole('button', { name: /Agent$/ })` or `'Settings trigger'` timeouts mean **a Flow popup or overlay is covering the page**, or the page is still loading. Don't patch the selectors.
- Fix: ask the user for a screenshot of the Flow Chrome window, or inspect it read-only. Connect `playwright-core` (from `~/flow-mcp/node_modules`) to `http://127.0.0.1:9333` and list the composer buttons' `aria-label`s. Expected labels: "Flow Agent" (toggle), "Agent settings", "Start generation", "Add ingredients to the prompt box".
- After two identical failures, cancel the queued jobs (`flow_cancel`) and investigate. Don't keep retrying.
- `flow_new_project` gives a clean project, but characters belong to a project and must be made again in it.

## Generation lessons
- `flow_character` with `describe` failed while the overlay was there. The reliable path is to draw the image first, then run `flow_character` with that image.
- `outfit` on a scene keeps the face but swaps the clothes. `reference_previous` keeps a costume identical in a follow-up image.
- flow-mcp adds a CHARACTER LOCK and NO-TEXT block to every prompt automatically, so keep your prompts lean.
- Images put garbled text on signs. Keep signs out of frame or soft, and add titles in the edit.
- Video models break on: sparks and debris, crowds, thrown or falling objects, props passing between hands, vehicles turning, and on-screen text. Use one clear action per clip and a timed timeline.

## Pacing reference (Desi Batman by Sujal Jaiswar, credited to Higgsfield Cinema Studio)
- Part 1: 54 s, about 65 cuts per minute. Part 8: 3:00, about 75 cuts per minute, 1.2M views.
- Hook: a masked close-up plus a Hindi title at frame 0. The costume is cheap and homemade and played straight. Episodes are numbered "Part N".

## Token savers
- Haiku subagents for the beat map, playlist research and prompt writing.
- Don't load Higgsfield's long workflow reference files unless Higgsfield has credits.
- Generate an act in one batch call, and call `flow_wait` without job ids only when you need the whole queue (the output is long). Otherwise pass job ids.

## Story logic and assembly (added 2026-11-24)
- Check props for real-world logic before rendering a batch: a real flame in the armour would burn him. Fix the reference image first (Flow image edits are free), then update the character with `flow_character_edit` (change plus a full new `look`). Only re-render the shots where the prop is visible.
- `flow_cancel` on a job that is already running returns it as done and still costs credits; only queued jobs are saved.
- Prompt words like "glowing saffron" can turn into real fire in wide shots; add "no fire, no flames, no smoke".
- Rough cut: `scripts/rough_cut.py` (edit its SHOTS table). Slot lengths are counted in frames from the absolute times, so the cut never drifts. To land a hit on a beat, find the event frame with `ffprobe -f lavfi -i "movie=clip.mp4,signalstats" -show_entries frame_tags=lavfi.signalstats.YAVG` and set the in-point to that frame.
- Flow's free `download_quality:"upscaled"` turns 360p Omni clips into **720p** (1280×720, 72 frames), not 1080p. `flow_download` saves files as clip-01..NN in request order (max 30 per call, about 1 per minute), and the next call reuses those names: rename them right away.
- Final edit in Remotion (the user's choice): a template is at `~/flow-mcp-out/DesiIronMan/edit` (`src/timeline.ts` holds the shot table with in-points and slow-mo `rate`; `Main.tsx` has the title, end card and music fade). `OffthreadVideo` can't play in reverse, so reverse a clip with ffmpeg first. Render: `npx remotion render <id> out/x.mp4 --codec h264 --crf 16` (about 5 min for 88 s at 1080p).
- Use slow motion (0.5–0.8×) on hero beats (walk-out, impact, villains arriving), keeping the cut points on the beat grid.

## Stills and inserts (added 2026-11-25)
- flow-mcp's CHARACTER LOCK is added to ANY reference, including `asset:<image>`, so "same image with one change" comes back nearly identical, and re-ageing a character (a young version for a flashback photo) is blocked. Draw those with NO references and describe the look in words.
- Faded, old-photo or graded looks: do them in post with PIL/numpy on the exact region. That's deterministic, and models ignore "faded". Mask saturated props that overlap the region (e.g. a marigold garland) so they keep their colour.
- A push-in on a still needs no video model: ffmpeg `scale` the still to 4x, then `zoompan` with a cosine ease, plus `noise=alls=4:allf=t`. It costs 0 credits and nothing morphs. Flow's local-file upload (`first_frame` or a reference path) has timed out at 90 s; `asset:` references avoid the upload.

## Reference breakdown: Desi Batman Part 5 (1:46, 246K views) and Part 8 (3:00, 2.2M views), measured 2026-11-25
- Both use the same 108 BPM theme. About 31-35 cuts a minute; median shot 1.3-1.5 s, with long holds of 4-18 s for chases and emotion. Only 19-34% of cuts land on a beat: the music is a bed, and the cuts follow the action. Lock only the big hits.
- Entry formula (the buffalo, Part 5, 31-48 s, over the drop, 11 shots): a silhouette/cape build-up → ECU of an iconic detail (eye, nose-ring chain) → reveal wide with god rays → mount → ground-level hooves and dust → head-on charge → ECU of the emblem (bat pendant on the chain).
- Part 8 is a summon: the hero whistles through his fingers → the buffalo bursts from an alley → rams the vehicle. Emblem inserts recur all through the series.
- Impact technique: show the same hit 2-3 times from different angles in slow motion (the splash fall, Part 8 124-127 s).
- Reaction shots of kids and bystanders after every big beat. Comic everyday details (brushing teeth in the mask). Grounded rural locations, warm natural light.
- Endings carry emotion (a kid in a bat mask, a salute, an open hand in the rain), plus a red Devanagari title.

## Fight choreography (added 2026-11-28)
- A plain text-to-video fight comes out static and posed, with fake contact. What worked: per beat, draw a free wind-up still and a follow-through still (reference_previous on the second), then animate between them with `first_frame`/`last_frame` as `asset:<Project>-scene-NN`. Note: frames mode drops reference_images, so the stills carry the character lock.
- Stills: low angle, rain, headlight backlight, anamorphic flare, and "cinematic stunt choreography / martial arts sparring" wording. One beat per clip (catch, block, slip).
- Check the CONTACT POINT in both stills before spending: a "dodge" still with the lathi touching the goggles reads as a hit. Use a side-on profile view and say "clear empty air between X and Y".
- If Chrome restarts mid-queue, jobs fail with "browser has been closed" or "no project is open". Requeue once the tab is back on the project.

## Bot detection (2026-11-29)
- On 2026-11-29, image jobs failed with a Flow tile reading: "Failed. We noticed some unusual activity. Note that browser extensions that modify the page may cause issues."
- flow-mcp reports this only as "tile menu has no Download item". It is Google flagging the automation, not a content refusal. To confirm, screenshot the Flow tab over CDP (read-only).
- Stop queueing at once, because retrying while flagged risks the account. Wait a few hours, or have the user generate by hand from the prompts.
