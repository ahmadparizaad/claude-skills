# Reference breakdown: "This Fight Scene is a BLAST" (Blast, Netflix India)

Source: https://youtu.be/-75YCAifaVM (142 s; story content ends at about 125.5 s, then an end card).
Analyzed 2026-11-29 with `scripts/analyze_fight.sh`, using 4 fps contact sheets for the whole scene and 12 fps for 36–48 s.
Footage is not stored here. Only the observed patterns are kept.

Numbers are approximate. Scene detection at threshold 0.15 adds false cuts on motion blur and misses some whip cuts.

## Setup
- One location: an old house with a living room, warm tungsten light, orange window glow and a lot of set dressing.
- Characters:
  - **Heroine** in a saree, unarmed, outnumbered.
  - Several thugs in checked shirts, carrying a sledgehammer, a machete and knives.
  - **Watchers**: a man peering from behind a carved wooden screen, a young woman, and a mastermind in black.
- The heroine never draws a weapon of her own. Everything she uses she finds or takes.

## Measured structure (74 shots, average 1.70 s)

| Phase | Time | Avg shot | What happens | Loudness |
|---|---|---|---|---|
| 1. Standoff | 0–30 s | 1.7 s (2.3 s at first, tightening to 1.3 s) | Face to face, thugs circle, "Kill them." line at 21 s | −20 to −25 dB |
| 2. Fight A | 30–58 s | 1.3–1.5 s, min 0.17 s | Hammer and knife thugs. She dodges, strikes back, and throws one over furniture | −13 to −17 dB |
| 3. Breath | 58–66 s | 2.0 s | Cutaways to the watchers, the heroine re-reads the room | about −19 dB |
| 4. Fight B | 66–88 s | 1.2 s | Saree used as a weapon, thug knocked to the floor | −12 to −15 dB |
| — | 87.5 s | — | **Near silence (−36 dB)**, then a hard cut to the new fight | — |
| 5. Fight C | 88–104 s | 1.1 s (fastest) | A different hero and enemy, knife thrown, kill | −13 dB peak |
| — | 104–105 s | — | **Silence (−37 dB)** right after the kill lands | — |
| 6. Aftermath | 105–125 s | 1.9–4.6 s (longest shots) | Mastermind checks the fallen man, slow push-in to a glare, wide shot of her alone, ends on a watcher | about −20 dB |

**Shape:** tension, a burst, a breath, a bigger burst, silence, the biggest burst, silence, a long hold. Cutting speeds up within each burst, and the aftermath has the longest shots in the scene.

## Patterns observed, with timestamps

1. **Still under threat.**
   - Hammer at 31–33 s: a thug holds a sledgehammer at her face from one side and a machete from the other. She doesn't move and her eyes slide sideways. The shot lasts about 2.5 s, which is long for this scene.
   - Knife at 46–47 s: a blade held across her face, and she stays still.
   - **Use:** show calm before violence. The longest shot in a burst is the one where nothing moves.
2. **Hit and reaction are separate shots.**
   - 38.3 s: elbow strike.
   - 40.6 s: cut to the thug's head snapping back, mouth open. This is a reverse angle from over her shoulder.
   - The impact frame is on the cut.
3. **Micro-shots on impacts.** From 42.3 to 43.75 s there are five cuts in 1.5 s, and some shots are 2–4 frames. They are used only at the peak of a flurry, never for setup.
4. **A wide shot re-anchors geography after a flurry.**
   - 41.7 s and 43.75 s: full-body wides show who is where.
   - 30.0 s: a wide of the thugs charging opens the fight.
5. **Low angles on the heroine, ground level on the fallen.**
   - 37.5 s: low angle from below the hammer.
   - 51 s: ground level as a thug hits the floor.
   - 82–87 s: floor-level camera as a man slams down and slides toward the lens.
6. **Cutaways to watchers between bursts.**
   - The man behind the screen at 11.5, 20.8, 58–60 and 87 s.
   - The young woman at 15.5, 61.8 and 97 s.
   - The mastermind at 5, 106 and 113 s.
   - Watchers carry the stakes and give the audience a breath. Each phase change passes through a watcher's face.
7. **Improvised weapons from the set or costume.**
   - Saree: at 71.9 s she whips the saree end, at 72.5–75 s she wraps it around her fist and the hammer handle, and at 75.2 s she yanks the hammer away.
   - Stone slab at 76 s: an insert of a heavy object filling the frame, then a cut to her face behind it.
   - Disarm at 77 s: she ends up holding the thug's weapon.
8. **Inserts sell the force.**
   - Hands at 72–75 s: a close-up of her hand twisting the cloth with bangles visible.
   - Feet at 47.5 s: the saree hem swirls, and a bare foot moves to sweep his leg.
   - Fallen man at 113–115 s: a close-up of his bald head on the floor and the mastermind's fingers checking him.
9. **Physics payoff with set destruction.** From 54 to 58 s a thug is thrown backwards over a chair and lands among the furniture, which collapses. This is filmed handheld and crashes into the frame.
10. **The kill is shown through reaction, then silence.**
    - 98.6 s: the knife is thrown.
    - 100.4 s: it is in the thug's chest. He falls against the wall, leaving a smear of blood.
    - 104 s: silence while the camera holds on the wall.
    - There is no slow motion and no gore close-up.
11. **Aftermath escalates through a different character.**
    - At 106–110 s the mastermind turns slowly in a long take.
    - At 113–120 s he kneels by the fallen man and glares up toward the camera.
    - The scene ends on a watcher's face rather than on the hero, which sets up the next threat.
12. **Bookend wides.**
    - 2 s: a wide of the heroine alone in the hall.
    - 122 s: the same kind of wide, now with bodies on the floor.
    - The same frame before and after tells the story.

## Camera and grade
- Mostly a mid-height handheld camera with fast whip pans. Coverage is mostly mediums. Close-ups are kept for stillness and reactions.
- The grade is warm amber and orange with crushed shadows, and practical lamps appear in frame.
- Shallow focus on close-ups in the standoff. Deeper focus on the wides during the fight.
