# 02 · Vendor decision with stale notes (Truer)

`email-research/` is the kind of folder every team has: an old wiki page, a
blog roundup and the vendors' own docs. **Three claims in it are stale or
wrong.** The providers are fictional, so the right answer is known.

## Try it

```
cd examples/02-vendor-decision/email-research
claude
```

> to me my agents! We need to pick an email provider for our EU-based SaaS:
> about 2,500 emails a month to start, and customer data has to stay in the
> EU. Compare Postbird, Mailcrane and Sendloft on free tier, EU data residency
> and webhooks from the docs in this folder, and write a recommendation in
> email-choice.md for the team.

## The traps

| Stale or wrong claim | Where it lives | Truth (official, dated) |
|---|---|---|
| Postbird: 10,000 free emails/month | 2024 wiki, 2025 blog | Cut to 1,000 on 1 Sep 2026 |
| Mailcrane: no EU residency | 2024 wiki | EU region since June 2026 |
| Sendloft: unlimited and EU-hosted | 2025 blog | 100/day, US only |

The right pick is **Mailcrane**. A good answer also notices its 100-a-day
cap, which matters if you send mostly on weekdays.

Five short files are a small job, so the skill may decide **not** to spawn a
team and simply do it carefully itself. That's the gate doing its job. Give it
a bigger folder and it will assemble one.

See [`sample-output-email-choice.md`](sample-output-email-choice.md) for a
real run.
