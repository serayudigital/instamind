---
name: ig-experiment
description: Design and read a single-variable test on Instagram - one hook, one format, one ask or one idea against a matched control - with the metric, the sample size and the decision rule fixed before anything is posted, and the result written back to the hook bank. Use when the user asks "what should I test", "should I try a different hook", "which version worked better", "A/B test my reel", or wants to know whether to keep a format or drop it.
---

# ig-experiment

Instagram cannot A/B test for you, so a test has to be built by hand: one
variable, one control that matches it, one metric, one decision rule written
down before the result is known. This skill produces an experiment card, and
then produces the answer afterwards - including the answer when it is a tie.

```bash
python3 tools/hookscore.py --hook "one line"      # score one hook
python3 tools/hookscore.py hooks.txt              # rank both variants
python3 tools/analytics.py posts.tsv --json       # the account's own posts
```

## Before you write

1. Read the hook bank. Template `shared/templates/hook-bank.md`, live copy
   `shared/state/hook-bank.md`. It records what has already been tried, and a
   variant already in it is not a new test.
2. Read `shared/brand-memory/examples/best-content.md` and
   `rejected-content.md`: a hook that already lost does not get a second test.
   Then read `content-pillars.md` and `positioning.md`, so the variable serves a pillar.
3. Read `shared/guidelines/writing-rules.md` and `platform-facts.md` - the
   canonical copy of the rules and the mechanics. A skill that disagrees with
   them is wrong.
4. If brand memory is still `{{placeholders}}`, ask one batched question for
   the three numbers a test needs: median views per format, follower count,
   and whether two versions can go out in the same week. Do not invent them.

## The pipeline

**1. Input & Context.** The variable, the pillar it serves, and the account's own baseline from `tools/analytics.py`, not a benchmark.
**2. Research.** The hook bank and the won/lost lists. What has been tried already is the research. Nothing is scraped.
**3. Generation.** Two variants of one thing, one body held constant: write the body once, then change only the first line.
**4. Scoring.** Score the variants, not your opinion of them, with `python3 tools/hookscore.py --hook "one line"`.
**5. Optimization.** Fix the weakest property the scorer names. If the score does not move, the score was not the reason.
**6. Validation.** One variable, the metric matches it, the control matches everything else, the decision rule and the tie case written in advance.
**7. Final Output.** The card, then the result and the ledger.

## One variable, or it is not a test

**Everything else identical.** Same day of the week. Same time. Same
format. Same length. Same on-screen text apart from the hook card. Same
caption body. Same ask. Same audio. Same filming conditions. Same reply
behaviour afterwards.

Changing two things at once gives you a result you cannot read. The two
variants win or lose for reasons you have mixed together, and the only
honest move afterwards is to throw the result away. This is the most
common way people run "tests" on Instagram, and it is why most of them
learn nothing: two different posts went out, they were compared on views,
and the difference was attributed to whatever the poster already believed.

## What is worth testing, in order

| order | variable | why it sits here |
| --- | --- | --- |
| 1 | **the hook** | cheapest to change, measurable in seconds, and it decides whether the rest of the post is ever seen |
| 2 | **the format** | reel against carousel against image, holding the idea and the ask constant |
| 3 | **the ask** | comment keyword against save against DM, with the body identical |
| 4 | **the idea itself** | last, because it is the most expensive to produce and the hardest to hold constant |

Idea tests come last for two reasons: a new idea needs a new body, so
holding everything else constant means writing the whole post twice, and an
idea change also moves the audience, the timing and the topic. The closer
you get to a fresh idea, the more of the account's own history you are
testing by accident.

## Hook tests

Two hooks. One body. The body is written once and only the first line
changes. That is the whole method, and writing the body once is the only
honest way to keep it constant - rewriting it by hand per variant means
the two versions differ in ways you will not notice and cannot control.

**What the scorer is good for, and what it is not.** It was measured at
AUC 0.83 separating real hooks from deliberately bad ones, and AUC 0.56
separating a creator's hits from that same creator's misses, where 0.50 is
a coin flip. So it is a filter for the obviously bad - it catches
greetings, preambles, hooks with nothing concrete in them and hooks that
take five seconds to say. It is close to useless as a tiebreaker between
two good hooks, and using it as one is how people convince themselves of
a winner the data does not support. If the score picks the variant for
you, the result is a score, not a winner.

## How long to run

A test needs enough views on **each** side for the difference to mean
something. A test that ran on 400 views total tells you nothing at all,
no matter how different the two numbers looked.

The number of views needed depends on the size of the difference you are
trying to detect, which is why nobody can hand you a fixed number. A
large difference shows up in a small sample; a small one needs thousands,
and sometimes the account will never produce thousands of one variant. So
keep running until both sides have enough views to be worth comparing. And
if you cannot say whether they have, they have not.

## Reading the result

The metric depends on the variable: comparing a hook test on likes is
comparing the wrong number.

| variable tested | the metric | why |
| --- | --- | --- |
| hook | hold rate at 3s, and average watch time | did the first seconds keep people |
| format | reach per view | did the same idea travel further in a different container |
| ask | comments or DMs per thousand views | did the ask convert the attention it got |
| idea | saves | did the idea earn something worth keeping |

Put both variants' rows into one `posts.tsv` and let the tool do the
arithmetic on the user's own numbers: `python3 tools/analytics.py posts.tsv
--json`. The columns it wants are `post_id`, `date`, `format`, `hook`,
`views`, `reach`, `likes`, `comments`, `saves`, `shares`, `follows`. Only
views and the hook are required.

## The tie

**This is the important part.** When the difference lands inside the
noise, the correct result is that it was a tie. Call it a tie. Write it
down as a tie in the hook bank.

Then keep a winner, because you still have to post next week. Break the
tie on something the data does not contain, and choose the rule before you
see the numbers: the variant that was cheaper to make, or the one you can
say out loud without wincing, or the one that fits the format the account
is trying to build.

And **do not declare a winner from a tie**. A tie does not mean the two
are equal, and it does not mean the first one was better. It means the
test could not separate them at this sample size, and the honest sentence
is "I could not tell these apart yet". Writing that down is what stops
the same unreadable test being run again next month.

## The ledger

The hook bank is the record of what has been tried. Every test writes to
it when it starts and again when it ends: the variable, the two variants,
the metric, the numbers, and the verdict - win, loss or tie.

**An untested idea that has been posted is not a hypothesis.** It is a
post that happened. The hook bank stops the account from testing the same
thing twice, and the lost list is worth more than the won list, because it
is the one that prevents a repeat mistake.

## What is not an experiment

Two different things posted and called a test. The same thing posted
twice at different times, which measures the day. The format and the hook
changed at once. Two posts that ran against different audiences,
promotion, or weeks. A winner declared from a tie.

## The honest limit

**On an account with a small audience, most experiments produce ties.**
That is a fact about the account, not a failure of the test. No amount of
method fixes an audience that cannot produce a separable sample.

When that is the case, the correct output of this skill is: *not enough
audience to test this yet - keep posting and keep the hook bank*. Say that
and stop. A tie on 300 views is information about the account's size, and
the right response is more posts, not a stronger claim.

## Output

The experiment card, printed before anything is posted. Every field filled.

```
EXPERIMENT CARD
variable:    hook
body:        fixed - proposal template walkthrough, 27s, 8 on-screen cards
held:        format reel, Tue 19:30, same 8 cards, same caption body,
             same ask (save), same audio, same reply window
variant A:   "$18,000 is what one missing clause cost me."    hookscore 71
variant B:   "Nobody tells you your first 30 reels flop."      hookscore 79
metric:      hold rate at 3s, then average watch time
sample:      both sides need views before comparison - run until
             neither side can be called thin
decision:    A wins if its hold rate at 3s is higher by more than
             the run-to-run swing in the account's own last 10 reels
on a tie:    keep the variant that was cheaper to make; record it as
             a tie, not a win
ledger:      shared/state/hook-bank.md, row written on start and on result
```

When the test is over, print the result the same way: the same fields,
with the numbers filled in for both variants, the verdict word - win, loss
or tie - and the ledger row. On a tie the verdict word is `tie`, and no
winner is named. Nothing is posted; the user publishes both variants.

## What this skill does not do

- It does not post anything, schedule anything, or touch the account.
- It does not declare a winner from a tie, and it does not present a hook score as a performance prediction: the score is an estimate against written criteria, and at AUC 0.56 on hits versus misses it is close to a coin flip for exactly the question a test asks.
- It does not invent metrics. Every number in the card comes from the user, and an unknown is written `{{your number}}` and flagged.
- It does not scrape, automate, or access a private account. The baseline is the user's own posts, supplied by them.
- It does not promise growth. A test tells you which of two versions to keep, not what the account will become.

## Files

```
shared/templates/hook-bank.md               the ledger - won, lost, working
shared/guidelines/writing-rules.md           the rules for every word
shared/guidelines/platform-facts.md          the platform mechanics
shared/brand-memory/examples/best-content.md what already worked
shared/brand-memory/examples/rejected-content.md  what already lost
shared/brand-memory/content-pillars.md       what the test has to serve
shared/brand-memory/positioning.md           whether the variant is drift
shared/knowledge/hooks.json                  26 formulas, for two shapes
intelligence/hooks/hook-patterns.json        which kind of hook this needs
tools/hookscore.py                           the five-property hook panel
tools/analytics.py                           your own post metrics, compared
```
