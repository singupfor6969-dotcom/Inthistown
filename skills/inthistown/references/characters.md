# The cast

All original to this repo. Pictures: `cast/cast.jpg`. Code: `engine/cast.py`. Voices: `cast/voices.json` + `cast/voices/*.wav`.

| | TOBI | BISCUIT | NELLA | BARON BRASK | THE COLLECTORS |
|---|---|---|---|---|---|
| Role | the hero | the reason | the friend who sees it coming | the giant who never learns | a thousand small tax men |
| Shape | hoodie block with a cat on top | loaf with ears | beanie, goggles, two plaits | barrel, top hat, pipe moustache | bowler hat and briefcase |
| Colours | yellow knit, indigo trousers, ink-blue hair | cream with an orange patch | coral, teal, cream | oxblood, brass, iron blue | plum, black, red tie |
| Eyes | amber, lids at .46 | green slits, normally shut | huge, teal | orange rings, angry brows | two white dots |
| Moves | strolls, hands in pocket, one step per beat | breathes, one ear twitches | freezes, then vanishes behind things | leans, stamps, points | hop in time, fall over |
| Habit | looks up at the cat before answering | opens one eye first | says "Oh, no." | shouts, later whispers "Sorry!" | "Um, sir?" |
| Never | runs, shouts, smiles with teeth | hurries | is wrong | wins, gets hurt | fight |

**Tobi** is not a fighter and not lazy: he has simply seen it all before. His power is that nothing is his problem.
**Biscuit** is the strongest thing in town. Nobody explains why. Use her about one film in three, or it gets old.
**Nella** builds things that nearly work. She is the viewer's voice.
**Brask** runs on coal and self-importance. When he loses he is polite for four seconds.

Neighbours: `cast.neighbour(seed)` gives a different villager for every number.

## A new villain

Pick a job (postmaster, judge, weather inspector, landlord of the sea). Make him one shape and one material. Give him one
loud habit and one hidden soft spot. Build him from `Toy` like `baron()` does. Then in `cast/voices.json` add an entry with
`design` (age, pitch, texture, mood, accent), `ref` (15 words he would say) and, for deep voices, `max_hz`. `town.py voice` invents the voice once and keeps it.
