# What working cartoon Shorts do (and ours don't)

Research of 2026-12-14. Six Haiku agents each watched 5–8 videos from the creators named in the
"Trending YouTube Kids Cartoon Niches" PDF, plus Mr Bean (animated) and Tom & Jerry. That is about 40
videos in total.

**Method.** `scripts/watch.sh` turns each video into:
- contact sheets at 2 fps with the time stamped on every frame;
- a list of shot cuts;
- the loudness every 0.5 s;
- a Whisper transcript.

The raw per-channel beat logs are not included here.

**Weighting.** The sources are weighted by how close they are to our format, which is non-verbal two-character
slapstick:
- **Strong:** Larva, Oddbods, Tom & Jerry, Alan Becker, Haru & Haruka ("Doro"), Shaun the Sheep.
- **Weak:** Pencilmation, Nutshell and Chikn Nuggit, which are dialogue or caption skits. Booba and
  MiAnimation, which are song clips.

**Spot-check.** I checked Larva "Block It Up" by hand:
- The title stays burned in for all 59 s.
- Both larvae plug the ice crack.
- The sound falls to −54.6 dB at 52.0 s, then rises about 22 dB at 52.5 s.
- Yellow turns green with cold at 53.5 s.

The agent's log matches.

---

## The four failures we had, and what every good video does instead

| Our failure | What they do (evidence) |
|---|---|
| **Props appear and vanish** | One prop is the *spine* of the video. It is on screen for most frames, and every beat changes its state: intact → grabbed → used → broken. Examples: Bean's Teddy changes state 4×. T&J's trap returns 4×. The Oddbods cabinet is on screen for all 28 s. Larva's frost stays on Red's head from 38 to 53 s. **A change of state stays visible for 10 s or more.** |
| **No contact, so no cause and effect** | Contact every **2–6 s** (T&J: ~15 contacts in 25 s; Becker: 1 per 2.5–3 s; Oddbods: each beat is a push or hit). Cause → effect within **1–2 s**, in the same shot or in the next cut (Haru: wand 21 s → bubble 22 s; Becker: TNT placed 22 s → blast 24 s → launch 25 s). Mr Bean builds **4–6-link chains** (lever → lamp → hopper → coal → spill), each link 1–3 s and visible. |
| **Goal never shown** | The goal is in frame at **0–2 s** as an *object plus a verb*: the predicament is already happening (Larva: frozen, bitten, chased at 0 s) or the target is visible (Oddbods: lamp and beds; Shaun: watering can at 0 s). Many also add a short **burned-in premise title** for the whole video (all 5 Larva: "Block It Up", "Protein sushi"; T&J: chalkboard or sign; Becker: "How to: HANDSHAKE!"). Text names the premise. Nobody uses speech for it. |
| **Too long, wandering** | Beats of **one action and one visible result, never 2 actions in a beat**. Larva: 8–9 beats in 58 s. Shaun / T&J: 3–4 beats in 21–35 s. A static hold over ~3 s reads as dead time (Larva's 5.5 s hold is the only stretch that drags). Pencilmation's "repeated offers with no escalation" for 41 s is exactly our wandering failure. |

---

## Rules for a Bonk & Flat Short

### Story
1. **Length 20–35 s** for one gag (Shaun at 21 s, T&J at 25–34 s, Becker at 13–38 s, Haru at 31–36 s). Go to
   ~58 s (Larva) only with 8 or more real beats.
2. **Shape:** goal in frame (0–2 s) → setup prop placed (by 5 s) → attempt → escalation (the same action,
   bigger: Larva's lunge → bite → fling → pillar; Becker's "Level 1/2/3/100") → backfire with contact →
   reaction close-up → button.
3. **First physical gag by 10 s** at the latest (T&J's Library at 1 s, Saloon at 10 s).
4. **Punchline at 85–95 % of the runtime** (Larva at 51–57 of 58 s; Becker at 36.5 of 38 s; Shaun's Telltale at
   43–47 of 49 s).
5. **End on a button, not a fade.** Use a final image or a 2–3 s tag (bucket on the head plus a grumpy hold;
   a smug arms-fold; a sign drops). Fades and mid-action endings are the weak examples (Larva's qJtu,
   Bean's A3, Haru's H2). No subscribe or credit tail.
6. **Escalation must be visible.** Either the same action grows bigger, or a counter or level is shown on screen.

### Characters and emotion
7. **One colour and one silhouette cue per character** (Tom is blue-grey with white gloves; Jerry is brown; Becker's
   figures are flat hues plus a crown or hat).
8. **Faces read in one frame:**
   - a wide-open "AAH" mouth;
   - clenched teeth;
   - wide white eyes;
   - the tongue out for panic;
   - hands over the eyes;
   - crossed arms.

   Use **squash and stretch on every hit.**
9. **Reaction holds:** 0.5–1.5 s for a beat reaction, 1.5–3 s for the final hold. Anything longer needs a
   visible reason (Bean's 7 s slump only works because an injury card pays it off).
10. **Relationship is one-directional:** one character starts the action and the other is the target.
    No cooperative gags (Larva, T&J).

### Camera and editing
11. **Open wide**, so the set, both characters and the prop can be read. **Cut to a close-up for the
    reaction.** Have a close-up every 8–12 s.
12. **Shot length is 2.5–5 s** on average. Only 1.3–2 s inside a single gag run (T&J 2.3 s; Oddbods'
    flip-book cuts of 0.3–0.5 s during the teleport gag). A locked-off single shot also works for a 20 s gag
    (Shaun's Flockography has 0 cuts).
13. **Cut on the hit:** the frame of contact is the first frame of the new shot (Becker). Add a 1–3-frame
    impact burst (starburst, zig-zag, speed lines; T&J).

### Sound (no dialogue)
14. **The bed stays steady and low, around −20 to −35 dB**: music or ambience under everything.
    Grunts, gasps and screams are fine (Haru, T&J). Never words.
15. **Silence before the big hit.** Drop to near-silence (−45 to −65 dB) for **0.3–1.7 s**, then a hit
    of **+20 to +30 dB**. All four strong Larva videos and Haru's roar do exactly this. The pause is the joke's
    timing.
16. **Big spikes go on only the 1–2 biggest beats.** Smaller hits get +8 to +15 dB (Oddbods' door slam +16.9; Becker's
    scene-change stings +8 to +14). T&J leaves some hits unspiked. Oddbods dips to −40 dB *between* gags,
    so each hit has contrast.
17. **End with a drop in level** to silence for 0.5–1.5 s.
18. Per the PDF: **original foley and SFX only, no claimed music** (it costs 50–67 % of the Shorts pool).

### Background and world
19. **1–2 locations per Short, 3 at most.** Each is a flat colour field or a simple plate with
    one dominant palette. A change of palette marks a new beat (Larva: brown cave → blue ice).
20. **The set supports the gag:** the hole to plug, the cabinet that teleports, the jar to dig into. The
    location *is* the setup.
21. **Never break the style** for more than 2–3 s (Larva's 18 s CG interlude is its worst video).

---

## What the renderer has to support (the work, in priority order)

Each item below is required by the rules above. All of them are missing from the current renderer.

1. **World-persistent props with a state.** A prop is placed, held, thrown, falls, breaks or is stuck on someone,
   and it stays on screen across beats until something changes it.
2. **Contact actions between actors and props:** hit, push, grab, throw-to, fall-on, launch, with
   cause → effect inside 1–2 s and an impact burst on the contact frame.
3. **A premise title,** 2–4 words burned in for the whole Short. This is the cheapest fix for "goal never shown".
4. **Camera:** a wide establishing shot, a cut to a reaction close-up on whoever reacts, and a cut on the hit.
5. **Sound timeline per beat:** a low bed, a ducked silence before the payoff, a large hit on the payoff,
   smaller hits on other contacts, and a drop at the end.
6. **Writer schema:** write events, not poses ("bucket falls on bonk"). Allow 3–5 beats, one action
   per beat, a punchline at 85–95 %, and a button. Reject scripts with no spine prop or with no contact
   in the first 10 s.

## Caveats
- **Sound effects aren't identified.** The loudness data shows *where* a hit lands, not *what it sounds like* (boing or thud). Each agent's
  music-versus-effects calls are inferred from the loudness.
- **Timing is ±0.5 s.** The contact sheets are 2 fps. The automatic cut detector undercounts, so the agents re-counted shots by eye.
- **The sample is small.** About 40 videos, most-viewed per channel. Some picks are search order, not verified top-view. Booba
  has no Shorts. Pencilmation's top Shorts all have dialogue.
- **Two sources disagree on hit loudness.** Shaun keeps hits quiet, while Larva and Oddbods use large spikes. These rules follow the slapstick majority.
