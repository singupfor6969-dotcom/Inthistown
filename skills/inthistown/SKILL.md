---
name: inthistown
description: Makes "In this town..." vertical cartoon shorts (15 to 60 s) entirely from code - toy-block 3D characters, knitted textures, cinematic light, acted voices, music that drops on the hit, and an ending that loops into the first line. Use when asked for an In This Town video, a new episode, a hook, a story or a character for this page.
---

# In This Town

One calm boy with a sleeping cat on his head. One town rule. One giant who breaks it. That is the show.

**Everything is code.** Blender (as the Python module `bpy`) draws it, numpy makes the sound effects, open voice models speak.
**Music is one fixed track**, `assets/background.mp3`: the engine plays it in every film from 0:00 and ignores synth music. `M.gate()` still cuts it for the silence. Effects stay synthesised.
Never use an AI video or image generator, stock footage, or somebody else's characters.

## The order. Do not skip a step.

1. **Read** `references/hooks-and-loops.md`, then look at the last few folders in `films/` so you never repeat a rule or a gag.
2. **Story.** `python town.py new ep02-your-slug`, fill in `STORY.md`. If a person is there, show them the whole story
   (every line, every shot, hook, twist, loop) and wait for a yes. If you run on a schedule, score it with the
   checklist in that file and only go on at 8 of 10 or better.
3. **Voice first.** Put the lines in `script.json`, run `python town.py voice <film>`. The picture is timed to the voice, never the other way round.
4. **Direct.** Follow `../director/SKILL.md`: fill in `DIRECTION.md`, one row per shot, cuts on the beat grid.
5. **Build** `film.py` with `references/engine-api.md`. `films/ep01-never-wake-the-cat/film.py` is the level to hit.
6. **Look.** `python town.py check <film>` and `python town.py sheet <film> --per 4`. Open the sheet. Fix. At least two rounds.
7. **Render.** On GitHub (free, about 10 to 20 minutes): Actions > render, or see `docs/AUTOMATION.md`. Or here: `python town.py render <film>`.
8. **Watch** three frames of the finished mp4, check its length and that it has sound, then hand it over with a caption from `docs/AUTOMATION.md`.

## What makes it this show (the short version)

| | |
|---|---|
| First frame | Hero, threat and the caption "In this town," all on screen at 0.00 s. Something already moving. |
| Hero | Hands in pockets, half-shut eyes, never raises his voice, never runs, never explains |
| Contrast | Huge and loud against small and calm. The smallest action gets the biggest result |
| Cutting | A cut every 1.2 to 2.2 s. Never the same shot size twice in a row |
| Sound | Sneaky music, then **total silence** before the punchline, then everything on one frame |
| The hit | 2 to 12 frames of ink drawing, then wide shot, then a tiny aftermath |
| Captions | Old-book serif. Few words. The key word is big and gold. Shouts in capitals, whispers in italics |
| Last line | Half a sentence that the first line finishes: "And that's why..." > "In this town..." |

## Never

- The hero winning by fighting. He wins by not bothering.
- A lesson, a moral, a "follow for more".
- Blood, guns aimed at people, real people, real brands, politics, religion.
- Characters, names, props or shots copied from another page. Use the cast in `references/characters.md`.
- Handing over a film whose sheet you have not looked at.
