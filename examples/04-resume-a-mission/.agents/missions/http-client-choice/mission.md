# Mission: http-client-choice

Started: 2026-12-18 · Phase: swimming

## Mission card
MISSION: Choose the Python HTTP client for `fanout`, our internal CLI that calls ~50 partner APIs concurrently every 5 minutes.
DONE LOOKS LIKE: decision.md in the project root: a recommendation, one comparison table (async support, HTTP/2, timeouts/retries, typing, maintenance), risks, and migration notes from our current requests-based code.
CONSTRAINTS: Python 3.12; must run async; must support per-request timeouts and retries; small team, so prefer fewer moving parts.
KNOWN: Current code uses requests 2.32 with a ThreadPoolExecutor (16 threads); p95 run time is 41 s and we want it under 10 s.
OPEN: Capabilities and trade-offs of requests, httpx and aiohttp for this workload.

## Team
| # | Compartment | Agent type | Tier | Wave | Status | Report |
|---|---|---|---|---|---|---|
| 1 | requests (current) | general-purpose | ⚙️ standard | 1 | done | goldfish-1-requests.md |
| 2 | httpx | general-purpose | ⚙️ standard | 1 | done | goldfish-2-httpx.md |
| 3 | aiohttp | general-purpose | ⚙️ standard | 1 | running | |
| 4 | Final weighing | elephant | — | — | pending | |

## Briefs
### 3. aiohttp
ROLE & GOAL: Assess aiohttp as the HTTP client for `fanout`, an internal Python 3.12 CLI that calls ~50 partner APIs concurrently every 5 minutes, so the team can pick a client. Today it uses requests + 16 threads with a p95 run of 41 s; the target is under 10 s.
SCOPE: In: async support, HTTP/2, timeouts and retries, typing, maintenance and release cadence, migration effort from requests. Out: requests and httpx (covered by others).
METHOD: Use aiohttp's official docs and changelog; verify current facts rather than recalling them.
BOUNDARIES: Research only; do not write files.

--- STANDING ORDERS ---
Doubts ("O Captain! My Captain!"): small doubt → choose a default, keep going, list it under "Assumptions". Blocking doubt → stop and reply starting with "O Captain! My Captain!", 1–3 questions, options, your recommendation, what you finished.
Report (max 350 words): ## Answer · ## Findings (each with evidence and date) · ## Confidence · ## Assumptions · ## Could not determine. Report minor items too, marked minor.
--- END STANDING ORDERS ---

## Captain log
(none)

## Decisions made for the user
(none yet)
