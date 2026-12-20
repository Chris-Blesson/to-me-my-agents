# 03 · Feasibility research on the live web (Cheaper)

## Try it

From any folder:

> to me my agents: I'm a solo dev in India planning a public mobile app that
> merges a user's liked songs from Spotify, YouTube Music and Apple Music into
> one playlist and plays each song through the user's own subscription. Find
> out what each platform's official APIs allow *today* (user caps, quotas,
> approval rules, playback rules) and write feasibility.md with a go / no-go
> per platform and an overall recommendation.

## What happens

One general-purpose goldfish per platform researches the official developer
pages on a standard model (research doesn't need the heavy tier). Then the
elephant verifies the claims the verdict rests on against the primary pages.
In our run, verification **corrected 3 claims** and caught that Spotify had
**changed its developer tiers on 8 December 2026**, which most articles online
still get wrong.

```
🧾 Mission receipt: 3 goldfish (⚙️ 3) · 1 wave, then I verified the key
claims myself · ~141k subagent tokens · 0 captain calls · verification
corrected 3 claims · saved: .agents/missions/music-api-feasibility/
```

The whole run used 957k tokens, against 1.26M for plain Claude, with the same
verdict.

See [`sample-output-feasibility.md`](sample-output-feasibility.md) for the
real report, checked on 20 Dec 2026. Platform rules change, so your run may
differ, and that's the point of checking live.
