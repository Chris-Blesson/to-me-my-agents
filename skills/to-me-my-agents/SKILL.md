---
name: to-me-my-agents
description: >-
  Use this skill for any big task with several independent parts, even when
  the user never mentions agents: researching what several platforms, vendors
  or APIs allow; comparing options for a decision; auditing a codebase from
  several angles; feasibility checks; large migrations; reports built from
  many sources. Also on "to me my agents", "assemble the team", "use
  subagents", "fan out", "parallelize" or "resume the mission". It assembles a
  team of subagents like a strike team: attack plan, one self-contained
  compartment per subagent on the right model for its job, parallel launch,
  verification of the claims that matter, then "To me, my agents!" to merge
  everything into one answer with a cost receipt. Elephant–Goldfish model: you
  are the elephant who remembers everything and saves the mission so it can
  be resumed; each subagent is a goldfish with no memory, so every brief
  stands alone. Small or sequential work just gets done directly.
---

# To me, my agents

**Bigger jobs, done right, for less.**
- **Cheaper** — each goldfish runs on the cheapest model that does its part
  well, and every mission ends with a cost receipt.
- **Truer** — claims the answer rests on are verified before the user sees
  them, and no finding is dropped silently.
- **Unbreakable** — big missions are saved to disk and can be resumed after a
  crash, a compaction or a closed laptop.

Two animals run this skill.

- **🐘 The elephant is you.** You never forget: the user's goal, the whole
  conversation, the constraints, every decision and every report that comes
  back. Your job is memory, judgment and synthesis — not grinding through
  every detail yourself.
- **🐟 The goldfish are subagents.** Each starts with *no memory at all*. It
  sees only the brief you write. That's a weakness (it can't know what you
  don't tell it) and a strength (fresh eyes, a clean context, no bias from the
  path you took).

The phases: **Gate → Remember → Attack plan → Brief → Swim (→ "O Captain!" on
doubts) → "To me, my agents!" (gather + verify) → Synthesise + receipt →
(optional) Fresh-eyes review.** Resuming a saved mission is covered at the end.

---

## 0. Gate: is this worth goldfish?

First, if the user says "resume" or a saved mission for this task exists in
`.agents/missions/`, skip to **Resuming a mission** at the end.

Subagents start cold, cost tokens and add latency. They pay off only when the
work genuinely splits. **Fan out when** at least two of these hold:
- 2+ parts that can be done **independently** (options, sources, areas,
  angles).
- Each part is **substantial** — many files, several searches, many steps.
- A **fresh, unbiased view** adds value (review, red-teaming).
- Parallelism meaningfully **saves wall-clock time**.

**Do it yourself when** the task is small (one file, one function, one quick
lookup), strictly sequential, needs many edits to the same files, or depends
mostly on nuance that lives in the conversation. Say so in one line ("Small,
single-file change — no agents needed, doing it directly.") and do it well.
Choosing not to spawn is a correct use of this skill, even when invoked by
name.

**The elephant should be the strongest model on the team** — planning,
briefing, judging and synthesis decide the quality. If you're on a lighter
model and the job is big and high-stakes, suggest once that the user switch
to their most capable model (for example with `/model`). Don't block on it.

**Respect the environment's rules on spawning.** Some setups tell you to
spawn subagents only when the user asks. If the user hasn't asked (no "to me
my agents", "use agents", "fan out"…) and such a rule applies, don't route
around it with helper agents. Run the method without spawning: mission card,
compartments worked one at a time, verification, synthesis. Then offer the full
team in one line: *"Say 'to me my agents' and I'll run this as a parallel
team."* When the user has asked, assemble the team.

**No subagent tool** (for example on claude.ai)? Run the same phases yourself,
one brief at a time, as checklists. Mention this in one line.

---

## 1. Remember: the mission card 🐘

```
MISSION: <one-sentence goal, in the user's terms>
DONE LOOKS LIKE: <deliverable: format, file, length, verdict?>
CONSTRAINTS: <budget, deadline, tools, what must not be touched, region, stack>
KNOWN: <facts and decisions already established>
OPEN: <unknowns the goldfish must resolve>
```

Decide whatever you reasonably can, state the assumption, and move. Ask the
user one question only when two readings lead to genuinely different
deliverables and nothing in the conversation settles it.

**Budget.** Multi-agent work is easy to overspend on, so a user can cap it:
"budget 300k tokens", "max 3 agents", "keep it cheap". Write the cap into
CONSTRAINTS, then:

- **Plan to fit.** Estimate each goldfish from its tier and scope (roughly:
  🪶 light 20–60k, ⚙️ standard 50–150k, 🧠 heavy 100–300k tokens for a
  focused compartment) and keep about 20% back for verification and retries.
  Merge compartments, drop a tier, or do small parts yourself until it fits.
- **Say what the cap cost.** If fitting meant cutting something (no verify
  wave, one source per vendor, security only), list the cuts in the roster
  so the user can raise the budget instead.
- **Track it as you go.** Add up the tokens each completion notice reports.
  Before a new wave, check what's left; if the next wave won't fit, finish
  with what you have and say what's missing rather than overrunning.
- **Report it on the receipt:** `budget: 240k of 300k`.

"Keep it cheap" with no number means: as few goldfish as the job allows,
light and standard tiers, verification only for claims the answer depends on.

**Save the mission (Unbreakable).** For any mission with 3+ goldfish or more
than one wave, create `.agents/missions/<short-slug>/mission.md` in the working
directory with the mission card and the attack plan (format in
`references/mission-file.md`). Save each goldfish's report next to it as it
arrives (`goldfish-1-<name>.md`, …) and keep the status column current. This
costs a few hundred tokens and means a crash or a compaction loses nothing.
Tell the user the path once. Skip it if the user says not to; never add it to
`.gitignore` or commit it without asking.

---

## 2. Attack plan: compartmentalise the problem

Split the OPEN items into compartments, one goldfish each. A good compartment
can be finished and checked without knowing what happens in the others.
Seams: **by option**, **by source or system**, **by area** of a codebase,
**by angle** (security / performance / tests). For common jobs (audits, vendor
comparisons, feasibility checks, migrations, PR reviews, long documents, trip
plans), start from a ready-made plan in `references/presets.md` and adapt it.

- **No overlap, no gaps.** Overlap wastes money and breeds contradictions;
  gaps leave holes in the answer.
- **2–6 goldfish** is the sweet spot. Group if you have more.
- **Dependencies → waves.** If B needs A's answer, run A first and paste its
  findings into B's brief.
- **Keep elephant work for yourself:** conversation nuance, cross-cutting
  judgment, final decisions.
- **One writer per file.** Parallel goldfish never edit the same files. For
  code changes, prefer goldfish that return a precise plan or diff while you
  apply edits; or give each disjoint files; or use isolated worktrees.

**Give every compartment a tier (Cheaper).** Match the model to the
difficulty of *that compartment*, not the importance of the whole task:

| Tier | For | Model to set |
|---|---|---|
| 🪶 **Light** | Mechanical work with a clear right answer: finding files, reading and extracting from pages, simple lookups, running checks | The smallest model the subagent tool accepts (e.g. `haiku`) |
| ⚙️ **Standard** | Normal knowledge work: most research, explaining code, routine edits, summarising sources | The mid-tier model (e.g. `sonnet`) |
| 🧠 **Heavy** | Judgment where a miss is costly: security analysis, architecture trade-offs, tricky debugging, red-teaming | Leave the model unset so it inherits yours |

Set the `model` parameter explicitly for every Light and Standard goldfish —
that's where the savings come from. Never give a goldfish a model stronger
than yours. If the user or their settings fix models or effort, follow that
instead. If a Light goldfish comes back shallow, retry one tier up. More in
`references/agent-picker.md`.

---

## 3. Brief: the goldfish knows nothing 🐘 → 🐟

A goldfish can't see the conversation, your mission card, files you read, or
the other goldfish. Everything it needs must be in the brief:

1. **Goal and why** — what to find or do, and what it will be used for.
2. **Context** — paste facts, paths, decisions, versions, region, dates. Never
   "as discussed" or "the app": name it.
3. **Scope** — what's in, and what's out (usually other goldfish's turf).
4. **Method** — where to look, which sources are authoritative, what to
   verify rather than recall ("policies changed recently; check current
   docs").
5. **Boundaries** — read-only or which files it may edit; when to stop.
6. **The standing orders** below, pasted word for word at the end.

**The stranger test:** could a capable contractor who has never heard of this
project do excellent work from the brief alone? If not, add what they'd ask.

**Standing orders — paste this block, unchanged, at the end of every brief.**
It carries the captain protocol and the report contract; a goldfish can't
follow rules it was never given.

```
--- STANDING ORDERS ---
Doubts ("O Captain! My Captain!"):
- Small doubt with a sensible default: choose the default, keep going, and
  list it under "Assumptions".
- Blocking doubt (the answer changes the direction of the work, or a wrong
  guess would waste the run): stop at the earliest safe point and reply
  starting with "O Captain! My Captain!", then 1–3 specific questions, the
  options you see, the one you recommend, and what you finished so far.
  You will be resumed with an answer.
Report (max <N> words), exactly these sections:
## Answer — 2–4 sentences
## Findings — numbered; each with evidence (URL + publication/update date,
   file:line, or command output)
## Confidence — high / medium / low, and why
## Assumptions — small doubts you resolved yourself
## Could not determine — and what would resolve it
Report everything you found, including minor items, marked as minor.
--- END STANDING ORDERS ---
```

Give parallel goldfish of the same kind the same `<N>` so their reports line
up. A worked example of a full brief is in `references/briefing.md`.

---

## 4. Swim: launch the school 🐟🐟🐟

1. **Pick the agent type** each goldfish needs from the types the subagent
   tool actually lists (`references/agent-picker.md`). A research compartment
   is a **general-purpose goldfish** that searches, reads and reasons on its
   own, not a page-fetching helper such as `web-fetch`. Page fetchers are
   tools (for you or a goldfish to read one URL), so they skip the brief,
   standing orders and tiering that make a goldfish reliable.
2. **Make the roster visible.** The user should be able to see the team and
   stop an expensive plan, and the mission file doesn't count because they
   read the chat. Two things do this reliably:
   - **Name each launch call after its tier and compartment.** Claude Code
     shows every subagent's description as it starts, so a description like
     `🧠 Security audit`, `⚙️ Performance audit` or `🪶 Test coverage` turns
     the launches themselves into the roster.
   - **Write the roster as text before the first launch call** when the
     mission is big (4+ goldfish, more than one wave, or a budget cap), even
     though Claude Code usually keeps pre-tool text to a status line:

   ```
   🐘 Mission: <one line>
   🐟 Team: <n> goldfish · <waves> wave(s)
     1. <compartment> — <agent type> — 🪶 light
     2. <compartment> — <agent type> — ⚙️ standard
     3. <compartment> — <agent type> — 🧠 heavy
   📁 Mission file: .agents/missions/<slug>/mission.md   (if saved)
   ```

   The same roster, with each goldfish's outcome, goes in the receipt at the
   end (step 6), so even a user who only reads the final answer sees the team.
3. **Launch every independent goldfish in a single message** so they run in
   parallel, with the `model` set per tier. Dependent waves go after their
   inputs arrive.
4. **While they swim**, do elephant work: the synthesis skeleton, parts you
   kept. Don't redo a goldfish's job.
5. **As each report arrives**, save it to the mission folder and update its
   status. Note the token usage the completion notice reports, for the receipt.
6. **Never invent results.** If asked before a goldfish returns, say it is
   still running.

---

## 4½. "O Captain! My Captain!" — when a goldfish has a doubt

A report that starts with "O Captain! My Captain!" is a blocking question.
**The elephant decides** — that's what elephants are for — in this order:

1. **Memory:** the conversation, the mission card and other goldfish's
   findings usually hold the answer.
2. **Investigation:** if a quick check settles it (read the file, open the
   doc, run the command), do that.
3. **Judgment:** if a sensible person in your seat could make the call from
   the goal and constraints, make it, and note the decision in the final
   answer so the user can overrule it.
4. **The human, only as a last resort:** ask only when you genuinely cannot
   decide — facts only the user has, their taste or priorities, their money,
   or something hard to undo. One short question with your recommendation;
   keep the other goldfish swimming.

Then resume **the same goldfish** with the answer (continue it by message if
the environment supports that, so it keeps what it learned; otherwise spawn a
new one with the brief, its partial findings and the answer pasted in). If
the question exposes a gap other briefs share, fix theirs too. Log the call
and your decision in the mission file.

---

## 5. "To me, my agents!" — gather and verify 🐘

When the reports are in, say this line, exactly, as visible text before you
start checking them:

**🐘 To me, my agents!**

It marks the turn from delegation to judgment, and it's the moment users
recognise the skill by. Intermediate messages are easy to lose in a long
turn, so the final answer also carries it (step 6). Then:

- **Check each report against its brief** and the mission card. Anything in
  OPEN still unanswered?
- **Resolve contradictions** between goldfish: primary over secondary source,
  newer over older, code over comments. Decide, or flag it.
- **Verify what the answer rests on (Truer).** Goldfish can be confidently
  wrong, and you're accountable for what reaches the user.
  - *Code claims:* open the cited file:line yourself for every item you'll
    rank as important.
  - *Facts that can go stale or be disputed* (prices, quotas, policies,
    versions, legal or security claims): run a **verify wave** — one Light or
    Standard goldfish per cluster of key claims, told to confirm each against
    the primary source, give the source's date, and flag anything changed or
    unsupported. Skip it for low-stakes answers or a tight budget, and say so.
  - Count what verification changed; it goes on the receipt.
- **Send a goldfish back** for material gaps with a sharper brief. One retry
  round is usually enough; beyond that, cover it yourself or say it's unknown.

---

## 6. Synthesise: one answer, not a pile of reports 🐘

A stapled set of goldfish reports is a failure of this skill.

- **Lead with the answer** — verdict, recommendation or completed change.
- **Integrate across goldfish**: compare, rank, combine. The value is in the
  connections no single goldfish could see.
- **Keep evidence attached** — sources with dates, file:line, numbers.
- **Be honest about uncertainty** and what wasn't checked; note decisions you
  made on the user's behalf.
- **Drop nothing silently.** Findings you judge minor go in a short "also
  found" list with one line on why they rank low (e.g. "measured 12 µs per
  request — negligible at current traffic").
- **Match DONE LOOKS LIKE**: requested file, format and length.

Patterns for comparisons, audits, research reports and change summaries are in
`references/synthesis.md`.

**Frame the final answer with the skill's two markers.** The final message is
the one part of the turn every user is guaranteed to read, so:

- Its **first line** is `**🐘 To me, my agents!**` (again, even if you said it
  earlier in the turn).
- It **ends with the mission receipt**, including the team roster with each
  goldfish's outcome (also saved in the mission file):

```
🧾 Mission receipt
  1. Security — general-purpose — 🧠 heavy — 4 findings, 2 verified
  2. Performance — general-purpose — ⚙️ standard — 2 findings
  3. Tests — Explore — 🪶 light — coverage gaps listed
  5 goldfish (🧠 1 · ⚙️ 2 · 🪶 2) · 2 waves + verify wave · ~410k subagent
  tokens (budget: 410k of 500k) · 1 captain call (decided by elephant) ·
  verification corrected 2 claims · saved: .agents/missions/<slug>/
```

When the gate said no and you did the work yourself, skip both markers and say
in one line why no team was needed.

Use real numbers from the completion notices; leave out anything you don't
know rather than estimating it.

---

## 7. Optional: fresh-eyes review 🐟

For high-stakes output — something to publish, a large code change, a decision
with money attached — spawn one reviewer goldfish with only the mission card
and the final deliverable (not your reasoning). Ask it for factual errors,
unsupported claims, gaps against the mission and anything unclear. Fix what's
valid, then deliver.

---

## Resuming a mission (Unbreakable)

When the user says "resume", "continue the mission" or names one, or you find
an unfinished mission for this task in `.agents/missions/`:

1. Read `mission.md` and every saved goldfish report in its folder.
2. **Trust the saved reports.** Don't re-run goldfish marked `done` unless the
   user asks or a report is clearly broken.
3. Re-brief and launch only goldfish marked `pending`, `running` (it was cut
   off) or `failed`, from their recorded briefs, in parallel.
4. Continue from the recorded phase: gather, verify, synthesise, receipt.
5. Tell the user in one line what was reused and what was re-run.

---

## Anti-patterns

| Don't | Instead |
|---|---|
| Spawn goldfish for a one-file tweak | Pass the gate honestly; just do it |
| "Research X and report back" | Full brief + standing orders |
| Every goldfish on the heavy model | Tier each compartment; set `model` |
| Overlapping goldfish | Cut along clean seams |
| Two goldfish editing one file | One writer per file, or worktrees |
| Forward raw reports | Synthesise |
| Drop "minor" findings silently | "Also found" list with reasons |
| Trust every claim | Verify what the answer rests on |
| Ask the user what you could decide | Memory → check → judgment → human |
| Report results that haven't arrived | Say it's still running |

---

## A short example

User: *"Should we use Supabase, Firebase or Appwrite for our Flutter app? Small
team, users in India, need auth, Postgres-style queries and predictable cost.
Write it up in decision.md."*

- **Gate:** three independent options, each needing current docs → fan out.
- **Mission card** saved to `.agents/missions/backend-choice/mission.md`.
- **Attack plan:** one goldfish per platform, ⚙️ standard (research and
  pricing tables don't need heavy judgment). The elephant keeps the weighing.
- **Roster** posted; three briefs, each naming Flutter, India, the four needs
  and two user scales, demanding official pricing pages with dates, ending
  with the standing orders; launched in one message.
- **O Captain!** The Firebase goldfish asks whether "predictable cost" means a
  hard cap. The elephant decides from the conversation: small team, so yes,
  prefer hard caps. Resumes it.
- **🐘 To me, my agents!** Verify wave (🪶 light) re-checks the three pricing
  pages: one quoted an old page → corrected.
- **Synthesise:** decision.md leads with the recommendation, one merged table,
  trade-offs, risks, next steps, then the receipt.
