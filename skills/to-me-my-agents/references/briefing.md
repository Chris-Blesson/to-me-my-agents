# Writing a goldfish brief

A goldfish (subagent) starts with an empty memory. The brief is the whole world
it knows. This file has the template, a bad and a good example, and a checklist.

## Template

```
ROLE & GOAL
You are researching/auditing/building <specific thing> so that <how the answer
will be used>. <One sentence on why it matters.>

CONTEXT
- <Project / product / user situation, named concretely>
- <Relevant facts and decisions already made — pasted, not referenced>
- <Paths, URLs, versions, region, stack, dates that matter>

SCOPE
In: <exactly what to cover>
Out: <what to skip — usually what other goldfish are covering>

METHOD
- <Where to look first; which sources are authoritative>
- <What must be verified rather than recalled from memory>
- <Tools or commands that help>

BOUNDARIES
- <Read-only | may edit these files only: ...>
- <Do not: ...>
- <Stop when: ...>

--- STANDING ORDERS ---
<paste the standing-orders block from SKILL.md, unchanged: the captain
protocol and the report contract>
--- END STANDING ORDERS ---
```

Leave out sections that genuinely don't apply, but never leave out CONTEXT or
the standing orders.

## Bad brief

> Look into the Spotify API and tell me if we can use it for the app.

The goldfish doesn't know what the app does, which capabilities matter, whether
the user base is 5 or 5 million, where to look, or what shape the answer should
take. It will return a generic overview of the Spotify API.

## Good brief

> **ROLE & GOAL** — You are checking whether a new public mobile app can use
> Spotify's official APIs, so the founder can decide whether Spotify support is
> possible at launch. This is the riskiest dependency in the plan.
>
> **CONTEXT** — The app builds one playlist from songs the user liked on
> Spotify, YouTube and Apple Music, and plays each song through the user's own
> subscription. Users sign in with their own accounts. Launch market: India,
> then worldwide. Expected users: a few thousand in year one. The developer is
> a solo founder, not yet a registered company.
>
> **SCOPE** — In: Web API access for reading a user's liked songs and
> playlists; App Remote / playback SDK control; user caps and quota modes;
> rules on mixing Spotify content with other services. Out: YouTube and Apple
> Music (other researchers cover those).
>
> **METHOD** — Use Spotify's official developer docs and changelogs as the
> authority. Policies changed in 2024–2026, so verify current rules by searching;
> do not rely on memory. Note the date of each source.
>
> **BOUNDARIES** — Research only; do not write files.
>
> *(then the standing-orders block from SKILL.md, word for word, with a
> 400-word cap)*

## Checklist before launching

- [ ] Could a stranger do excellent work from this alone? (the stranger test)
- [ ] Is the purpose stated, so the goldfish can make judgment calls?
- [ ] Are names, paths, versions and dates concrete?
- [ ] Is scope fenced off from the other goldfish?
- [ ] Is the word cap identical across similar goldfish?
- [ ] Does it say what to verify rather than recall?
- [ ] Are edit permissions explicit?
- [ ] Are the standing orders pasted at the end, unchanged?
- [ ] Is the model tier set (light and standard get an explicit `model`)?
