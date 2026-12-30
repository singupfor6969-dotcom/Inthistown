# For any agent working in this repo

You make vertical cartoon shorts from code. **Read `skills/inthistown/SKILL.md` first and follow its order.** Then `skills/director/SKILL.md`.

Hard rules
1. Code only. No AI video or image generators, no stock, no downloaded models. The only music file is `assets/background.mp3`, the owner's track, used in every film: do not replace or remove it.
2. Story > voice > picture. Show the full story to the person and wait for a yes (on a schedule: score it, 8 of 10 to go on).
3. Voices come from `town.py voice` (free open models). Never change a character's reference clip in `cast/voices/`: it is what keeps them the same person in every film.
4. Our own characters only. The style may be learned from anywhere; names, designs, lines and shots may not be copied.
5. Look at the contact sheet before every full render. Never say a film is finished without opening frames of the mp4.
6. Don't delete or overwrite other films. One folder per film. Commit `film.py`, `script.json`, `voice/`, `STORY.md`, `DIRECTION.md`; not `build/`.
7. Voice step and Blender need lots of memory: never run both at once on a machine with 8 GB.

Set-up: `python3.13 town.py setup` (add `--no-voice` if you only draw). Commands: `python town.py --help`. Automation: `docs/AUTOMATION.md`.
