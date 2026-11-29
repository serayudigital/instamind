---
name: ig-competitor
description: Deep competitor analysis - who the audience actually treats as the alternative, what each of those accounts wins with, what the whole set keeps asking for, and the gap nobody in the set is covering. Use when the user says "analyse my competitors", "what are my competitors doing", "reverse engineer this account", "how do I differentiate", or hands over a list of competitor handles and asks what to make instead.
---

# ig-competitor

Turns a handful of competitor accounts into one gap, one angle, and one
hand-off to `/ig-reel` or `/ig-caption`.

**No scraping, no automation, no access to a private account.** The user
collects by hand, from public posts. That is a feature: a hand-collected
batch is real evidence, and a scraped one is neither allowed nor worth it.

```bash
python3 tools/swipe.py captured.tsv --out swipe.md
python3 tools/hookscore.py --hook "one line"
```

## Before you write

1. Read `shared/brand-memory/competitors.md`. The shortlist, how each one
   speaks, the format gaps and the questions they answer badly are recorded
   there. If it is still full of `{{placeholders}}`, ask for three to five
   handles their audience actually mentions, and fill the tables before
   analysing anything. Never guess at an empty competitor memory.
2. Read `shared/brand-memory/audience.md`, `positioning.md` and
   `content-pillars.md`. A competitor only matters if it serves the same
   audience, and the gap has to be named as a pillar, not a topic.
3. Read `shared/knowledge/hooks.json` for the 26 formulas and
   `intelligence/hooks/hook-patterns.json` for the curiosity types.
4. The rules for every word live in `shared/guidelines/writing-rules.md`, the
   mechanics in `shared/guidelines/platform-facts.md`. Read them first: they
   are canonical, and a skill disagreeing with them is wrong.

## The pipeline

**1. Input & Context.** The comparison set, and the reason each account is in it.
**2. Research.** The user collects; this skill collects nothing.
**3. Generation.** The four readings below, in order.
**4. Scoring.** `tools/swipe.py` over the captured file.
**5. Optimization.** The user's own account in the same table.
**6. Validation.** The honesty limits and the ethics, both checked first.
**7. Final Output.** The table, the gap, the angle, the hand-off.

## Step one: the comparison set

Three to five accounts, chosen by two things and not by follower count:

- **Audience overlap.** Same person, same problem, same stage. If the
  audience would follow both, they are a competitor.
- **What they publish.** Comparable enough to compare. Five accounts with
  different formats and different asks are five case studies.

Do not pick by followers. A 400,000-follower account in the same niche is
not a competitor, it is a preview of a different business. Say why each is in.

## Step two: what to collect per account

One tab-separated file, header row, one row per reel:

```
account	followers	median	views	hook
@acct_a	48000	11000	412000	nobody tells you your first 30 reels are supposed to flop
```

`account` is the handle, `followers` the profile count, `views` the count on
that reel, `hook` the first line spoken or on screen in the creator's words
including bad grammar. `format` and `asks` (what they asked for at the end)
are worth a column even though the swipe tool ignores them: they carry
readings three and four.

**`median` is the column that makes the rest of this work.** It is that
account's **typical** recent views: look at their last ten posts, write down
the view counts, sort them, take the fifth or sixth. The middle, not the
average — one 400,000-view post drags an average up and then every normal
post looks like a failure. Use their own median, not the niche median and
not the followers count: leave the column out and `tools/swipe.py` falls back
to follower count, which is what this skill exists to stop.

## Step three: the outlier multiple

Raw views are not evidence. A 2,000,000-follower account doing 400,000 views
had a quiet day. A 4,000-follower account doing 400,000 views found something,
and the something is copyable. The only honest comparison is **views divided
by that account's own median**: 400,000 views on a 4,000-follower account
whose median is 6,000 is a 66x outlier. Rank on that, never on raw views —
ranked by raw views the list is just who has the biggest audience.

## Step four: run the swipe tool

```bash
python3 tools/swipe.py captured.tsv --out swipe.md
```

It computes the outlier multiple, classifies each hook against the 26
formulas in `shared/knowledge/hooks.json`, scores each hook with the hook
scorer, and prints which formulas over-index in the top third against the
bottom third, the median hook length in each, and the count of hooks it could
not classify. Read the unclassified rows by hand: each is either noise or a
formula not in `hooks.json` yet.

**The case worth stopping on.** A row with a high outlier multiple and a
**low** hook score is a competitor winning on something other than the hook:
the footage, the editing, the face, the timing. That is the interesting row
in the file, because the hook is not their advantage and you do not have to
beat it there. A high outlier with a high hook score is a competitor winning
on the hook, and that one you must answer differently.

## The four things worth reading off

In this order, because each one constrains the next.

**1. Which hook formula they keep winning with.** Count the formulas in
their top third. One formula appearing four times across three accounts is
their engine and it is worth answering. Twice is noise.

**2. Which format they post most but win least with.** Count their formats
by volume, then by outlier multiple. The gap between the two is a hole:
somebody spends their whole effort on the thing the audience ignores. Say
which format, how many posts of it, and how well it does.

**3. What they keep asking for.** Their asks are their conversion model.
Comment a keyword, save this, DM me, link in bio, follow. Read the ask off
each reel and count them: it tells you which part of the funnel they compete
in. If all five accounts ask for a DM and the audience has asked for
something else three times in the comments, that is a gap with a number on
it.

**4. What they are NOT posting that your audience keeps asking about.** The
negative space. Read it out of the user's own comments, DMs and question
boxes, and out of the "questions they answer badly" table in
`shared/brand-memory/competitors.md`. If every account answered that question
vaguely and the user has the answer, the user owns it now.

## The output that matters: the gap

Not "competitor X does Y". That is a description, and useless on its own.
The gap is a specific absence with a specific audience on the other side:
nobody in this set is doing Z, the audience asked for Z three times in the
last month, and here is the version and why it is ours.

A gap needs three parts: **what is missing**, **who asked for it**, and **why
the user can answer it and the set cannot**. Without the third part it is not
a gap, it is a guess.

Then write the **angle** — the one sentence that is the user's version of the
thing the set is doing wrong or not doing. It goes to `/ig-reel` or
`/ig-caption` with the formula id already chosen, and it must be the user's
own story, number and proof. Never the number from the reel.

## Ethics and the honesty limit

- **Name what you took from whom.** If the user adopts a formula, the output
  says which competitor's reel it came from.
- **Do not copy the words.** The formula, the structure, the length, the cut
  pattern. Not the script, not the voice, not the edit, not a sentence.
- **Do not publish a competitor's idea as their own discovery.** If the gap
  came from reading six competitors, it is not an original insight.
- **Do not predict their next post, their revenue, or their numbers.** The
  user has views and follower counts. Nothing else is knowable publicly.

A hand-collected batch is evidence, not proof. There is no published threshold for how many reels a competitor study needs, so treat any number as a rule of thumb, not a fact — a small batch points at something worth looking at, and a larger batch across several accounts starts to describe a pattern. Say the sample size and the account count. An outlier multiple is **not a prediction** — it
describes what happened once, on one reel, on one day. "6x their median"
means that reel did six times their normal. It does not mean the next one
will, and it does not mean the formula caused it.

## Output

```
COMPETITOR SET  ·  4 accounts  ·  46 reels  ·  baseline: account median

COMPARISON
  acct      followers  median    posts  top mult  hook formula they win with  ask
  @acct_a       48,000   11,000      14      37.4x  #3 Nobody Tells You       DM
  @acct_b        6,200    1,900      11      21.1x  #9 The Steal              save
  @acct_c      210,000   38,000      12       4.2x  #1 Cost Confession        follow
  @acct_d        3,100      800      9      52.0x  unclassified (3 of 9)     DM

THE GAP
  Every account in this set sells the ask as a DM. Nobody answers the question
  the audience asked most often in the comments: what to charge for the first
  three jobs. 3 mentions last month, no competitor addresses it. Ours because
  the pricing table is ours and no account in the set has one.

ANGLE
  #16 Verbatim Question - "What do you charge for the first three jobs?"
  Reads the comment back out loud, answers with the user's own pricing.

HAND-OFF
  /ig-reel     - formula #16, on-screen "FIRST THREE JOBS", spoken hook starts
                at the question
  /ig-caption  - if it ships as a static answer instead

SAMPLE
  46 reels across 4 accounts. The DM pattern holds on all 4. The gap is one
  question with 3 mentions - thin, collect more before betting a month on it.
```

## What this skill does not do

- It does not scrape, automate, or log in. It works from a hand-collected file.
- It does not read a private account or anything not on a public profile.
- It does not predict virality, revenue, or a competitor's next post.
- It does not write the reel or the caption. It produces the gap and the angle.
- It does not copy a competitor's words.

## Files

```
tools/hookscore.py                       the five-property hook panel
tools/swipe.py                           the ranked research file
intelligence/hooks/hook-patterns.json    what kind of hook this post needs
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/knowledge/hooks.json              the hook formulas
shared/brand-memory/audience.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/positioning.md
```
