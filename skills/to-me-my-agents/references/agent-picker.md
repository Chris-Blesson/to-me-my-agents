# Picking the right goldfish

Agent types differ between environments. Always check which types the subagent
tool actually offers (its description lists them, along with any custom agents
the user defined in `.claude/agents/`). Then match the job to the type.

| Job | Best type (Claude Code names) | Notes |
|---|---|---|
| Find where something lives across a codebase; sweep many files | `Explore` (read-only) | Tell it the breadth: "medium" or "very thorough". It locates; it doesn't audit deeply. |
| Design an implementation plan or architecture | `Plan` | Give it constraints and the files that matter. |
| Multi-step research, analysis, auditing, writing, editing | `general-purpose` | The default workhorse. Has all tools. |
| Research a topic on the web (one compartment) | `general-purpose` | It can search, fetch pages and reason. Give it the standing orders and a tier like any goldfish. |
| Read one specific URL | `web-fetch` (where listed) | A tool, not a goldfish: use it yourself for a quick page read. Never use it as a research compartment. |
| A domain the user built an agent for | The user's custom agent | Prefer it; it carries the user's own setup. |
| Parallel code edits that might collide | Any editing type with worktree isolation (where offered) | Each goldfish gets its own copy of the repo. |

## Forks are not goldfish

Some environments offer a `fork` that inherits your full conversation. Use it
when the task depends heavily on conversation nuance and freshness doesn't
matter. It is an elephant clone, not a goldfish: it brings your biases with it,
so don't use a fork for fresh-eyes review.

## Model and effort

The elephant runs on the strongest model in the team. Each goldfish gets the
cheapest model that can do its compartment *well*. This is how you get a
better answer for less money: the heavy model goes where the thinking is.

Look up the model names the subagent tool accepts (for example a `model`
parameter that takes aliases such as `haiku`, `sonnet`, `opus`). Sort them by
capability into three tiers. Light gets the smallest model, Standard the
mid-tier one, and Heavy leaves `model` unset so it inherits the elephant's:

| Tier | Give it | Examples |
|---|---|---|
| **Light** | Mechanical work with a clear right answer | Find every call to `oldApi()`; list files over 500 lines; pull prices from 5 pages into a table; run the tests and report failures |
| **Standard** | Normal knowledge work | Research one vendor's pricing and limits; explain how a module works; write a migration for one directory; summarise 10 sources |
| **Heavy** | Hard judgment, where a miss is costly | Security review of an auth flow; choose an architecture; debug a race condition; red-team a decision |

Rules of thumb:
- Decide per compartment. A security audit fan-out might be one heavy
  goldfish (auth and injection) and two standard ones (dependencies, config).
- Never give a goldfish a stronger model than the elephant's.
- If you're unsure between two tiers, pick the higher one for judgment work and
  the lower one for searching and gathering.
- If a light goldfish's report comes back shallow or wrong, the retry goes one
  tier up.
- When a goldfish uses the same model as you, you can usually leave the model
  unset and let it inherit yours.
- The user's settings win. If they or their configuration have fixed models,
  effort or a budget, follow that and skip this table.

Effort (where the tool offers it) works the same way: leave the default for
most goldfish, raise it only for a heavy compartment that clearly needs deep
reasoning.

## Talking to a goldfish again

If the environment lets you message a finished agent (for example a
`SendMessage` tool), use it for follow-ups on the same topic: the goldfish keeps
what it learned, which is cheaper than starting a new one. Otherwise spawn a new
goldfish with the gap spelled out and the previous findings pasted in.
