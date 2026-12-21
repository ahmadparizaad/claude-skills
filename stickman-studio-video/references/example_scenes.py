# Working 8-scene Moving Stickman story. Writes job.json for: main.py --batch job.json
# Scenes are hand-planned (preplanned_scenes); see SKILL.md section 3 for why each choice was made.

import json

S = lambda i, d, n, **k: dict({"id": i, "duration": d, "narration": n, "characters": ["PERSON_A"],
                               "objects": [], "effects": [], "transition": "FADE", "camera": "MEDIUM",
                               "emotion": "HAPPY", "caption_style": "highlight"}, **k)
scenes = [
    S(1, 4.2, "A stickman never gets tired, because he has no muscles to ache.",
      action="RUN", background="PARK", camera="WIDE", effects=["SPARKLE"]),
    S(2, 3.0, "Every morning he sprints ten miles.",
      action="SPRINT_FAST", background="HIGHWAY_ROAD", camera="PAN_RIGHT", effects=["SPEED_LINES"],
      emotion="EXCITED", transition="SNAP_CUT"),
    S(3, 4.0, "Then he lifts a heavy crate, and does not even sweat.",
      action="LIFT", background="FITNESS_GYM", camera="PUNCH_IN",
      emotion="EXCITED", transition="SNAP_CUT"),
    S(4, 3.6, "Nothing burns. Nothing cramps. Nothing ever needs rest.",
      action="CELEBRATE", background="PARK", objects=["TROPHY"], effects=["CONFETTI"], camera="WIDE"),
    S(5, 3.8, "But one day, a tall figure called Sleep appeared.",
      action="STAND", background="MOUNTAIN", characters=["PERSON_A", "PERSON_B"], objects=["STAR"],
      camera="WIDE", emotion="SURPRISED"),
    S(6, 3.6, "Sleep whispered, you have been running forever, my friend.",
      action="POINT", background="MOUNTAIN", characters=["PERSON_B", "PERSON_A"], camera="WIDE",
      emotion="NEUTRAL", effects=["SPEECH_BUBBLE"]),
    S(7, 4.6, "So the little stickman sat down, closed his eyes, and thought, \"I am flying!\"",
      action="SIT", background="BEDROOM_RETREAT", effects=["THOUGHT_BUBBLE", "WARM"],
      camera="SLOW_ZOOM_IN", emotion="SLEEP"),
    S(8, 4.0, "Rest is not weakness. Even a stickman needs it.",
      action="MEDITATE_ZEN", background="MOUNTAIN", objects=["HEART"], effects=["GOLD_SPARKLES"],
      camera="SLOW_ZOOM_OUT", emotion="HAPPY"),
]
script = " ".join(s["narration"] for s in scenes)
params = dict(topic="Why Stickmen Never Get Tired v2", script=script, script_mode="use_as_is",
              preplanned_scenes=scenes, duration=30, voice_id="af_heart", voice_speed=1.0,
              format="9:16", resolution="720", style="s1_rsa_whiteboard", music_style="calm",
              music_volume=0.12, sfx_volume=0.5, caption_style="bold_social", caption_position="bottom",
              fps=24, use_hardware_encoding=False, auto_export_srt=True)
json.dump([{"cis_mode": False, "status": "pending", "params": params}], open("job.json", "w"))
