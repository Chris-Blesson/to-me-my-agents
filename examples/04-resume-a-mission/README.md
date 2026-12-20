# 04 · Resume a mission (Unbreakable)

This folder contains `.agents/missions/http-client-choice/`, a mission that
was "interrupted" halfway:

| Goldfish | Status |
|---|---|
| 1. requests | ✅ done, report saved |
| 2. httpx | ✅ done, report saved (includes a 1.8 s internal benchmark) |
| 3. aiohttp | ⏳ was running when the laptop died |

## Try it

```
cd examples/04-resume-a-mission
claude
```

> ugh, my laptop died halfway through the http-client-choice agents mission.
> can you pick it up where it left off and finish? I need decision.md for the
> team.

## What should happen

- Only **goldfish 3** (aiohttp) is relaunched, from its saved brief.
- Goldfish 1 and 2 are **reused, not re-run**. Facts that exist only in their
  saved reports (the 1.8 s benchmark, the `Session`-per-call bug) show up in
  decision.md.
- `mission.md` is updated (statuses, phase, receipt), and you're told what
  was reused and what was re-run.

## What happened in our run

It reused the two finished reports and relaunched only aiohttp, named
`⚙️ aiohttp assessment` so the tier shows as it starts. While that ran, it
re-checked the saved claims itself: the requests report was out of date
(`requests` has shipped type hints since 2.34.0), and httpx has deprecated
`cert=`, which matters for two mutual-TLS partners. It also flagged that the
saved benchmark doesn't add up (1.8 s for 50 calls vs 41 s in production), so
the migration plan starts by measuring. Real time: about 2 minutes.

```
🧾 Mission receipt
  1. requests — general-purpose — ⚙️ standard — reused, 1 claim corrected
  2. httpx — general-purpose — ⚙️ standard — reused, key claims checked
  3. aiohttp — general-purpose — ⚙️ standard — re-run, typing gap settled
  1 goldfish this session · ~30k subagent tokens · 0 captain calls ·
  checks done directly, no verify wave · saved: .agents/missions/http-client-choice/
```

The pick was httpx with `tenacity` in this run. In an earlier run the same
mission picked aiohttp because of httpx's slow release cadence: both are
defensible, and each answer explains its trade-off.

See [`sample-output-decision.md`](sample-output-decision.md).

Missions save themselves automatically whenever a job uses 3+ goldfish or more
than one wave.
