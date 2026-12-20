---
description: List, inspect, resume or close saved "To me, my agents" missions
argument-hint: "[list | status <slug> | resume <slug> | close <slug>]"
---

You manage the missions that the to-me-my-agents skill saves under
`.agents/missions/<slug>/mission.md` in the current working directory.

Arguments: `$ARGUMENTS`

Work out the action from the arguments. With no arguments, act as `list`.
A slug may be partial; match it against the folder names, and if it matches
more than one, show the matches and stop.

- **list**: for each folder in `.agents/missions/`, read its `mission.md` and
  show one line per mission, newest first by the file's modified time:
  `<slug> · <phase> · <done>/<total> goldfish done · <mission line>`.
  If there are none, say so and give one example prompt that starts a mission,
  such as `to me my agents: compare three email providers for our EU app`.
- **status <slug>**: show the mission card, the team table with each
  goldfish's status, open captain calls, decisions so far and, if present,
  the receipt. Keep it short; don't print saved reports in full.
- **resume <slug>**: load the to-me-my-agents skill and follow its
  "Resuming a mission" section for this mission: reuse every saved report,
  relaunch only goldfish that are not done, then gather, verify and
  synthesise as usual.
- **close <slug>**: mark the mission's phase as `closed` in `mission.md`
  and add today's date. Don't delete anything; tell the user they can delete
  the folder themselves if they no longer need it.

Never commit mission files or add them to `.gitignore` unless the user asks.
