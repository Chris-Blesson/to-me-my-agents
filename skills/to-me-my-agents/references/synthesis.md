# Synthesis patterns

The elephant's deliverable is one integrated answer. Pick the structure that
matches what the user asked for. Always honour the user's requested format,
file name and length over these defaults.

## Decision or comparison (N options)

```
# <Decision>: <recommendation in one line>

## Recommendation
<Which option, for whom, and the 2–3 reasons that decided it>

## Side-by-side
| Criterion | Option A | Option B | Option C |
<one merged table; same criteria for every option; cite sources>

## Trade-offs that mattered
## Risks and how to reduce them
## When a different option would win
## Next steps
## Sources
```

## Audit or review (several angles on one thing)

Merge, don't stack. One prioritised list beats a security section, a
performance section and a tests section that the user has to rank themselves.

```
# Audit of <thing>: <one-line overall verdict>

## Fix first
1. **<Issue>** — <angle: security/perf/tests> — `path/file.ext:line`
   Why it matters: <impact>. Fix: <specific change>.
2. ...

## Fix soon
## Worth considering
## What looked good
## Not checked
```

Order by impact × likelihood, not by which goldfish found it. Merge duplicates
found from two angles into one item and note both angles.

## Research report (a question with several sub-questions)

```
# <Question>

## Short answer
## What we found
### <Sub-question 1>
### <Sub-question 2>
## Where sources disagree
## Confidence and open questions
## Sources
```

## Change summary (after goldfish built or edited things)

```
## What changed
<grouped by area; files touched>
## How it was verified
<tests run, commands, results — real output, not claims>
## Follow-ups
```

## Conflict resolution

| Conflict | Default rule |
|---|---|
| Two sources disagree | Prefer primary over secondary, newer over older; say which you used |
| Report contradicts the code | The code wins; re-read it yourself |
| Two goldfish rate severity differently | Re-assess from the evidence; note the disagreement if it's close |
| A claim has no evidence | Verify it or drop it |
