---
name: ig-plan
description: Build the week on Instagram - what to post, which format, when, and who to engage with. Use when the user says "plan my week", "what should I post", "content calendar", "I have nothing to post about", or wants a posting schedule and an engagement list.
---

# ig-plan

The control room. Everything else in this pack executes; this decides what gets
executed. Run it once a week, on the same day.

## Before you write

The rules for every word written here live in
`shared/guidelines/writing-rules.md`, and the platform mechanics in
`shared/guidelines/platform-facts.md`. Read them before writing — they
are the canonical copy.

1. Read `shared/brand-memory/content-pillars.md`. The plan is the pillar mix,
   not a list of topics. If the mix in the plan does not match the mix in that
   file, the file is wrong.
2. Read `shared/brand-memory/audience.md` and
   `shared/brand-memory/positioning.md`. Every slot must serve the position.
3. Read `shared/brand-memory/examples/best-content.md` and
   `examples/rejected-content.md`. The user's own evidence outranks anything
   written here, including this file.
4. Read `shared/brand-memory/competitors.md` for the formats nobody in the
   niche is doing well.

## Input

If the brand memory is still full of `{{placeholders}}`, ask for four things and
write them into the files:

1. What the user sells, and to whom.
2. The three or four themes they want to be known for.
3. What actually happened this week: a client call, a number, a mistake, a
   thing they built, an argument they had. This is where posts come from.
4. Ten accounts worth being visible to.

## What to post

Four to five posts a week, and at least three of them Reels. Reels are the only
format on Instagram that reliably reaches people who do not follow the account.
Carousels go deep with the people who already do. Stories are daily and are
planned separately.

Mix across the week, never two of the same type back to back:

| type | share | job |
| --- | --- | --- |
| **Proof** | 1 per week | something that happened, with a number. Reel. |
| **Teach** | 1 to 2 per week | one thing the viewer can do today. Reel or carousel. |
| **Opinion** | 1 per week | a position that could lose you followers. Reel. |
| **Story** | 1 per fortnight | a scene with a cost. Reel. |
| **Offer** | 1 per fortnight | what you sell, said plainly, no apology. Carousel or stories. |

For each slot give: the theme, the specific angle from what actually happened
this week, the format, and the hook formula number from
`shared/knowledge/hooks.json`. Not a topic, an angle. "AI" is not a plan. "The
proposal we lost because the draft had an em dash in it" is a Reel.

## The pillar check

Every slot maps to exactly one pillar from `content-pillars.md`. A slot that
does not map is either a new pillar or a distraction, and both need saying
out loud before it goes in the calendar.

## When to post

Post when the user's audience is awake and not at work. For most consumer
audiences that is early evening local time; for a business audience, early
morning.

But say this plainly: **the hour matters far less than the first two seconds.**
Instagram will keep showing a Reel for days if it performs, and will bury a
well-timed one that does not. If the user is optimising posting times before
their hooks work, they are polishing the wrong thing, and you should say so.

Anchor times to the audience's timezone, not the user's, if those differ.

## The engagement round, which is not optional

20 minutes a day, before posting, not after. Build a list of 10:

- **5 reach** - accounts with an audience the user wants, where a good comment
  gets seen. Comment early, before the thread is 200 deep.
- **3 peers** - same size, same field. This is the group that reciprocates.
- **2 buyers** - people who could actually buy. Comment for weeks before any
  DM, and never pitch in a comment.

Hand the list to `/ig-comment`.

## Output

```
WEEK OF SEP 15

MON  engage only  (20 min, list below)
TUE  7:30pm  REEL      PROOF    #5  Time Collapse   - 5hr proposal to 20 min
WED  stories only + engage
THU  7:00pm  CAROUSEL  TEACH    Job B caption       - the 4-slide clause breakdown
FRI  7:30pm  REEL      OPINION  #2  Negative Command - stop doing discovery calls
SAT  -
SUN  6:00pm  REEL      STORY    #21 Mid-Sentence    - the refund email

PILLARS  4 proof, 3 teach, 2 opinion, 1 story - matches the mix
STORIES  every day, 3 to 5 frames, question box on Thursday.

ENGAGE  (5 reach / 3 peers / 2 buyers)
  ...

Say "write Tuesday" and I will draft it.
```

Write the plan to `shared/state/plan.md` so the other skills can read
it. Nothing is scheduled or posted anywhere. This is a plan and the user runs
it.

## Files

```
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/knowledge/hooks.json              the hook formulas
shared/brand-memory/audience.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/positioning.md
```
