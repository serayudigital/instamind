---
name: ig-analytics
description: Read the user's own Instagram post metrics - engagement rate per post, the rate for each engagement lever, median performance by format, and the correlation between hook score and engagement on their own posts - and turn the set into one recommendation for the next post. Use when the user exports or pastes their post insights, or asks "read my analytics", "which format works best", "is my hook score working", "what should I post next".
---

# ig-analytics

Turns a table of the user's own posts into one decision about the next post. It
reads numbers the user collected by hand from their own Instagram insights,
compares them against each other and against nothing else, and returns one
recommendation that hands off to `/ig-reel`, `/ig-caption` or `/ig-plan`.

```bash
python3 tools/analytics.py posts.tsv [--json]   # the analysis
```

## Before you write

1. Read `shared/guidelines/writing-rules.md` and
   `shared/guidelines/platform-facts.md` first. They are the canonical copy; a
   skill disagreeing with them is wrong.
2. Read `shared/brand-memory/examples/best-content.md` and
   `examples/rejected-content.md`: what is recorded there is evidence you do not
   re-derive, and a finding that contradicts it must say why. Read
   `shared/brand-memory/content-pillars.md` too, so a format that performs well
   gets named as a pillar, not "just do more reels".
3. Read `intelligence/performance/performance-model.json`: the lever meanings,
   the read-outs for a set of numbers, the rule about baselines.
4. If the brand memory is still `{{placeholders}}`, do not infer a baseline from
   it. Ask for the pillar and the goal in one batch, with the table.

## The pipeline

Input & context: the table of posts and the one goal the next post serves; ask
for the goal if it is missing, because "post more of what works" is not a goal.
Research: the user's own history is the research. Generation: build the table,
one row per post, tab-separated, with a header line naming the columns; do not
reformat, round or guess a number. Scoring: run the tool. Optimization: fix the
weakest lever the tool names, not all four. Validation: check the row count, the
sample size rule, the retention question, and where the numbers came from.
Output: the receipt block, then the hand-off.

## The input

A tab-separated file, one post per row, with a header line naming the columns.
Only `views` and `hook` are required; the rest are optional and a missing one is
treated as zero.

```
post_id  date    format  hook                              views  reach  likes  comments  saves  shares  follows
p1       03-02   reel    nobody tells you your first 30 flop  41200  38000  2100    140      380     95
```

- `format` is `reel`, `carousel`, `image` or `story`.
- `reach` is optional; when it is missing the tool falls back to `views` without
  saying so. Say it in the output.

**Where the numbers come from.** The Instagram insights screen, per post, opened
by the account owner. Only the user can see it, and this skill reads the numbers
the user exports or types in. No scraping, no automation, no account access, no
private API. If the user asks the tool to fetch them itself, that is not a
thing it can do. Screenshots work too: read the numbers off them.

## What the tool computes

Say it exactly: a reader who assumes more than this will trust it more than it deserves.

- **Engagement rate per post** over `reach`, or over `views` when reach is
  missing. Engagement is likes + comments + saves + shares; follows are tracked
  separately, because a follow is not an interaction with the post.
- **The rate for each lever** per post: like, comment, save, share, follow.
- **Median engagement rate by format**, plus median views, median save rate and
  median share rate per format.
- **Hook score vs engagement rate on the user's own posts**, from
  `tools/hookscore.py` over the `hook` column - the most valuable output.
- **Hook score bands**: weak (under 50), middle (50-74), strong (75 and over),
  each with its post count and median engagement rate, plus the strongest and
  weakest lever by median rate.

## The number that matters most

**The hook score correlation on the user's own posts.** The hook scorer kills
weak hooks well and picks winners badly: it separated real hooks from
deliberately bad ones at AUC 0.83, and a creator's own hits from their own
misses at AUC 0.56, where 0.50 is a coin flip. So the question is not "is the
score good" but "does the score predict anything on this account". The tool
answers it with a correlation between hook score and engagement rate:

- **Above +0.5.** Score and engagement move together here. Keep scoring hooks before shooting.
- **Below +0.3.** The hook score is predicting nothing here. Write the hook
  for the viewer, not for the score, and let the format and the lever carry it.
- **In between.** A hint, not a finding.

**A low correlation is information, not a failure.** The tool reports the number
rather than hiding it, because a score that says nothing about this account is
worth more than a fake finding. Do not dress a weak correlation up into a
conclusion, and do not replace it with "the tool says your hooks are bad".

## The lever ladder

`intelligence/performance/performance-model.json` holds the lever meanings and
the read-outs for a set of numbers. A like is "I saw it", a save is "I want this
again", a share is "somebody else needs this", and a follow is the only lever
that grows the next post's audience.

**The mix matters more than the total.** A post with 2,000 likes and 12 saves is not better than one with 400 likes and 190 saves. Read the set:

- **High likes, low saves**: seen and forgotten; fix it with specificity.
- **High saves, low shares**: useful but private; fine to be here.
- **High shares, low follows**: wider than deep; fix the profile and the ask.
- **Everything flat**: change the hook first, because every other lever sits downstream of whether the post was watched.

## The sample size rule

**Twenty posts before you compare anything.** That is the working rule for a
finding worth acting on, and it is the rule
`intelligence/performance/performance-model.json` sets. The tool enforces the
floor below it: under five rows it refuses to compare anything, and it will not
call one format better than another with fewer than three posts on it. When a
thinner format is ahead it says **"that is a hint, not a finding"**.

Inherit that rule. Do not overrule it, do not re-rank formats the tool declined
to rank, do not present a two-post lead as a result. If the user wants a verdict
sooner, the answer is post more and run the tool again with the new rows.

## There is no benchmark

Say it plainly, every time: **there is no published good engagement rate for a
niche, and any tool selling you one is selling a guess.** No benchmark here, no
target engagement rate, no comparison against other accounts. The only baseline
that means anything is the user's own last twenty posts. If the user asks "is 4%
good", the answer is: compared to what, on which account, in which niche? Their
own median is the only reference.

## Retention is the question this table cannot answer

**The table has no watch-time column.** Nothing in it says whether anyone
finished the video. Retention comes first in the causal chain: did they watch,
did it land, did it speak, did they stay. The retention graph in Instagram
insights is the only real signal for that first question. **The tool cannot see
it and this skill cannot infer it.** So ask for it rather than guess - the
retention graph of the top and bottom posts, which only the user can read. If
they have it, it changes the recommendation; if they do not, say the
recommendation rests on engagement alone and the hook question is still open.

## The feedback loop

`/ig-audit` diagnoses a specific post by content. `/ig-analytics` reads the set
and says what to change across many posts: the audit is one post and its words,
the analytics is twenty posts and their numbers.

The hand-off runs both ways. Into this skill: a post with its metrics and its
hook line, so the hook can be scored and the row counted. Out of this skill:
the finding goes into `shared/brand-memory/examples/best-content.md` and
`examples/rejected-content.md` with the real numbers attached - what worked,
the format, the engagement rate, the lever that paid. Write them as part of
the output, not a suggestion: a finding that never lands in them is re-derived
from scratch, badly, next time.

## Output

This skill does not produce a report. It produces a decision, and the decision
is a post. One recommendation, not a list of ten. Pick the one that changes the
next post, then hand it to `/ig-reel`, `/ig-caption` or `/ig-plan`. Name which
one and why.

Print this block. The numbers are the user's, read against the user's own posts.

```
ANALYTICS  ·  24 posts  ·  median engagement rate 3.80%  ·  base: reach

WHAT THE NUMBERS SAY
  1. Reel has the best median engagement rate at 4.20% over 11 posts.
  2. Hook score against engagement rate on your own posts: correlation +0.18.
     A higher hook score does not predict more engagement here.
  3. Weakest lever is save at 0.41% per view. Strongest is share at 1.20%.

LEVERS  (per view)
  like 2.10%   comment 0.30%   save 0.41% <-- weakest
  share 1.20% <-- strongest   follow 0.35%

ONE RECOMMENDATION
  Write the hook for the viewer, not for the score. On this account the hook
  score does not predict engagement (r = +0.18), so stop tuning it and fix the
  save lever instead: give each Reel one thing to keep - a number, a template,
  a clause somebody would reuse.

NEXT POST
  Reel, save-led hook: one reusable checklist with three lines, saved for the
  next proposal.
  hand off to: /ig-reel

LOGGED
  best-content.md and rejected-content.md, with the numbers attached.
```

## What this skill does not do

- **It does not reach the account.** No scraping, no automation, no private API; the user hands the numbers over.
- **It does not see retention.** The table has no watch-time column; only the user can read the retention graph.
- **It does not benchmark.** No target rate, no comparison to other accounts, no model of the algorithm.
- **It does not do the audit.** A specific post's content is `/ig-audit`'s job; this skill reads the set.
- **It does not write the post.** It produces the recommendation and hands it over; the user shoots and posts.
**A wrong number in produces a wrong conclusion out.** Before a finding is
trusted, check the row against the user's screen: views, reach and the lever
counts. A transposed digit, or a total where a per-post number belongs, will
produce a confident, well-formatted, wrong answer. Say which rows you checked.

## Files

```
tools/analytics.py                       your own post metrics into the next post
tools/hookscore.py                       the five-property hook panel
intelligence/performance/performance-model.json what each engagement means
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/brand-memory/content-pillars.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```
