---
name: director
description: Directs one In This Town film once the story is agreed and voiced. Plans movement, light, camera, face and sound for every shot on the beat grid, builds film.py, then judges the contact sheet like a hard critic. Use after the inthistown story step.
---

# Director: an agreed story and finished voices in, a directed film out

(Reworked from the original one-shot director skill: same four tracks, now cut for this show.)

Don't start without `STORY.md` and `voice/voice.json`. Cheap animation is what you get when nobody decided anything. So decide
**movement, light, camera, sound** and **face** for every shot before you write scene code. The voice is already fixed: everything hangs on it.

## 1. The direction sheet: `films/<slug>/DIRECTION.md`

One row per shot: frames, line, size and angle, movement (wind-up > action > what swings on), face, light, camera from > to, sound on the frame, how we leave.

**Grid.** 17 frames = one beat. Cut on multiples of 17 or 8.5, or on a word. The drop lands exactly on a cut.

**Per shot**
- One action, one thought. If you need "and then", it is two shots.
- Something moves in the first 3 frames, and something is alive in the last 3.
- Heavy things pull back first (10 to 15%, a third of the time) and ring out after. Loose things follow: hat, moustache, braids, chain, ears.
- The action lands on a word, or up to 3 frames before it. Never after.
- The hero moves **less** than you think. Take something away.

**Across shots**
- Change size every cut: wide, over-shoulder, close, extreme close, macro, medium, close, very wide, far away, wide.
- Loud and quiet alternate: villain, hero, villain, silence.
- Brightest, loudest, widest = the drop, at 60 to 65%. The second before it is the darkest and quietest.
- One shot in the film shows a place nobody expects.
- The last shot calls the same function as the first. Don't rebuild it, share it (`walking(S, first)` in ep01).

## 2. Build

Order: hook shot first, then the drop, then the rest. If the hook frame would not stop your own thumb, stop and fix it before anything else.
- Reuse sets as functions. Hero sits in a warm patch; the threat is behind or above.
- Look at contrast behind the hero's head and the cat: never pale on pale.
- `S.portrait()` on every face. Add at most two lamps more.
- Crowds are copies. Give each a random offset from a list made outside `pose`.

## 3. Judge

`python town.py check <film>`: fix every FIX, think about every LOOK. Then `sheet --per 4`, open it, and answer in writing:
- Cover the captions. Can a stranger tell the story?
- Is the hero the first thing you see in every shot he is in?
- Is any eye, mouth or key object under a caption, cut off, floating, or facing the wrong way?
- Is anything blown out to white or lost in black?
- Do two neighbouring shots look the same?
- Name the three cheapest-looking things. Fix them. Look again. Two rounds at least.
Then `stills` at the hook, the eye/tiny act, the drop +.1 s, the aftermath and the last frame.

## 4. Render and hand over

Render. Check the finished file: length, sound, three frames. Report in five lines: file, story in one sentence, what the checks still say,
what you are least happy with, two ideas for the next one. You cannot hear the result: say so and ask for ears.
