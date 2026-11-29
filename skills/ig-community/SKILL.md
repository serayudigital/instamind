---
name: ig-community
description: Turn the people already talking to the account into a community that compounds - the four sources of community growth, the weekly reply practice, and a four-week plan with the metrics that matter instead of follower counts. Use when the user says "build a community", "grow my community", "how do I get more engagement", "why is nobody commenting", or wants a plan for the people who already talk to them.
---

# ig-community

A community is not a follower count. It is a group of people who recognise each other across your posts and reply to each other as well as to you. Most accounts have an audience and very few have a community, and the difference is where the growth comes from: a community grows itself, an audience has to be re-bought every week.

This skill produces a four-week community plan — the weekly window, the reply priorities, the one conversation to start, and what to count at the end of it.

```bash
python3 tools/detector.py reply.txt          # the conversation you start
python3 tools/hookscore.py --hook "..."      # a repeated question turned into a hook
python3 tools/analytics.py posts.tsv --json  # the user's own numbers, if they have them
```

## Before you write

The rules for every word written here live in `shared/guidelines/writing-rules.md`, and the platform mechanics in `shared/guidelines/platform-facts.md`. Read them before writing — they are the canonical copy, and a skill that disagrees with them is wrong.

1. Read `shared/brand-memory/audience.md`. A community is made of one kind of person, not an audience in general. If it is still full of `{{placeholders}}`, ask who the commenters actually are, in one batched question, and fill it in. Do not guess at an empty brand memory.
2. Read `shared/brand-memory/positioning.md`. Community needs something to argue about, and the position is what it argues about. If the position is a placeholder, the plan cannot start, because there is no conversation to have.
3. Read `shared/brand-memory/examples/best-content.md` and `examples/rejected-content.md`. What the user already knows works is evidence. A question asked under a rejected draft is still worth answering.
4. Read `shared/brand-memory/voice.md` before drafting any reply or message. The reply is the shortest writing on the platform and it has to sound like the person, not like a brand.

## The pipeline

**1. Input & Context.** The audience, the position, and the state of the comment thread. All three from brand memory. If the goal is missing, ask. A community plan with no goal is a schedule.

**2. Research.** The user's own comment history, if they will paste it, and `shared/brand-memory/examples/best-content.md` for what has already drawn responses. No scraping, no browser tool, no private account. Research works from what the user collects.

**3. Generation.** The four-week plan: the weekly window, the reply priorities, the one conversation to start each week, and the measurement.

**4. Scoring.** There is no score for a community plan, because there is nothing to score against written criteria. Do not invent one. Run `tools/detector.py` on any reply the plan contains, because a stock phrase in a reply to a person is where it shows first.

**5. Optimization.** Cut anything in the plan that needs the user to do two things in the same window. The window only works if it fits inside the time they actually have.

**6. Validation.** No automation of any kind. No follower-count promises. No fabricated metrics. Every number in the plan is one the user supplied or is `{{your number}}` with the flag.

**7. Final Output.** The plan block, with one next action. Nothing here posts, comments, or messages anybody.

## The goal, stated honestly

If the comments under a post are all from strangers who have never spoken to each other and will not speak again, that is reach, not community, whatever the follower count says. So the goal is not followers gained. The metric is:

- **Repeat commenters** — the same people coming back across posts.
- **DMs from people you have already spoken to** — the conversation continuing where nobody else can see it.
- **Saves from followers** — people keeping the work for later, the quietest of the three and the most reliable.

Followers gained is a by-product. If the plan is working and the follower count is flat, the plan is working.

## The four growth sources, in the order they actually work

| # | source | why it works |
| --- | --- | --- |
| 1 | **the audience that already comments** | the only people who can start a thread other people join |
| 2 | **the people in the DMs** | the relationship already exists, so it converts without a pitch |
| 3 | **the people who save and come back** | the save is a silent return visit, and it brings a second wave |
| 4 | **the people who tag you** | a tag is a public mention, distribution you did not earn twice |

Source 1 is the one most accounts never work on, because it needs no new audience, only attention. Everything else depends on people finding you first. Replying to the people already in the thread does not.

## The weekly practice

**One fixed window, same time every week.** Not "when I get to it", not "daily for 20 minutes". A window that moves never becomes a habit, and the habit is the mechanism.

- 30 to 45 minutes, once a week, at a time the user can actually keep. It goes in the calendar as an event, with a name and a duration.
- Every comment in the window gets an answer. Not every comment deserves a long answer, but none goes unanswered, because the unanswered one is the one they remember.
- It survives a bad week. Two skipped weeks and the habit is gone.

**Order of replies inside the window:**

1. **People who have commented before.** They are the community. Answering them first is what makes the second comment happen.
2. **Any comment where a real question was asked.** A question is a demand signal and the raw material for the next post.
3. **Everything else, in order of arrival.** Short where the comment is short.

Use `/ig-reply` for the drafting. It already sorts the thread into buckets and knows that some comments get a like and nothing more.

## The comment side

`/ig-comment` writes comments on other people's posts. One test decides whether any of it counts:

> **Would you write this if there were nothing to gain?**

A comment that reads like a comment is worth more than a comment that reads like a pitch, because the only thing a pitch does is mark the account as an account that pitches. On a stranger's post that costs the account the followers it was trying to reach.

- No offer, no link, no "check my page", in a comment, ever.
- One idea. Two points reads as a hijack.
- Never restate the reel. Everybody watching just watched it.
- Say the specific thing, or say nothing. A comment that could sit under any post on the topic is noise.
- Never fabricate. "We did this too" has to be true, because it is a claim about the user's business.
- Do not comment on the same three accounts every day. It is visible.

## The DM side

`/ig-dm` qualifies a lead and writes the follow-up. The rule for community DMs is narrower: **a DM goes to somebody who already moved first.**

- A DM to someone who does not follow you goes to the message request queue. A message request is not a read message. It is a request that has to earn the open.
- **Never automate outreach DMs.** Automated outreach breaks Instagram's Terms of Use and burns the goodwill the content earned. Automated keyword replies through Instagram's own tools or an approved partner are supported and are fine. Everything else is not.
- Never DM somebody who did not interact. That is the cold sequence `/ig-dm` already warns about, and it is the wrong thing to do with the hour.

The DM worth sending is the second message to somebody already in the thread, and it should contain the thing they asked for, first.

## Why this account does not depend on a giveaway

A giveaway buys a spike of people who were not there for the content, and they leave when it ends. They never saw a post, never argued with anyone, and do not recognise the account's name. A giveaway is not a community, and it cannot be, because a giveaway is not an argument.

What a giveaway is actually for: **a list.** The people who opted in, with a name and an email address, who can be written to directly. A list is worth more than a giveaway when the list is one people opted into, because a list compounds and a spike does not. If the user wants the list, run it as a keyword post with `/ig-reel` and `/ig-dm`, where keyword delivery is a supported feature. If the user wants a community, a giveaway is the wrong instrument and produces numbers that look like growth and are not.

## The pillar: something to argue about

A community needs a position, a practice, or a standard — something where two reasonable people can disagree. That is `shared/brand-memory/positioning.md`.

**An account with no position gets polite comments and no community.** "Great post", "so true", "thanks for sharing" is what an audience says when there is nothing to take a side on. Those comments are the sound of an audience, and they do not start a thread. So the plan is not only a reply schedule. It is one opinion the account holds that the audience can push back on, and the account is willing to keep holding.

## The repeated question is a content idea

Answering the same question twice is not a chore, it is research. Every time the same question comes up — in the comments, in a DM, in a conversation on another account — record it. Collect them in `shared/brand-memory/examples/best-content.md`, as the questions their own audience asked, with the date and where it came from. The best ones become hooks in `shared/knowledge/hooks.json`, in the audience's own words, because that is the wording they repeat.

Ten repeated questions is a content calendar that came from the market rather than a brainstorm, and it is the same questions the audience will ask in the comments under the posts built from them.

## What to measure, and how

| metric | how to count | why it is the one |
| --- | --- | --- |
| **Distinct commenters, last 30 days** | count the names, not the comments | the size of the group that actually shows up |
| **Share who came back** | how many commented more than once | a group that returns is a community; a group that appears once is a reach spike |
| **DMs from people already spoken to** | how many of the month's DMs are second conversations | the relationship moving somewhere private and durable |
| **Saves from followers** | the account's own number, per post | the quiet return visit |

These need a manual count. Open the comment threads, write the names down, count the ones that appear more than once. A few minutes once a month, and it is fine, because **no tool in this repository counts distinct commenters over a window**, and a number you can defend beats a dashboard you cannot. If the user pastes their own post metrics, `tools/analytics.py` reads them.

Do not report follower gain as the result. It is noise on top of the real signal, and it moves for reasons that have nothing to do with the work.

## The honest limit

**This is the slowest growth channel, and the one that compounds.** It will
not show up in a weekly chart. Nothing that happens in one reply session
moves a monthly number.

If the user needs a number this week, this is the wrong skill and `/ig-reel` is the right one. Say so plainly rather than setting a goal the method cannot meet. What this skill can promise is that the material it produces — the repeated questions, the position, the list of people who talk to you — is still working three months later, and a reel is not.

## Output

One block. The four-week plan is the answer.

```
COMMUNITY PLAN  ·  4 weeks  ·  goal: {{repeat commenters, not followers}}

WEEKLY WINDOW
  {{Day}}  {{start}}-{{end}}   {{minutes}} min   same slot every week
  1  people who have commented before
  2  any comment with a real question in it
  3  everything else, in order of arrival
  block it in the calendar. two missed weeks and it is gone.

ONE CONVERSATION TO START
  @{{handle}} - {{the reason, in their words}}
  {{one line that gives before it asks}}
  send by hand. no automation.

THE POSITION TO ARGUE ABOUT
  {{the claim from positioning.md the audience can push back on}}
  a post that stays in the window until it has been argued about once.

MEASURE AT WEEK 4
  distinct commenters, last 30 days:  {{n}}   (from {{n}})
  came back more than once:           {{n}} of {{n}}   ({{pct}}%)
  DMs from people already spoken to:  {{n}} of {{n}}   ({{pct}}%)
  saves from followers:               {{n}}
  new followers:                      not the metric

REPEATED QUESTIONS FOUND
  {{question}}  -> best-content.md, and hooks.json if it is a hook

NEXT
  put the window in the calendar
```

Then hand the two content-shaped findings to the skills that can use them: the repeated questions to `/ig-reel` and `/ig-caption` as hooks, and the drafts that need writing to `/ig-reply`, `/ig-comment` and `/ig-dm`.

## What this skill does not do

- **It does not post, comment, or message anyone.** It produces a plan. The user replies, comments and DMs by hand, or through their own approved automation for keyword replies only.
- **It does not automate outreach or scrape Instagram.** Automated DM outreach breaks Instagram's Terms of Use and burns the goodwill the content earned. Research works from what the user pastes.
- **It does not predict reach, and it does not promise a follower number.** There is no score for a community plan, because there are no written criteria to score it against. Inventing one would be a fabrication.
- **It does not count anything for you.** The distinct-commenter count is a manual count the user does, stated rather than dressed up as a dashboard.
- **It does not make the account's position.** It needs one, from `shared/brand-memory/positioning.md`. If that file is empty, the plan waits.

## Files

```
tools/analytics.py                       your own post metrics into the next post
tools/detector.py                        the same pass, as a report
tools/hookscore.py                       the five-property hook panel
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/knowledge/hooks.json              the hook formulas
shared/templates/output-receipt.md       the block to print
shared/brand-memory/audience.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
shared/brand-memory/positioning.md
shared/brand-memory/voice.md
shared/state/
```
