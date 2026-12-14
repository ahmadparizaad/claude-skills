---
name: fight-scene-craft
description: Design, shot-list and cut a fight or action sequence, mainly for AI-generated shorts (Flow, Higgsfield), using grammar learned frame by frame from a real Netflix fight scene. Use when the user wants a "fight scene", "action sequence", "choreograph a fight", "fight beats", an "AI fight short", or a desi hero fight, or wants to break down a reference fight video frame by frame.
---

# Fight scene craft

Grammar learned from a frame-by-frame study of the fight in *Blast* (Netflix India). The evidence, with timestamps, is in `references/blast-breakdown.md`. Read it when you need the reason behind a rule.

For casting, character locking, Flow generation and assembly, use `music-synced-ai-short`. This skill covers only how the fight is built.

## Workflow

1. **Reference (optional).** If the user gives a fight video, break it down:
   ```
   ~/.claude/skills/fight-scene-craft/scripts/analyze_fight.sh <url|file> <scratch-dir> [end-sec] [burst-start] [burst-len]
   ```
   - Output: shot stats per 10 s window, cut times, loudness dips, 4 fps contact sheets, and a 12 fps strip of the densest burst.
   - Read the sheets with the Read tool, then write a breakdown in the same shape as `blast-breakdown.md`.
   - Copy the patterns, not the footage.
2. **Phase map.** Fit the story onto the six phases below and fix the length of each.
3. **Shot list.** For each phase, write shots from the shot grammar. Each shot gets:
   - a type and a length
   - a single action
   - its sound (a hit, a line, or silence)
4. **Generate.** See the AI translation section, then hand off to `music-synced-ai-short` for production.
5. **Cut check.** Run `analyze_fight.sh` on your own edit and compare the averages per window with the targets below.

## The six phases (proportions from a 125 s scene)

| # | Phase | Share | Avg shot | Sound |
|---|---|---|---|---|
| 1 | Standoff: circling, faces, one spoken line that triggers it | 25% | 2.3 s tightening to 1.3 s | Low, about −22 dB |
| 2 | Burst A: first exchange, the hero is tested | 22% | 1.4 s | Loud hits |
| 3 | Breath: cutaways to watchers, the hero re-reads the room | 6% | 2 s | Medium |
| 4 | Burst B: escalation with an improvised weapon | 18% | 1.2 s | Loudest, then **0.5 s of silence** |
| 5 | Burst C: the kill or decisive blow, fastest cutting | 13% | 1.1 s | Peak, then **1 s of silence** after it lands |
| 6 | Aftermath: long takes, a new threat reacts, end on a watcher | 16% | 2–5 s | Low |

Rules:
- Each burst cuts faster than the last.
- The aftermath has the longest shots in the scene.
- Use silence twice: before the final burst and after the kill.
- For a 30–45 s short, keep the phases and shrink them. You can merge phases 2 and 4, but keep the breath and the silences.

## Shot grammar

- **Still under threat.** A weapon is held at the hero's face and the hero doesn't move. Only the eyes move. Hold 2–3 s, the longest shot in the burst, then explode.
- **Hit, then reaction.** The strike is one shot and the victim's reaction is a new angle, often a reverse over the hero's shoulder. Cut on the impact frame.
- **Micro-shots.** 2–4 frames, 3–5 in a row, only at the peak of a flurry.
- **Re-anchor wide.** After every flurry, use one full-body wide so the viewer knows where everyone is.
- **Angles:**
  - Low angle on the hero.
  - Ground level when someone falls, so the body slides toward the lens.
- **Watcher cutaway.** Every phase change passes through a watcher's face: an ally, a hidden enemy, or the mastermind.
- **Improvised weapon.** Take it from the costume or the set (saree, dupatta, belt, chair, slab), then disarm the enemy and use their weapon. Give it 3 shots:
  1. Grab.
  2. An insert of hands or cloth.
  3. The payoff.
- **Force inserts.** Bare feet sweeping a leg, bangles on a gripping hand, a fallen head on the floor.
- **Set destruction.** One throw per scene goes through furniture. Shoot it handheld so the camera crashes with it.
- **Kill through reaction.** Show the throw, then the result on the body, then silence on a held frame. Use no slow motion and no gore close-up.
- **Bookend wides.** Open on the hero alone in a wide and close on the same wide with bodies on the floor.
- **Grade.** One warm practical-light palette, with deep focus in fights and shallow focus in standoffs.

## AI video translation

- Generators give 4–8 s clips, but fight shots average 1.1–1.5 s. Generate **one action per clip** and trim to the 1–2 s around the impact. Never ask for a whole exchange in one clip, because the motion turns to mush.
- **Hit and reaction are separate clips**, each from its own camera angle. The cut hides any contact the model can't sell.
- Use stills for micro-shots: an image, or a 1 s trim, of a fist, a weapon or a face. They are cheap and need no physics.
- Generate **watcher cutaways and stillness shots first.** They are the easiest and they carry the tension.
- Prompt shape: `[shot type + angle], [one character], [one verb with direction], [prop], [lighting/grade], handheld, motion blur`. Example: `low-angle medium shot, woman in dark green saree yanks a sledgehammer from a thug's grip using her wrapped saree end, warm tungsten room, handheld, motion blur`.
- Keep characters adult (18+); see the `flow-refuses-child-characters` memory.
- **Untested:** whether Flow or Higgsfield accept weapons at a face, knives or blood. Probe with one still before planning shots around them. A kill can be told entirely through the throw, the fall and the reaction.
- Sound carries a fight when the motion is weak:
  - a hit sound effect on every impact cut
  - music ducked under the silence beats
