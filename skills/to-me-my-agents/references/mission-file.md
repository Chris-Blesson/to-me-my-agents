# The mission file

The elephant's memory, on disk. It lets a mission survive a crash, a context
compaction or a closed laptop, and it doubles as an audit trail of what was
asked, who did what, and which decisions were made.

## Layout

```
.agents/missions/<short-slug>/
├── mission.md                 # this file: card, plan, status, log, receipt
├── goldfish-1-<name>.md       # each goldfish's full report, saved on arrival
├── goldfish-2-<name>.md
└── verify-1-<name>.md         # verify-wave reports, if any
```

Pick a short, readable slug: `backend-choice`, `shopfront-audit`,
`music-api-feasibility`.

## mission.md template

```markdown
# Mission: <slug>

Started: <date> · Phase: <remember | swimming | gathering | verifying | synthesising | done>

## Mission card
MISSION: ...
DONE LOOKS LIKE: ...
CONSTRAINTS: ...
KNOWN: ...
OPEN: ...

## Team
| # | Compartment | Agent type | Tier | Wave | Status | Report |
|---|---|---|---|---|---|---|
| 1 | Spotify API rules | web-fetch | 🪶 light | 1 | done | goldfish-1-spotify.md |
| 2 | YouTube API rules | web-fetch | 🪶 light | 1 | running | |
| 3 | Final weighing | elephant | — | — | pending | |

Status values: pending · running · done · failed · captain (waiting on an answer)

## Briefs
### 1. Spotify API rules
<the full brief as sent, including the standing orders>

### 2. ...

## Captain log
- G2 asked: <question> → Elephant decided: <answer> (why: <one line>)

## Decisions made for the user
- <assumption or call the elephant made, so the user can overrule it>

## Receipt
🧾 <filled in at the end>
```

## Rules

- **Write the briefs in full.** A resumed mission relaunches unfinished
  goldfish from these exact briefs, so a summary isn't enough.
- **Update the status as things happen**: `running` at launch, `done` with the
  report filename when it arrives, `failed` with one line on why.
- **Save reports verbatim.** They're the evidence the synthesis rests on.
- **Keep secrets out.** Never write tokens, passwords or keys into mission
  files. Paste references to where they live instead.
- **Don't commit or `.gitignore` it on your own.** Mention once that the
  folder exists; the user decides whether it belongs in version control.
