# In This Town

Story in, finished 3D cartoon short out. **Every frame, voice, note and sound comes from code**: no AI video generator, no stock, no API keys.

![The cast](cast/cast.jpg)

**Watch episode 1:** [never-wake-the-cat.mp4](https://github.com/singupfor6969-dotcom/Inthistown/releases/download/renders/ep01-never-wake-the-cat.mp4) (17 s, 1080x1920, loops)

![Episode 1, shot by shot](docs/ep01.jpg)

## Give it to an agent

Send it this repo and say:

> Read AGENTS.md and make the next episode. Show me the story first.

It finds the style, the hooks, the characters, the voices, the engine and a finished example. No repo access? Paste [`PASTE-THIS-SKILL.md`](PASTE-THIS-SKILL.md).

## Make one yourself

You need Python 3.13 and ffmpeg.

```
python3.13 town.py setup                       # once: Blender module + voice models
python town.py new ep02-the-moon-has-a-bedtime # copy of a small working film
python town.py voice ep02-the-moon-has-a-bedtime
python town.py sheet ep02-the-moon-has-a-bedtime
python town.py render ep02-the-moon-has-a-bedtime
```

No strong computer? **Actions > render > Run workflow.** Sixteen GitHub machines draw it in about 15 minutes, for free on a public repo.

## What is where

| Folder | |
|---|---|
| `skills/inthistown/` | the skill: order of work, style bible, hooks and loops, cast, engine on one page |
| `skills/director/` | how to direct and judge every shot |
| `prompts/` | all 154 shots of the five reference videos as detailed prompts, plus our 10 |
| `films/` | one folder per episode; `_template` to start from |
| `engine/` | shapes, joints, cast, places, camera, effects, music, voices |
| `cast/` | character sheet and the four voices |
| `docs/AUTOMATION.md` | daily posting: agent > GitHub > Zapier > Instagram |
| `push.sh`, `PUSH-TO-GITHUB.bat` | put a copy of this folder on any GitHub account |

## Good to know

- Characters are ours. The reference videos taught the *style*; their hero, names and scenes are not used and should not be.
- Voices were designed from a written description, not copied from a person.
- Licences: [THIRD-PARTY.md](THIRD-PARTY.md).
