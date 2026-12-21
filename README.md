# claude-skills

Claude Code skills I have built, mostly for AI video and short-form content workflows.

| Skill | Description | Category |
|---|---|---|
| [deepwork](deepwork/) | Plan, grill, approval gate, TDD, code review, verify and log for any non-trivial build task. | Dev workflow |
| [fight-scene-craft](fight-scene-craft/) | Design, shot-list and cut a fight or action sequence for AI-generated shorts, using grammar from a frame-by-frame study of a real fight scene. | Video |
| [music-synced-ai-short](music-synced-ai-short/) | Plan and produce a short AI film cut to a music track, with consistent characters, via Google Flow. | Video |
| [nonverbal-slapstick-shorts](nonverbal-slapstick-shorts/) | Write, review or render readable no-dialogue 2D slapstick cartoon Shorts, with rules measured from about 40 top Shorts. | Video |
| [stickman-studio-video](stickman-studio-video/) | Generate and review videos with the Stickman Studio repo headless: run command and env vars, how to write preplanned scenes so props, poses, bubbles and cameras match the narration, engine quirks, and frame-by-frame review. | Video |

## Install

```bash
git clone https://github.com/ahmadparizaad/claude-skills.git
cp -r claude-skills/<skill> ~/.claude/skills/
# or symlink instead of copying:
ln -s "$PWD/claude-skills/<skill>" ~/.claude/skills/<skill>
```

New skills are added as I learn them.

## License

MIT
