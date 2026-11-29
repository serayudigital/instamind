# Instagram platform facts

The mechanics every skill needs, in one place, so they are not restated —
and eventually contradicted — in thirteen files.

**Read this before quoting a number.** Instagram ships changes without
notice. Everything below carries a date. If a fact here is older than the
post you are writing, check it before you rely on it.

---

## Captions

| fact | value | as of |
| --- | --- | --- |
| Maximum caption length | 2,200 characters | stable |
| Visible before the "...more" cut | roughly the first 125 characters | stable |
| Links in the caption body | not clickable | stable |
| Links in the bio | clickable, one | stable |
| Links in a story | clickable via a link sticker | stable |

A caption that earns the tap and then delivers 600 characters beats one that
delivers 1,800. Almost nothing needs the full 2,200.

**No link in the caption.** Not "only if short", not "only for short links".
The body is not clickable. The link goes in the bio or the DM, or in the first
comment where the platform allows it. A URL in the caption is dead text that
says "I do not use this platform".

---

## Hashtags

| fact | value | as of |
| --- | --- | --- |
| Hashtags per post | **5** | 18 December 2025 |
| Hashtags per post, before that | 30 | before 18 December 2025 |

Instagram capped hashtags at five per post on 18 December 2025, telling
creators that "using fewer (up to 5) more targeted hashtags, rather than many
generic ones" performs better. Adam Mosseri had said in February 2025 that
hashtags do not work to increase reach — they are a label, not a distribution
lever.

So: up to five, specific, used as topic labels. A saved block of twenty
generic tags is dead weight, and `tools/caption_linter.py` will fail it.

`#viral`, `#fyp`, `#explorepage`, `#foryou` describe nothing. Cut them.

**Search terms replaced them.** Instagram search reads caption text, so the
phrase the account wants to be found for goes in the caption as a phrase a
human would type, in a sentence that reads normally. "Client proposals" as
words in line three, not `#clientproposals` at the bottom.

---

## Video and reels

| fact | value | as of |
| --- | --- | --- |
| Maximum reel length | 90 seconds | October 2024 |
| On-screen safe zone, 1080×1920 | keep below y=230 and above y=1440 | stable |
| Safe zone, right edge | keep 230px clear | stable |
| Spoken hook, target window | 5–12 words, about 2 seconds | stable |
| Beat length, target | under 4 seconds per beat | stable |

The safe zone is not a style preference. The interface sits on top of
everything outside that box: the caption, the action rail, the audio strip.
The bottom of the frame — where the caption goes — is covered.

**Most people watch muted first.** Burn in captions for the body.

---

## Profiles and DMs

| fact | value | as of |
| --- | --- | --- |
| Name field | 30 characters | stable |
| Bio line | one line of visible space | stable |
| Bio link | one clickable link | stable |
| DM to someone who does not follow you | goes to the message request queue | stable |
| DM to someone who follows you | an open thread | stable |

A message request is not a read message. Treat a cold DM as a request that has
to earn the open, and never automate outreach DMs — automated outreach is
against the platform's terms and it burns the goodwill the content earned.

---

## What is not a fact

These are beliefs people repeat. Do not write them into a post as though
they were platform behaviour.

- **Posting time.** The hour matters far less than the first two seconds. A
  strong post at the wrong time beats a weak post at the right one, and no
  reliable hour exists for an audience this repository knows nothing about.
- **Hashtags as a reach lever.** See above. The platform said so.
- **"The algorithm rewards X."** Nobody outside Instagram knows the ranking
  function, and the ones who claim to are guessing. Audit your own retention
  graph instead of quoting a rule.
- **Engagement pods.** Buying reach is not the same as earning it, and the
  numbers it produces teach you nothing transferable.

---

## When a fact here is wrong

Fix this file. It is the only copy. If a skill disagrees with this file, this
file wins until it is updated.
