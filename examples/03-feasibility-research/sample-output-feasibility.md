# Feasibility: one app that merges and plays liked songs from Spotify, YouTube Music and Apple Music

*Rules checked on 20 December 2026. Assumes an individual developer in India with no registered company, releasing publicly on iOS and Android. This is a reading of published policies, not legal advice.*

## Verdict

**Overall: NO-GO as designed. Don't build the three-service player.**

| Platform | Read liked songs | Play in a mixed queue | Public launch as an individual | Verdict |
|---|---|---|---|---|
| **Spotify** | Yes | **Prohibited by policy** | **No.** Capped at you + 5 users without a registered business | 🔴 **NO-GO** |
| **YouTube Music** | Partly: likes on YouTube, with no music-only list | Only as a visible video on screen; **no background or audio-only play** | Possible, after Google's reviews | 🔴 **NO-GO** for playback |
| **Apple Music** | Yes, with a workaround | Full playback on iOS, workable on Android; mixing is a grey area | Yes | 🟢 **GO**, with conditions |

Two of the three blockers are policy, not engineering, so better code won't remove them:

1. **Spotify bans the core idea.** Its policy forbids products "integrated with streams or any other content from another service". Registering a company fixes the user cap but not this.
2. **YouTube bans listening with the screen off.** A queue would stop whenever a YouTube song came up and the phone was locked.

**Recommendation:** if you want to build in this space, build an **Apple Music-first player that imports the user's songs from elsewhere**, and play everything through Apple Music. See [What to build instead](#what-to-build-instead).

---

## Spotify: 🔴 NO-GO

### Mixing services is prohibited
From the [Developer Policy](https://developer.spotify.com/policy), section III, "Some prohibited applications":

- **III.5:** "Do not create any product or service which is integrated with streams or any other content from another service, including but not limited to song lyrics."
- **III.7:** "Do not permit any device or system to segue, mix, re-mix, or overlap any Spotify Content with any other audio content (including other Spotify Content)."
- **III.11:** do not "mimic, or replicate or attempt to replace a core user experience of Spotify" without written permission.

This wording is in the version effective 7 January 2027. The previous version, effective 15 May 2025, has nearly the same III.5 ("integrated with streams or content from another service") and the same III.7 ([archived 3 December 2026](https://web.archive.org/web/20261203042305/https://developer.spotify.com/policy)). Waiting or launching early doesn't help.

### An individual can't launch publicly
Spotify replaced its access system on [8 December 2026](https://developer.spotify.com/blog/2026-12-08-updates-to-spotify-for-developers), so older guides are out of date.

| | Personal (was Development Mode) | Business (was Extended Quota) |
|---|---|---|
| Users | Owner + up to **5** others, added by hand | All Spotify users |
| Requirement | Owner has Spotify Premium | **Registered business**, identity check (KYB) and integration approval |
| Intended use | Personal, non-commercial | Public products |

Source: [Access tiers](https://developer.spotify.com/documentation/web-api/concepts/access-tiers).

- The old 250,000-monthly-user minimum **is gone**.
- Whether a sole proprietor counts is undecided. Spotify's answer to "Can sole traders apply?" is "We're reviewing this and will reply as soon as possible" ([community announcement](https://community.spotify.com/forum/en/discussion/7564912)).
- There is no set review time, and Business rate limits are not published (same thread).

### Technically possible, but that doesn't help
- `GET /me/tracks` returns liked songs, 50 per page, with the `user-library-read` permission. It still includes ISRC recording codes, useful for matching duplicates, but that field is marked deprecated ([reference](https://developer.spotify.com/documentation/web-api/reference/get-users-saved-tracks)).
- Playback works by controlling the installed Spotify app and needs Premium. The [Android SDK](https://developer.spotify.com/documentation/android) is still labelled beta.
- On iOS, Spotify [recommends disconnecting](https://developer.spotify.com/documentation/ios/concepts/application-lifecycle) when your app is inactive. Handing over to another service in the background would therefore be fragile.

### No money from a streaming app
Policy IV bans selling a streaming app, taking in-app payments through it, or running ads on it.

**What would change this verdict:** written permission from Spotify. Don't plan around getting it.

---

## YouTube Music: 🔴 NO-GO for playback

I found no official YouTube Music API. The official route is the YouTube Data API plus the embedded video player. Unofficial libraries such as [ytmusicapi](https://github.com/sigma67/ytmusicapi) imitate the web client using the user's cookies. That conflicts with the [YouTube terms](https://www.youtube.com/t/terms) on automated access, so they aren't an option for a public app.

### Playback rules break the product
- **No background play.** You must not "create, include, or promote features that play content, including audio or video components, from a background player, meaning a player that is not displayed in the page, tab, or screen that the user is viewing" ([Developer Policies](https://developers.google.com/youtube/terms/developer-policies) III.I, updated 6 November 2026).
- **No audio-only.** You must not "separate, isolate, or modify the audio or video components" (same section).
- **The video must be visible:** at least 200×200 px, nothing covering it, and more than half on screen before autoplay starts ([Required Minimum Functionality](https://developers.google.com/youtube/terms/required-minimum-functionality)).
- **Some videos won't play.** Owners can block embedding, which returns [player error 101](https://developers.google.com/youtube/iframe_api_reference).
- **The user's Premium isn't guaranteed to apply.** Google says users must [sign in inside the in-app browser](https://support.google.com/youtube/answer/7437519) for ad-free viewing. I found no official way to get Premium background play in a third-party app.

### Reading likes: possible but imprecise
- `videos.list?myRating=like` works but stops at **1,000 videos** ([docs](https://developers.google.com/youtube/v3/docs/videos/list)).
- It covers *all* liked videos. I found no documented way to read YouTube Music's "Liked Music" list or to separate songs from other videos. Filtering by the Music category would be a guess.

### Quota and approvals
- **Quota:** 10,000 units a day for the whole app ([quota costs](https://developers.google.com/youtube/v3/determine_quota_cost), updated 3 December 2026). Reading 1,000 likes takes about 20–40 units, so you get roughly **250–500 full syncs a day across all users** (my calculation). More needs a [compliance audit](https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits).
- **Google sign-in:** in testing, access expires after 7 days. Unverified apps are limited to [100 new users in total](https://support.google.com/cloud/answer/15549945). Verification needs a homepage on a domain you own and a privacy policy ([requirements](https://support.google.com/cloud/answer/13464321)). Several third-party sources call the read-only YouTube permission "sensitive", which means verification but not the paid security assessment. I couldn't confirm that on a Google page.

### Mixing with other services: allowed only with clear labels
Google's [policy guide](https://developers.google.com/youtube/terms/developer-policies-guide) (updated 14 September 2026) gives a search engine that lists YouTube videos beside other platforms' videos, clearly distinguished, as an *allowed* example. It also lists "Merge or combine YouTube API data with any other data" as a violation. Labelled rows look defensible. Merging duplicates into one row looks risky. Stored data must be refreshed or deleted within 30 days.

### Enforcement is real
Apple removed Musi, a popular app that streamed from YouTube, in September 2024 after a YouTube complaint. In March 2026 a US court [dismissed Musi's lawsuit with prejudice](https://9to5mac.com/2026/03/17/streaming-app-musi-loses-app-store-case-as-judge-rules-apple-can-delist-apps-at-any-time/). I found no report of an appeal.

**What would change this verdict:** an official YouTube Music API, or accepting a visible, foreground-only video player.

---

## Apple Music: 🟢 GO, with conditions

### What works
- **Access:** an individual can join the Apple Developer Program for US$99 a year. In India you enrol [only through the Apple Developer app](https://developer.apple.com/support/enrollment/), and your legal name appears as the seller. Third-party sites report ₹8,700 a year; confirm in the app.
- **No user cap or separate approval step** that I could find, beyond normal App Review.
- **iOS playback:** MusicKit's [ApplicationMusicPlayer](https://developer.apple.com/documentation/musickit/applicationmusicplayer) keeps playing in the background once you enable background audio. Users need an Apple Music subscription.
- **Android playback:** Apple offers an [Android SDK](https://developer.apple.com/musickit/). One developer [tested version 1.1.4](https://github.com/Parachord/parachord-mobile/issues/553) in November 2026. It played with the screen off, but they report no releases between November 2021 and April 2026. Treat Android as the weaker platform.

### Favourites need a workaround
I found no "list my favourites" endpoint. Library songs do have a documented [`inFavorites`](https://developer.apple.com/documentation/applemusicapi/librarysongs/attributes-data.dictionary) field, so you can read the whole library and filter. The documentation I read doesn't show how to request that field, so **test this first**.

### Conditions
From the [Developer Program License Agreement](https://developer.apple.com/support/terms/apple-developer-program-license-agreement/) §3.3.6(D) and [App Review Guideline 4.5.2](https://developer.apple.com/app-store/review/guidelines/):

- **No charging for access.** You may not "require payment for or indirectly monetize access to the Apple Music service (e.g. in-app purchase, advertising, requesting user info)". Any paid feature must be clearly separate from Apple Music access.
- Users must start playback and have standard play, pause and skip controls. Full songs must be enabled.
- No downloading, uploading or modifying the music.
- MusicKit content "cannot be synchronized with any other content". I read this as aimed at pairing music with video and similar, not playing songs in turn, but Apple hasn't said so. It matters only if you mix in other services.

Rate limits exist per developer token, so all users share them. Apple [publishes no number](https://developer.apple.com/documentation/applemusicapi/generating-developer-tokens).

### Apple also checks your other services
Guideline 5.2.2 says an app using a third-party service must be "specifically permitted to do so under the service's terms of use. Authorization must be provided upon request." Breaking Spotify's or YouTube's rules therefore also puts your App Store listing at risk.

---

## "But apps like this exist"

[Parachord](https://github.com/Parachord/parachord-mobile) is the closest match I found: one queue across Spotify, Apple Music and others, in public beta on iOS and Android. It shows the engineering can work, and also where it gets stuck:

- **Its mobile apps leave YouTube out.**
- **Each user must supply their own Spotify developer Client ID**, and Spotify requires that ID's owner to have Premium. Most ordinary users won't do that.
- That avoids the user cap, but as I read it, not the III.5 ban. Being available isn't the same as being permitted.

---

## What to build instead

| Option | Allowed? | View |
|---|---|---|
| **A. Apple Music-first player with import.** Match the user's songs from elsewhere to Apple Music, then play it all there | Apple side: yes. Import depends on the route (below) | ⭐ **Recommended** |
| **B. Playlist transfer tool**, no playback | Spotify III.9 lets users move their personal data and own playlist metadata. A non-streaming app may also earn money within limits. Still needs a registered business for public Spotify access | Viable, but a crowded market |
| **C. Private app** for you and up to 5 others | Fits Spotify's cap, but III.5 has no exemption for personal apps | Learning project only |
| **D. The original idea** | No | Don't build |

**Why A:** it delivers the main benefit, all your songs in one playlist with uninterrupted background play. The trade-off is that every user needs Apple Music, and some songs won't have a match.

**Import routes for A:**
- **User-supplied files** avoid the Spotify cap and the YouTube quota. Spotify and Google both offer personal data exports. I didn't check their current formats or terms, so test with your own accounts.
- **Spotify API import** needs the Business tier. III.9 supports user-requested transfers, but ask Spotify whether a transfer into a *player* is acceptable.

## Next steps, cheapest first

1. **Export your own data** from Spotify and Google. Check that liked songs are there with usable titles and artists. *Free.*
2. **Match 100 of those songs** by hand against Apple Music, including Indian regional music. Set a pass mark before you start, such as 90%. *Free.*
3. **Ask potential users** whether they would move to Apple Music for playback. If not, stop here. *Free.*
4. **Only then pay for the Apple Developer Program.** Build one screen that reads favourites through `inFavorites` and plays 10 songs with the phone locked.
5. **Watch Spotify's ruling on sole traders** before registering a business. Don't register one just for this app.

## Confidence and gaps

**High confidence** in both NO-GOs: I checked the decisive wording directly on the official pages. **Medium confidence** in the Apple GO: the rules are clear, but nothing was tested with a live account.

Not settled:
- How to request Apple's `inFavorites` field, and whether it covers every favourited song.
- Apple's actual rate limits, and its view on mixed-service queues.
- Whether an individual can pass YouTube's audit, and how long it takes.
- Whether an Indian sole proprietorship will pass Spotify's business check.
- India-specific limits: I found none beyond Apple's enrolment route, but did not search exhaustively.

**Recheck before spending money.** Spotify changed its access rules in February, July and December 2026.
