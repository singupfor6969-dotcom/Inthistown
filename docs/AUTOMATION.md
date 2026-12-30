# Running a page on autopilot

One post a day, made by your agent, rendered for free on GitHub, posted through Zapier.

```
agent writes story > voices > film.py > commit > GitHub renders > public mp4 link > Zapier > Instagram
```

## 1. The agent's daily job (paste this as its schedule)

> Open the Inthistown repo and follow AGENTS.md. Pick an unused rule from hooks-and-loops.md, write a story, score it, and only build at 8 of 10 or better.
> Voice first, then DIRECTION.md, then film.py. Look at the contact sheet twice and fix the three cheapest-looking things each time.
> Commit, start the `render` workflow for the film, wait for it, open three frames of the mp4. Tick off the rule. Then hand the link and the post caption to the posting step.

## 2. Render on GitHub (free for public repos)

Website: Actions > render > Run workflow > type the film's folder name. Or by code:

```
gh api -X POST repos/OWNER/REPO/actions/workflows/render.yml/dispatches -f ref=main -F 'inputs[film]=ep02-slug' -F 'inputs[quality]=final'
```

16 machines share the frames, then one adds sound and joins them. The mp4 lands on a public address that never changes for that film:

`https://github.com/OWNER/REPO/releases/download/renders/ep02-slug.mp4`

A private repo works too, but uses your free Actions minutes, and Instagram cannot fetch the link.

## 3. Post with Zapier

Zap: trigger *Webhooks: catch hook* (the agent sends `video_url` and `caption`), action *Instagram for Business: Publish Video*.
The Instagram account must be a Business or Creator account linked to a Facebook page. Keep the first week on "ask me before posting".
This last step has not been run from this repo yet: send one test post by hand first.

## 4. Caption for the post

One dry sentence in Tobi's voice, then at most three hashtags. No "wait for it", no "follow for more".
*"One mew. That's all it took. 🐈 #inthistown #animation #cartoon"*

## 5. After ten films

Look at average watch time against length. Over 100% means the loop works. Keep the hook type of the top two, drop the worst, change one thing at a time.
Label the account honestly: made with code and synthetic voices. Instagram asks for the AI label when realistic audio is generated.
