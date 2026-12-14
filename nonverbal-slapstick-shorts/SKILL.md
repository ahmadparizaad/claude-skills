---
name: nonverbal-slapstick-shorts
description: Write, review or render readable non-verbal (no dialogue) 2D slapstick cartoon Shorts, 20-35 s, two characters. Rules for hook, spine prop, contact, cause and effect, beats, punchline timing, camera, sound and world, measured from ~40 top Shorts (Larva, Oddbods, Tom & Jerry, Mr Bean animated, Alan Becker, Shaun the Sheep, Haru & Haruka). Use when writing a gag script, building or fixing a cartoon renderer, judging whether a cartoon Short is readable, or studying a reference cartoon video ("watch this video", "why can't I follow this episode", "make the gag land").
---

# Non-verbal slapstick Shorts

With no dialogue, the viewer only understands what they can *see change*. Our first renderer played a body pose with a prop label attached. Props vanished after their beat, characters never touched, the goal was never shown, and 30 s of poses read as wandering. Every rule below fixes one of those four failures. The measurements behind each rule are in `references/evidence.md`.

## 1. The four laws (reject any script that breaks one)

1. **Goal in frame by 2 s.** Show an object plus a verb: the predicament is already happening (frozen, stuck, chased), or the wanted object is visible. Add a 2-4 word premise title burned in for the whole Short ("BLOCK IT UP"). Never explain the premise with speech.
2. **One spine prop.** A single prop is on screen for most frames. Every beat changes its state: placed → used → backfires → broken or stuck on someone. A state change stays visible for 10 s or more. A prop never appears for one beat and vanishes.
3. **Contact every 2-6 s, and the effect shows 1-2 s after the cause.** Use hit, push, grab, throw, fall-on or launch, with the effect in the same shot or the next cut. The best gags are 4-6 link chains (lever → lamp → hopper → coal → spill), each link 1-3 s and visible.
4. **Short and tight.** 20-35 s, 3-5 beats, one action and one visible result per beat. Hold no pose longer than ~3 s unless the hold *is* the joke. Escalation is the same action, bigger, or a counter on screen ("Level 1 / 2 / 3 / 100").

## 2. Beat template (20-35 s)

| t | beat | on screen | sound |
|---|---|---|---|
| 0-2 s | **Goal** | wide shot: both characters, spine prop, premise title | low bed starts |
| 2-8 s | **Setup** | the prop is placed or built where we can see it | small hit on placement |
| 8-20 s | **Attempt + escalation** | 1-3 tries, each bigger; contact every 2-6 s | +8 to +15 dB per contact |
| ~85-90 % | **Backfire** | the prop hits the *planner* (fall-on, launch, slam) | 0.3-1.7 s near-silence, then a +20 to +30 dB hit |
| next 1-2 s | **Reaction** | close-up: wide-open mouth, wide eyes, squash/stretch, held 1-1.5 s | silence or a sting |
| last 2-3 s | **Button** | final image or tag (bucket on head and a grumpy hold, smug arms-fold, sign drop) | drop to silence 0.5-1.5 s |

No fade-outs, no mid-action endings, no subscribe or credit tail.

## 3. Craft rules

- **Characters:** one flat colour and one silhouette cue each (hat, gloves, crown). Emotion that reads in one frame: a wide "AAH" mouth, clenched teeth, wide white eyes, tongue out for panic, hands over the eyes, crossed arms. Squash and stretch on every hit. Make the relationship one-directional: one character starts the action, the other is the target.
- **Camera:** open wide so the set, both characters and the prop are readable. Cut to a close-up for each reaction, every 8-12 s. Shots average 2.5-5 s, and 1.3-2 s only inside one gag run. Cut *on* the hit: the contact frame starts the new shot, with a 1-3 frame impact burst (starburst, speed lines). A single locked-off shot is fine for a 20 s gag.
- **Sound (no words; grunts and gasps are fine):** a steady low bed at about −20 to −35 dB. Spike only the 1-2 biggest beats. Dip to near-silence between gags so the hits have contrast. Use original foley only: claimed music cuts the Shorts revenue pool by 50-67 %.
- **World:** 1-2 locations, 3 at most. Each is a flat colour plate with one dominant palette, and a palette change marks a new beat. The set *is* the setup: the hole to plug, the ledge, the cabinet. Never break the art style for more than 2-3 s.

## 4. Writer output: write events, not poses

Each beat names an actor, a verb, a prop and the prop's resulting state, so the renderer can show cause and effect:

```json
{"premise": "BUCKET TRAP", "spine_prop": "bucket", "beats": [
  {"t": 0,  "actor": "bonk", "verb": "points_at", "target": "flat", "prop_state": {"bucket": "in_hand"}},
  {"t": 4,  "actor": "bonk", "verb": "places", "prop": "bucket", "at": "ladder_top", "prop_state": {"bucket": "on_ladder"}},
  {"t": 14, "actor": "flat", "verb": "walks_past", "prop_state": {"bucket": "on_ladder"}},
  {"t": 22, "actor": "bucket", "verb": "falls_on", "target": "bonk", "prop_state": {"bucket": "on_bonk_head"}, "sfx": "silence_then_hit"},
  {"t": 24, "actor": "flat", "verb": "reacts", "camera": "closeup"},
  {"t": 27, "actor": "bonk", "verb": "button_hold", "prop_state": {"bucket": "on_bonk_head"}}
]}
```

Lint every script before rendering:
- A premise and a spine prop are set.
- The spine prop appears in ≥ 60 % of beats.
- There is contact before 10 s.
- No gap between contacts is longer than 6 s.
- The total is ≤ 35 s.
- The backfire is at 80-95 %.
- There is a button.
- No two actions are in one beat.

## 5. What a renderer must support (in priority order)

1. **Props that persist in the world, with a state:** placed, held, thrown, falling, broken, stuck on someone.
2. **Actions where characters make contact,** with the effect 1-2 s after the cause and an impact burst on the contact frame.
3. **A premise title** for the whole Short. This is the cheapest fix for "the goal is never shown".
4. **Camera:** a wide establishing shot, a reaction close-up on whoever reacts, and a cut on the hit.
5. **A sound timeline per beat:** a low bed, ducked silence before the payoff, a big hit, smaller hits on other contacts, and a drop at the end.

## 6. Review checklist (watch with the sound off, then on)

- [ ] Sound off, at 2 s: can you say what each character wants?
- [ ] Can you name the spine prop, and does it stay visible?
- [ ] Does every few seconds show contact or a visible change?
- [ ] Does the backfire land on the planner, and can you see why?
- [ ] Is there silence before the big hit, and a button at the end?
- [ ] Is any stretch over 3 s just walking or posing? If so, cut it.

## 7. Studying a reference video

`scripts/watch.sh <youtube-url> <outdir>` needs yt-dlp, ffmpeg and openai-whisper. It turns a video into what an agent can watch and hear:
- `sheets/` contact sheets at 2 fps, with the time stamped on every frame. Read them in order with the Read tool.
- `cuts.txt` shot cuts. The detector undercounts on dark palettes, so count by eye too.
- `loudness.txt` dB every 0.5 s. A jump of 10 dB or more is an impact or sting; a steady level is the music bed. It does not tell a boing from a thud.
- `transcript.txt` from Whisper. It hallucinates lyrics over music, so do not treat it as dialogue.

To research a new niche, give 5-6 cheap subagents one or two channels each. Ask each for a second-by-second beat log per video, then patterns with numbers, then "what to copy". Merge the results into `references/evidence.md`, and spot-check one claim against the sheets yourself.
