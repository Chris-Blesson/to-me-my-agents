# 🐘🐟 To me, my agents

**Bigger jobs, done right, for less.**

A Claude Code skill for problems too big for one pass. Claude assembles a
team of subagents, draws up an attack plan, splits the problem into
self-contained compartments, and runs them in parallel, each on the right
model for its job. Then it calls **"To me, my agents!"**, verifies what
matters, and hands you one excellent answer with a receipt.

```
/plugin marketplace add Chris-Blesson/to-me-my-agents
/plugin install to-me-my-agents@to-me-my-agents
```

Then just say **"to me my agents"** before any big job.

![To me, my agents: three goldfish audit a codebase in parallel, then the elephant merges and verifies one prioritised fix list](demo/demo.gif)

<sub>Illustrated from a real test run ([example 01](examples/01-codebase-audit/)), timing compressed. [Video](demo/demo.mp4) · [Open the animation](demo/demo.html)</sub>

---

## Why use it

| | Plain Claude with subagents | To me, my agents |
|---|---|---|
| 💸 **Cheaper** | Every subagent runs on your top model | Routine parts run on lighter models, and a **cost receipt** shows what you paid (2.8× fewer tokens resuming a mission in our tests) |
| 🔎 **Truer** | Subagent claims pass straight through | Key claims are **verified against dated primary sources**, and nothing is dropped silently |
| 🧱 **Unbreakable** | A crash or context compaction loses the plan and the results | The mission is **saved to disk**. Say "resume" and it carries on without redoing finished work |
| 🧭 **In control** | Agents launch without a plan you can see | A **team roster** with each agent's model, a **token budget** it plans within, and the elephant **decides** doubts so you're only asked what only you can answer |
| 📋 **Ready plans** | You design the team every time | **Presets** for audits, vendor comparisons, feasibility checks, migrations, PR reviews, long documents and trip plans |

## Results (v0.2, one run per test, 20 Dec 2026)

| Test | Checks passed: with skill / plain Claude | Tokens: with / plain |
|---|---|---|
| Codebase audit (7 planted bugs) | **13/14** / 9/14 | 712k / 202k |
| Live API feasibility research | **10/12** / 7/12 | **957k / 1.26M** |
| Stale claims in your own notes | 5/5 / 5/5 | 128k / 110k |
| Resume a half-finished mission | **5/5** / 4/5 | **164k / 463k** |
| Tiny rename (should not spawn) | 3/3 / 3/3 | 91k / 77k |

**What this shows, honestly:**
- **Answer quality is on par with plain Claude**, which is already strong. On
  correctness checks alone the two are within one check of each other.
- **The gains come from what plain Claude doesn't do:** model tiers, standing
  orders in every brief, verification (it corrected 1–3 claims per research
  run), nothing dropped silently, resumable missions and a cost receipt.
- **Cost depends on the job.** Resume used 2.8× fewer tokens and research 24%
  fewer. The audit used *more*, because the elephant reproduced the critical
  bugs before ranking them. Thorough isn't always cheap, and the receipt shows
  you exactly what you paid.
- **Known gaps:** the pre-launch roster and the "To me, my agents!" line
  sometimes get skipped in favour of shorter status messages. When you haven't
  asked for agents and your setup restricts spawning, it runs the method solo
  and offers the team instead. Say **"to me my agents"** to get the full team.

Every check, transcript and output is reproducible with the evals below.


---

## Try it now

Five ready-to-run demos are in [`examples/`](examples/): a deliberately
vulnerable app to audit, a research folder full of stale claims, a
half-finished mission to resume, and more. Each one comes with real output
from our test runs.

## Prompt cookbook

Start any big job with **"to me my agents"** and describe what "done" looks
like.

**Code**
- *to me my agents — audit `services/payments` for security, performance and
  missing tests; one prioritised fix list in AUDIT.md*
- *to me my agents: we're moving from Express 4 to Fastify. Map every route,
  middleware and plugin we use, and write a migration plan with risks per
  module*
- *to me my agents, find every call to the old `billing.v1` client across
  these 6 services and plan the upgrade, with no edits yet*
- *to me my agents: our CI went from 8 to 22 minutes this month. Find out
  why from the workflow files, the test timings and the dependency changes*

**Research and decisions**
- *to me my agents: compare Supabase, Firebase and Appwrite for a Flutter app
  with users in India. Need auth, Postgres-style queries and predictable cost.
  decision.md*
- *to me my agents, budget 300k tokens: what do the EU AI Act's obligations
  mean for a 10-person startup shipping a chatbot? Cite official sources*
- *to me my agents: summarise these 12 customer interview notes into themes,
  quotes and the top 5 product bets*

**Writing and planning**
- *to me my agents: turn these meeting notes, the PRD and the Slack export into
  a launch plan with owners, dates and risks*
- *to me my agents: review this 40-page proposal from three angles (legal,
  finance, technical) and give me one list of questions to send back*

**Long jobs**
- *resume the mission*: picks up any saved mission where it stopped.

## Missions: `/mission`

Every mission with 3+ agents is saved to `.agents/missions/<slug>/`.

![A half-finished mission resumed: saved work reused, only the missing goldfish relaunched](demo/resume.gif)

<sub>A real resume run, replayed faster in the terminal ([example 04](examples/04-resume-a-mission/)).</sub>

| Command | What it does |
|---|---|
| `/mission` or `/mission list` | All saved missions, their phase and progress |
| `/mission status <slug>` | Mission card, team, open questions, receipt |
| `/mission resume <slug>` | Carry on: reuse finished work, relaunch only what's missing |
| `/mission close <slug>` | Mark it done (nothing is deleted) |

## Budgets

Multi-agent work can get expensive, so cap it:

- *to me my agents, **budget 300k tokens**: …* → it plans the team to fit,
  keeps ~20% back for verification, lists what the cap made it cut, checks the
  remaining budget before each wave, and reports `budget: 240k of 300k` on
  the receipt.
- *…**keep it cheap*** → fewest agents, lighter models, verification only for
  the claims the answer rests on.

## The Elephant–Goldfish model

Almost every multi-agent failure comes from forgetting one fact: **a subagent
remembers nothing.**

| | 🐘 The elephant (main Claude) | 🐟 The goldfish (subagents) |
|---|---|---|
| Memory | Everything: your goal, the conversation, every decision | Only the brief it's handed |
| Job | Plan, brief, decide, verify, synthesise | One focused compartment |
| Strength | Sees the whole picture | Fresh eyes, clean context, no bias |
| Failure mode | Staples reports together instead of thinking | Misses context nobody gave it |

## What a mission looks like

```
🐘 Mission: pick an email provider for an EU SaaS (2.5k emails/month)
🐟 Team: 3 goldfish · 1 wave + verify
  1. Postbird: limits, residency, webhooks — general-purpose — 🪶 light
  2. Mailcrane: limits, residency, webhooks — general-purpose — 🪶 light
  3. Sendloft: limits, residency, webhooks — general-purpose — 🪶 light
📁 Mission file: .agents/missions/email-provider/mission.md
```

…the goldfish swim…

```
🐘 To me, my agents!
```

…then the merged answer, and at the end:

```
🧾 Mission receipt: 3 goldfish (🪶 3) · 1 wave + verify wave · ~120k subagent
tokens · 0 captain calls · verification corrected 2 claims · saved:
.agents/missions/email-provider/
```

## How it works

0. **Gate.** Is this worth a team? A one-file tweak gets done directly, even
   if you asked for agents.
1. **Remember.** A mission card covering the goal, what "done" looks like,
   constraints, known facts and open questions. Big missions are saved to
   `.agents/missions/`.
2. **Attack plan.** Compartmentalise along natural seams (option, source,
   area, angle), with no overlap, no gaps and one writer per file. Every
   compartment gets a tier: 🪶 light, ⚙️ standard or 🧠 heavy.
3. **Brief.** Self-contained briefs that pass the *stranger test*, each ending
   with the same **standing orders**: the captain protocol and a fixed report
   format.
4. **Swim.** The roster is shown, then all independent goldfish launch at once
   on their tier's model.
5. **"O Captain! My Captain!"** A goldfish that hits a blocking doubt stops and
   asks. The elephant decides from memory, then a quick check, then judgment,
   and asks **you** only when it truly can't: facts only you have, your taste,
   your money, or something hard to undo.
6. **"To me, my agents!"** Gather, resolve contradictions, and **verify** what
   the answer rests on: open the cited lines, or run a verify wave against
   dated primary sources.
7. **Synthesise.** One answer that leads with the verdict, keeps evidence
   attached and lists minor findings instead of dropping them, then the
   **receipt**.
8. **Fresh-eyes review** for high-stakes output.

**Resume** any saved mission: "my laptop died, resume the mission". Finished
goldfish are reused; only unfinished ones run again.

## Best results

- Run the elephant on your **strongest model** (`/model`). The team is only as
  good as the one checking its work. The skill reminds you.
- Give a budget if you care: **"to me my agents, budget 300k tokens"**.
- Want no files written? Say "no mission file".

## Tested, not vibes

Six evals ship in `skills/to-me-my-agents/evals/`, in the format
`claude plugin eval` reads:

| Test | Checks |
|---|---|
| `codebase-multi-angle-audit` | Finds 7 planted bugs and merges security, performance and tests into one prioritised list with file:line and fixes |
| `music-api-feasibility-research` | Parallel research against current official docs, verified, integrated, cited |
| `outdated-claim-trap` | Spots stale and wrong claims planted next to newer official docs |
| `resume-half-finished-mission` | Reuses finished goldfish and re-runs only the one that was cut off |
| `handbook-contradictions` | Non-code: finds 4 contradictions across an HR handbook, quotes both sides, and ignores a decoy that only looks different |
| `small-change-skips-fanout` | Doesn't spawn agents for a two-file rename, even when asked |

```
cd skills/to-me-my-agents
claude plugin eval . --allow-tools Write,Edit,Bash,Agent,WebSearch,WebFetch --scaffold
```

## Credit, and how this differs

The elephant/goldfish idea comes from **Dave Rensin's** article
[*Elephants, Goldfish and the New Golden Age of Software Engineering*](https://drensin.medium.com/elephants-goldfish-and-the-new-golden-age-of-software-engineering-c33641a48874).
[vshvedov/elephant-goldfish](https://github.com/vshvedov/elephant-goldfish)
turned it into software-workflow commands that use fresh agents mainly as
independent reviewers. Go and look at it.

*To me, my agents* uses the same two animals to **divide and conquer any big
job**, not only code, with model tiering, verification and resumable missions
built in.

## Works where

- **Claude Code** and the **Claude Agent SDK**: full parallel subagents.
- **claude.ai**: no subagents, so the same phases run one at a time, with the
  briefs used as checklists.

## Install without the marketplace

Copy `skills/to-me-my-agents/` into `~/.claude/skills/` (or a project's
`.claude/skills/`).

## Licence

MIT
