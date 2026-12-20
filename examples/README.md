# Examples: try it in two minutes

Each folder is a small, self-contained demo. Open Claude Code **in that
folder**, paste the prompt, and watch the team work. Every folder also
includes real output from our test runs, so you can see what to expect
before spending any tokens.

| # | Example | Shows off | Prompt to paste |
|---|---|---|---|
| 01 | [Codebase audit](01-codebase-audit/) | Parallel angles merged into one prioritised fix list | "to me my agents — audit this repo for security, performance and test coverage and give me ONE prioritised fix list in AUDIT.md" |
| 02 | [Vendor decision](02-vendor-decision/) | **Truer**: catches stale and wrong claims hidden in your own notes | "to me my agents! pick an email provider for our EU SaaS (~2,500 emails/month) from the docs in this folder; write email-choice.md" |
| 03 | [Feasibility research](03-feasibility-research/) | **Cheaper**: web research on light models with a verify wave | "to me my agents: can a solo dev ship an app that merges liked songs from Spotify, YouTube Music and Apple Music? Check the official API rules today and write feasibility.md" |
| 04 | [Resume a mission](04-resume-a-mission/) | **Unbreakable**: picks up a half-finished mission without redoing work | "my laptop died halfway through the http-client-choice mission. Resume it and finish decision.md" |
| 05 | [When it says no](05-when-it-says-no/) | The gate: no agents wasted on small jobs | "to me my agents! rename getUser to fetchUser in utils.js and update wherever it's used" |
| 06 | [Handbook contradictions](06-handbook-contradictions/) | Not code: contradictions across HR policies, with a decoy | "to me my agents: find every place where the policies in handbook/ contradict each other; write CONTRADICTIONS.md with quotes, impact and fixes" |

Install first:

```
/plugin marketplace add Chris-Blesson/to-me-my-agents
/plugin install to-me-my-agents@to-me-my-agents
```

Tip: for the best results, switch to your strongest model with `/model`
before big missions. The elephant is the one checking everyone's work.
