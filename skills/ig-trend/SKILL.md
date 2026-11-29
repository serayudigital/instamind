---
name: ig-trend
description: Identify Instagram trends and content opportunities - the five trend types and how fast each one decays, the three questions to ask before jumping, and a ranked verdict on the trends the user has collected. Use when the user says "what's trending", "should I jump on this trend", "is this trend worth posting", "which trend should I do", or hands over a trend they want a post built around.
---

# ig-trend

Turns a pile of trends the user has spotted into one decision: jump on this one, watch it, or let it pass. Produces a ranked verdict table, the one trend to do, the angle to put inside it, and why the rest were skipped.

```bash
python3 tools/trend_analyzer.py trends.tsv --pillars "education,systems"
```

## Before you write

1. Read `shared/brand-memory/content-pillars.md`. The pillars are why a trend is worth doing, and `--pillars` is the literal input. If it is still `{{placeholders}}`, ask for the three or four subjects the user wants to be known for and write them into the file. Never guess pillars, and never run the analyzer with no `--pillars`: without it fit is not scored.
2. Read `shared/brand-memory/examples/best-content.md`. This is where the user's own angle comes from. A trend is a frame; the thing only they can say inside it is in this file, not in the trend.
3. Read `shared/brand-memory/visual-guidelines.md` if the batch has a visual trend. A borrowed look that fights the account's own look makes the account look less like itself, not more current.
4. Read `shared/guidelines/writing-rules.md` and `shared/guidelines/platform-facts.md` before writing anything. They are the canonical copy. A skill that disagrees with them is wrong.
5. Read `intelligence/trends/trend-signals.json` for the decay windows and the use-when / skip-when line for each type.

## The pipeline

**1. Input & Context.** The account, the pillars, and the batch of trends the user collected. If the batch is empty, ask for it first.

**2. Research.** The research already happened, by hand, in the user's feed. There is no scraping and no API. The batch is the corpus. This stage adds the read of `content-pillars.md` against each row, and `mentions`.

**3. Generation.** Produce the angle for the winning trend. This is the part that cannot be automated, and the part that decides whether the post is forgettable.

**4. Scoring.** Run `tools/trend_analyzer.py` and read the four components out of its output.

**5. Optimization.** If the top verdict is not JUMP, name the one component holding it back. Do not re-rank by hand to get the answer you wanted.

**6. Validation.** The angle names a real pillar, it contains a specific thing the user could say and has not already said, and no number was invented.

**7. Final Output.** The verdict table, THE ONE TO DO, and what was skipped.

## A trend is a container, not the content

**The trend is the container. The value is what you put inside it.** A trend is the reason somebody stopped scrolling for a moment. It is not the post. A trend used with nothing inside it is the emptiest possible post: screenshotted by nobody, remembered by no one. So this skill finds the container and insists on the thing inside it. It never says "post about this trend".

## The five types and how fast each one dies

| type | what it is | decay | use it when | skip it when |
| --- | --- | --- | --- | --- |
| `audio` | a sound | **7 days** | you can say something in your own voice that fits the beat | the post only works with the audio and would be empty without it |
| `visual` | a look - transition, framing, on-screen layout | **14 days** | the look suits `visual-guidelines.md` | it would break the account's own look |
| `format` | a shape | **21 days** | you have something that genuinely fits the shape | you are putting your normal content into the shape to be part of it |
| `hashtag` | a label | **21 days** | it describes the post to a stranger | it is a reach play. It is not one any more |
| `topic` | a subject everybody is talking about | **30 days** | you have a real angle on it, not just the topic | your post would be the hundredth summary of what everybody already said |

**Topic is the most useful of the five**, because it decays slowest and does not tie your content to a sound. An audio can be gone in a week and the post built on it is a dead reference. A topic is still being discussed in a month. Where the account can afford to wait, topic is the safer bet. On hashtags: Instagram capped them at five per post on 18 December 2025, and the platform's own position is that they are a label, not a distribution lever.

## The three questions before jumping

**1. Crowding.** How many accounts in your niche are already doing it? Under about a hundred is early. Over a hundred and a half is a crowd, and you are one more in a room where nothing is being said.

**2. Freshness.** How many days old is it, against the decay window for its type? Past the window you are late, and late is the same as not at all.

**3. Fit.** Does it serve a pillar you actually post on? A trend off-pillar brings in people who will never buy anything and never follow. It also costs the pillar it should have been, because every post belongs to exactly one.

## The entering window

**Too early.** Before the format has been picked up at all, nobody recognises it and the trend has no shape yet. You are guessing at what it is.

**The window.** After roughly a dozen accounts are using it, and before it is everywhere. That is where a specific version beats the generic one.

**Too late.** When it is already everywhere, the only posts that travel are the ones that make it their own. If you cannot say what your version says that the others do not, skip it. The window opens earlier than most people wait for: waiting until a trend is obvious is the same as arriving after the specific version stopped being available.

## The collection step

The user collects trends they see into a tab-separated file the tool reads. **This file is filled in by hand while browsing. There is no scraping.** The user sees an audio, notes how many accounts they saw it on, notes how long ago it appeared, and moves on. Columns, tab-separated, with a header row:

```
trend_id	name	type	accounts_using	days_old	mentions	cost	pillar
t1	Warm intro	audio	42	3	18000	med	education
```

`type` is one of `audio`, `format`, `topic`, `hashtag`, `visual`. `accounts_using` is how many accounts in the niche are already doing it. `days_old` is how long it has been around. `mentions` is roughly how many times the user saw it. `cost` is `low`, `med` or `high`, meaning how much work it is to make. `pillar` is the content pillar it serves - optional, but a row without one cannot be scored for fit. Save it as `trends.tsv`.

## The analyzer

It scores four components and prints the weights with every row, so nobody has to guess why a trend landed where it did:

| component | weight | what it measures |
| --- | --- | --- |
| `crowding` | 25% | 100 means nobody is doing it yet. The floor is a full room at 150 accounts. |
| `freshness` | 30% | exponential decay from 100 at day zero, halving at the type's window. Audio halves at 7 days, topic at 30. |
| `momentum` | 20% | attention per day, scaled against the best row **in this batch**. |
| `fit` | 25% | 100 if it names one of your pillars, 25 if it names a pillar you do not post on. |

**Momentum is relative to the batch, not to the platform.** The best row always scores 100. A batch of one slow trend scores it 100 too. Read it as "the most attention per day of what you collected" and nothing more.

**Fit is not scored without `--pillars`,** and a row with an empty `pillar` column is not scored either. Both get a neutral 60 and a note saying so. If you see fit at exactly 60 across every row, you forgot the argument.

Verdicts, in the order the tool checks them:

1. **High production cost is checked first.** A `high` cost trend scoring 50 or above is `WATCH` - "worth it, but it is expensive to make" - even when its score clears 70. A trend you cannot make this week is not one to jump on, and the cost rule wins over the score.
2. `JUMP` is a score of 70 or above with fit at least 60 - the best of what you collected, and it serves a pillar.
3. `WATCH` is a score of 45 or above.
4. `SKIP` is below 45.

**What a verdict does not mean.** The tool has no access to Instagram, it does not know what the algorithm will do, and there is no reach prediction anywhere in this repository. A JUMP means "the best of your batch on four real things", not "this will work". Say it that way, every time.

## The three risks

**1. The audio belongs to somebody.** The creator who owns a sound has an identity, and the audio is part of it. A trend audio used with content that contradicts that creator reads as a fake. It gets the post muted and the account remembered as a pose.

**2. The format is used once and abandoned.** A format that shows up once and then never again teaches the audience nothing about you. It creates no expectation, so there is nothing to come back for. A format is worth it when you are willing to use it more than once.

**3. The topic post has no angle.** This is the most forgettable post in the feed: the hundredth summary of what everybody already said about the thing everybody is already saying about. Topic without an angle is not a post, it is a repost with your name on it.

## What a trend is not

- **Not a hashtag.** A label, not a lever. There is no reach play left in it.
- **Not a guarantee of reach.** Nothing in this file or this tool predicts distribution.
- **Not a strategy.** A trend with no pillar behind it fills a feed with posts that do not compound.
- **Not a reason to post.** If nothing else in the plan is worth posting, a trend is not the answer.

## The angle

**Use the trend as the frame, then say the thing only you can say inside it, on a pillar you post on.** Angle first, trend second, never the reverse. To find it, run these against the winning row:

1. **Which pillar does this serve?** Name it exactly as `content-pillars.md` names it.
2. **What has the user already said here?** Read `shared/brand-memory/examples/best-content.md`. If their best content already covers this topic, the angle has to be a different one, not a rerun.
3. **What do they know that the accounts jumping on the trend are not saying?** A number, a client decision, a mistake they made, a cost they paid, a way of doing it they would defend.
4. **What would their version look like if it were the only version?** If the answer is nothing, skip the trend. There is no honest angle in a trend that only has a subject in it.

Then hand the frame to `/ig-reel`, `/ig-carousel` or `/ig-caption` with the angle already written. This skill does not write the post. `/ig-viral` is the other half and runs on a different clock: it researches what is working in the niche and finds the formulas, monthly. This skill runs weekly and decides which trend to jump on today.

## Output

```
TREND VERDICT  ·  4 collected  ·  1 jump  1 watch  2 skip

VERDICTS
  JUMP    85.3  Warm intro              (audio, med)
            crowding  72.0  freshness  74.3  momentum 100.0  fit 100.0
            the best of what you collected, and it serves a pillar
  WATCH   61.0  Complaint roundup       (topic, low)
            crowding  26.7  freshness  91.2  momentum  10.0  fit 100.0
            the weakest part is momentum: attention per day is low
  SKIP    29.7  Graduation season edits (audio, low)
            crowding   0.0  freshness  15.2  momentum   0.8  fit 100.0
            too many accounts are already on it
  SKIP    26.6  Kitchen haul cuts       (format, low)
            crowding   0.0  freshness  67.3  momentum   0.8  fit  25.0
            does not serve any of your pillars

THE ONE TO DO
  Warm intro  (audio, 3 days old, 42 accounts using it)
  Make it an education post, not an audio post. Use Warm intro as the frame,
  then say the thing only you can say inside it.
  angle:     the 4-step client onboarding I wish I had, set to the beat
  pillar:    education
  says:      "Most people get the onboarding email wrong in the first week."

SKIP
  Complaint roundup  WATCH - momentum is weakest: attention per day is low.
  Graduation edits   SKIP - 240 accounts on it, 19 days old. Too crowded, too stale.
  Kitchen haul cuts   SKIP - marketing is not one of your pillars.

This ranks the trends you collected against each other. It has no access to
Instagram and it does not predict reach. A JUMP is the best of your batch on
four real things, nothing more.
```

Fill every row you have. If there is no JUMP, say so and give the best WATCH with its blocking component, rather than promoting one.

## What this skill does not do

- **It does not predict reach.** The four components are crowding, freshness, momentum and fit. None of them is distribution.
- **It does not scrape.** The batch is filled in by hand while browsing. There is no collector, no crawler and no API call.
- **It does not write the post.** It decides the trend and names the angle. The drafting belongs to `/ig-reel`, `/ig-carousel` and `/ig-caption`.
- **It does not invent the angle.** If the user has no specific thing of their own to say about the trend, the answer is to skip it, not to write something plausible.
- **It does not post anything.** It produces a decision and a brief. The user shoots, writes and posts.

## Files

```
tools/trend_analyzer.py                  collected trends, ranked
intelligence/trends/trend-signals.json   what a trend is and how it decays
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/brand-memory/content-pillars.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/visual-guidelines.md
```
