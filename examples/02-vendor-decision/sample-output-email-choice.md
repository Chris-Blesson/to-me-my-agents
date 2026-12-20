# Email provider recommendation

_20 December 2026. Based only on the documents in this folder; vendor sites were not re-checked._

## Recommendation

**Use Mailcrane, on its free plan, with the account created in the EU region (Dublin).** It is the only one of the three that covers 2,500 emails a month for free and keeps all data in the EU.

**The catch is a limit of 100 emails per day.** 2,500 a month averages about 83 a day if spread evenly, but about 114 a day if we only send on weekdays. If we expect to exceed 100 on any day, **use Postbird Starter instead**: $20/month for 50,000 emails, also with EU residency.

## Comparison

| | Mailcrane | Postbird | Sendloft |
|---|---|---|---|
| **Free tier** | 3,000/month, max 100/day | 1,000/month, 1 sending domain | 100/day |
| **Covers 2,500/month free?** | Yes, if no day exceeds 100 | No; needs Starter at $20/month | Yes, if no day exceeds 100 |
| **EU data residency** | Yes (Dublin), all plans, including message logs | Yes (Frankfurt), all plans | **No**, US only (Virginia) |
| **Webhook events** | Delivery, open, bounce, complaint; signed | Delivery, bounce, complaint; signing not mentioned | Supported; events not listed |
| **Webhook retries** | 24 hours, with backoff | 72 hours | 24 hours |
| **Official source updated** | 15 Nov 2026 | 1 Oct 2026 | 2 Mar 2025 |

- **Sendloft is ruled out** by the EU requirement.
- **Postbird is the fallback.** Its 72-hour retries are better if our webhook endpoint could be down for more than a day.

## Why this differs from what we had

Where sources disagree, this document follows the vendors' own docs.

| Earlier claim | Source | Current position |
|---|---|---|
| Postbird gives 10,000 free emails/month | Team wiki (March 2024), 2025 blog | Cut to 1,000 on 1 September 2026, including for existing accounts |
| Mailcrane has no EU residency | Team wiki | EU region available since June 2026 |
| Sendloft's free tier is unlimited, and it stores data in the EU | 2025 blog | Contradicted by Sendloft's FAQ: 100/day, US only |

The Sendloft FAQ is 21 months old, so its regions may have changed since. The blog alone isn't enough to rely on for a data requirement; Sendloft would need to confirm it in writing.

## Before we commit

1. Estimate our busiest day, including weekday peaks and any bulk sends. This decides between Mailcrane Free and Postbird Starter.
2. Ask Mailcrane what happens above 100 emails a day (queued, rejected or billed) and what its paid plans cost. Our notes cover neither, and growth beyond 3,000 a month would need a paid plan.
3. Select the EU region when creating the account, and have the data processing agreement and subprocessors reviewed. Our notes don't cover these.
4. Update the team wiki, whose Postbird and Mailcrane entries are out of date.
