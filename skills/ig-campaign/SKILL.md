---
name: ig-campaign
description: Plan a multi-post Instagram campaign - one argument told across several posts, with a spine every post serves, a post-by-post sequence, and a payoff at the end - in the user's own voice and grounded in their own proof. Use when the user says "plan a campaign", "I want to run a series", "what should my campaign be about", "launch a campaign", or wants several posts that work together instead of five unrelated ones.
---

# ig-campaign

A campaign is not a run of posts. It is one argument told across several posts, with a payoff at the end that only makes sense because of the posts before it. Five unrelated posts over two weeks is the most common failure on Instagram and it is not a campaign: they accumulate nothing, each starts from zero, and the audience is convinced five separate times.

This skill produces the spine, the sequence, the payoff and the risk line. It does not produce a calendar. `/ig-plan` builds the calendar - which day, which format slot, which pillar mix. A campaign is one argument placed into the plan's slots; the plan does not lose its pillar mix because of it, and the campaign does not lose its sequence because a post landed on a Tuesday.

## Before you write

The rules for every word written here live in `shared/guidelines/writing-rules.md`, and the platform mechanics in `shared/guidelines/platform-facts.md`. Read them before writing - they are the canonical copy. A skill disagreeing with them is wrong.

1. Read `shared/brand-memory/positioning.md` and `audience.md`. A campaign concentrates the account's attention on one idea, so that idea has to sit inside the position, and the spine is a sentence about one person's problem. If it names "business owners" instead of a person, it is a theme.
2. Read `shared/brand-memory/content-pillars.md`. The campaign serves exactly one pillar across its length; a sequence that drifts into a second pillar has become two campaigns. Then `shared/brand-memory/products.md` for the offer, the price and the objections - the payoff hands over something the user actually sells.
3. Read `shared/brand-memory/examples/best-content.md` and `examples/rejected-content.md`. Do not run a campaign whose central argument is a shape already recorded there as a rejection. If brand memory is still full of `{{placeholders}}`, ask for one thing that makes a spine possible: a specific thing that happened, with a number attached, and what it cost or returned. Never guess at an empty brand memory.

## The pipeline

**1. Input & Context.** The goal of the campaign (what should be true of the audience after the last post), the audience, the pillar, the offer. All four come from brand memory. If the goal is missing, ask.

**2. Research.** What is working in the niche, from the user's own collected reels, and what the user already knows does not work.

```bash
python3 tools/swipe.py captured.tsv --out shared/state/swipe.md
```

Then read `shared/brand-memory/examples/rejected-content.md`, so the campaign does not run the argument the user already knows does not work.

**3. Generation.** Write the spine first, in one sentence. Then the sequence: four to seven posts, each with one job in the argument, one format, one ask. Then draft each post through the matching skill - `/ig-reel` for the hero, `/ig-carousel` for the supporting posts, `/ig-caption` for the caption posts.

**4. Scoring.** Score the hero's hook on its own and the posts against the seven dimensions.

```bash
python3 tools/hookscore.py hooks.txt
python3 tools/content_scorer.py draft.txt --type reel --keywords "term one,term two"
python3 tools/caption_linter.py caption.txt --keywords "client proposals,agency pricing"
```

**5. Optimization.** Fix the weakest component the scorer names, one at a time, across the sequence. If the hero's hook is weak, the hero is weak; fixing the supporting carousel does not rescue it.

**6. Validation.** Every number is the user's, or `{{your number}}` with the flag. No claim from `shared/brand-memory/prohibited-claims.md`. One idea per post and one ask per post, still. The spine is unchanged in every post.

**7. Final Output.** The spine, the sequence, the payoff, the risk line.

## The spine

**One sentence. Every post in the campaign serves it.** If the spine needs two sentences, it is two campaigns, and you should plan two campaigns rather than one blurry one.

A spine is not a theme. "Content marketing" is a theme. "Most agencies send a proposal that takes three hours to read and gives the client no way to say no" is a spine. The spine takes one of three shapes:

| shape | what it looks like | what the sequence does |
| --- | --- | --- |
| **A problem and its sequence of costs** | a cost the audience already pays and has not named | names the cost, prices it, shows the method, collects it back |
| **A standard the audience is held to** | a rule you never bend and they keep failing | states the standard, applies it, shows it paid |
| **A before-and-after with the steps revealed** | "five hours of proposal writing became twenty minutes, here are the three steps" | shows the before, shows each step, shows the after |

**The shape has to be something the user has actually lived.** A spine about a problem they have read about is a plan for a post. A spine about a problem they paid for is a plan for a campaign. If you cannot name the event, the number and the date behind the spine, ask for them, or pick a different argument the user has material for. Then read the spine to someone who has seen none of the posts: if they cannot say what the campaign is arguing after one sentence, it is still a theme.

## The sequence

**Four to seven posts, over two to three weeks.** Fewer than four and there is nothing to accumulate. More than seven and the audience has forgotten the opening by the time the payoff lands.

Each post gets **one job in the argument**, and only one:

| post | role and job | format | what it must not do |
| --- | --- | --- | --- |
| **1** | hero - open the problem, the cost in the audience's words | usually a Reel | solve it |
| **2** | proof - the claim is real, with the real number. This is also the test post | Reel | open a second problem |
| **3** | support - show the method, the steps, the template | carousel or caption | ask for anything |
| **4** | support - handle the one objection that stops the buy | carousel or caption | introduce new claims |
| **5** | payoff - hand over the thing, make the one ask | Reel or carousel | add a second ask |

The formats are not interchangeable. The **proof post** is the one that makes the campaign believable, and it is the one people skip: without it the sequence is an argument from someone who has not been through it. The proof post is where the spine stops being a claim and becomes a fact. If the user has no result to show, the campaign cannot be run as a spine yet - find the result or change the spine to something they can show.

Every post still obeys the one-idea rule and the one-ask rule. **A campaign does not relax them.** Each post has to survive being judged on its own.

## The payoff, the ask, and the bridge

**What the audience gets at the end**, and **the ask**. Two things, and they are one thing: the payoff is what they get, the ask is what they do next.

**One ask across the whole campaign**, and it is the one the campaign earns. If the ask is "comment REVIEW", the payoff post hands over the review template, and no post before it asks for anything else. Asking at post one is asking before the campaign has paid for the ask, and it is the most common reason a campaign reads as a sales run. The payoff must be real and must already exist - otherwise the campaign is a promise about something that has not been made.

**The bridge between posts.** Each post has to be understandable to someone who saw the last one, and still work for someone who saw none of them. Two things make that true. First, **every post restates the problem in one line** - not the last post, not a recap, the problem in the audience's words once at the top, so someone arriving at post four cold gets it and someone who saw post one gets it again. Second, **the spine does not change**: same sentence, same claim, same promise in every post. A sequence that re-argues the spine differently in each post is five campaigns. The restatement is not the post's job.

## The pacing and the risk

**The sequence holds because each post depends on the argument, not on the calendar.** If the user misses a day, the posts do not slip out of order and the campaign does not collapse. Post four tomorrow instead of Wednesday is fine. Post four three weeks after post three is not - the argument has a gap in it that the audience can feel.

**If posts have to be dropped, drop the supporting posts first.** The ones that cannot be dropped are the proof post and the payoff post: without the proof the campaign is a claim, without the payoff it is a rant. The hero post carries the whole argument, so if only one post can survive, it is the hero. Do not compress five posts into two to keep a schedule - a campaign that fires all at once has no repetition, which was the reason for running it.

**A campaign concentrates the account's attention on one idea. If the idea is wrong, five posts are wrong instead of one.** That is the real cost, and it is worth more than the upside. The mitigation is the **test post**: the second post is the one that tells you whether to continue, because by then the audience has seen the problem and has shown whether they care.

**Decide in advance what you will do if the test post does not land.** Write that decision into the plan, before the first post goes out, while nothing has been invested and nobody is disappointed. The usual rule: if the test post does not reach the account's own median for its format, stop the sequence, keep the pillar alive with normal posting, and take the argument back to a later window with a different hook.

## Output

Print the spine, the sequence, the payoff and the risk line. The receipt block is last, in the format in `shared/templates/output-receipt.md`.

```
CAMPAIGN  ·  5 posts  ·  3 weeks  ·  pillar: {{pillar}}

SPINE
  {{one sentence every post serves}}

SEQUENCE
  #  DAY  JOB               FORMAT    ASK              HOOK
  1  Tue  open the problem  Reel      -               {{hook line}}
  2  Fri  prove it (test)   Reel      -               {{hook line}}
  3  Tue  show the method   Carousel  -               {{hook line}}
  4  Fri  handle objection  Caption   -               {{hook line}}
  5  Tue  payoff            Carousel  comment REVIEW  {{hook line}}

PAYOFF
  {{what the audience gets}}
  ask: {{one ask}} - and nothing before post 5 asks for anything

RISK
  {{one line: the idea being wrong, and what post 2 failing means}}
  decision made now: {{stop and return to normal posting | continue}}

score:      71.4 overall on the hero
weakest:    SPECIFICITY - the cost is described, not numbered
fix:        put the hours-per-week figure in the hook's first four words
next:       run /ig-reel on the hero post
```

Nothing is posted, scheduled or published. The user runs it.

## What this skill does not do

- **It does not make a calendar.** That is `/ig-plan`. A campaign is placed into the plan's slots; it does not replace the pillar mix.
- **It does not write the posts.** It writes the spine, the sequence, the jobs and the asks. Each post is drafted by `/ig-reel`, `/ig-carousel` or `/ig-caption`, which are better at their formats.
- **It does not invent the proof.** If the user has no result and no number, the proof post is a hole in the campaign and stays a hole until they supply it. Never fabricate one, not even as a plausible placeholder.
- **It does not predict performance.** No score here is a prediction of how the campaign will do. Scores estimate quality against written criteria.
- **It does not create demand.** It gives one idea enough repetitions to be remembered. If the account does not have the reach for the sequence to be seen, the campaign will run quietly. Check the account's own numbers with `/ig-audit` first: if the last thirty posts do not reach past the followers, a campaign multiplies an existing distribution problem instead of solving it.

## Files

```
tools/caption_linter.py                  the caption checks
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       the five-property hook panel
tools/swipe.py                           the ranked research file
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/templates/output-receipt.md       the block to print
shared/brand-memory/audience.md
shared/brand-memory/content-pillars.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/prohibited-claims.md
```
