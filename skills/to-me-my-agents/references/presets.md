# Presets: ready-made attack plans

Starting points for common missions. Adapt them: merge compartments for small
jobs, split them for big ones, and drop any that the user's request doesn't
need. Tiers follow `agent-picker.md` (🪶 light · ⚙️ standard · 🧠 heavy).

## Codebase audit
| # | Compartment | Agent | Tier |
|---|---|---|---|
| 1 | Security: injection, auth, secrets, crypto, data exposure | general-purpose | 🧠 heavy |
| 2 | Performance: N+1 queries, blocking I/O, hot paths | general-purpose | ⚙️ standard |
| 3 | Tests and reliability: coverage gaps, error handling | Explore | 🪶 light |
| 4 | Maintainability: dead code, duplication, risky patterns (big repos only) | Explore | 🪶 light |

Verify: open the cited file:line for every High or Critical item yourself.
Deliver one merged list ranked by severity, with an "also found" list.

## Vendor or tool comparison
| # | Compartment | Agent | Tier |
|---|---|---|---|
| 1..n | One per option: pricing, limits, regions, support, lock-in | general-purpose | ⚙️ standard |
| n+1 | Requirements: the user's constraints from code or docs (optional) | Explore | 🪶 light |

Verify wave (🪶 light): re-check each price, quota and region against the
vendor's own page with its date. Deliver a comparison table plus one pick
and when you'd choose otherwise.

## Feasibility check (app or business idea)
| # | Compartment | Agent | Tier |
|---|---|---|---|
| 1..n | One per platform or API the idea depends on: access rules, quotas, terms | general-purpose | ⚙️ standard |
| n+1 | Competitors and gap | general-purpose | ⚙️ standard |
| n+2 | Costs at small and larger scale | general-purpose | 🪶 light |

Verify: policies and quotas change often; confirm each against the primary
source and note its date. Deliver a per-platform verdict and an overall
go / go-with-changes / no-go.

## Migration plan (framework, library or cloud move)
| # | Compartment | Agent | Tier |
|---|---|---|---|
| 1 | Inventory: every usage of the thing being replaced | Explore | 🪶 light |
| 2 | Target: breaking changes and equivalents in the new version | general-purpose | ⚙️ standard |
| 3 | Risky areas: tests, data, deploy steps | general-purpose | ⚙️ standard |
| 4 | Plan: ordered steps with rollback (after 1–3) | Plan | 🧠 heavy |

Wave 2 depends on wave 1. Deliver ordered steps, each small enough to ship.

## Pull request review
| # | Compartment | Agent | Tier |
|---|---|---|---|
| 1 | Correctness: logic errors, edge cases | general-purpose | 🧠 heavy |
| 2 | Security | general-purpose | ⚙️ standard |
| 3 | Tests: what the change leaves untested | Explore | 🪶 light |

Skip the team for diffs under about 200 lines; review those yourself.

## Long document review (contract, policy, handbook, spec)
| # | Compartment | Agent | Tier |
|---|---|---|---|
| 1..n | One per section group: obligations, risks, unclear wording | general-purpose | ⚙️ standard |
| n+1 | Cross-document consistency: contradictions between sections | general-purpose | 🧠 heavy |

Verify: quote the exact clause for every flagged item. Explain only; don't
present it as legal advice.

## Trip or event plan
| # | Compartment | Agent | Tier |
|---|---|---|---|
| 1 | Travel: routes, times, rough prices | general-purpose | ⚙️ standard |
| 2 | Stay: areas and options within budget | general-purpose | ⚙️ standard |
| 3 | Things to do, opening days and booking needs | general-purpose | 🪶 light |
| 4 | Rules: visas, permits, seasonal closures | general-purpose | ⚙️ standard |

Verify: opening days, visa rules and prices against official pages with dates.
Deliver a day-by-day plan with a budget table.
