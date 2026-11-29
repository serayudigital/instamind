---
name: ig-conversion
description: Optimises a post for conversion - the one ask that continues the path, the keyword, where the link lives, the DM handoff, the offer and the lever to watch, so nothing breaks between the post and the reply. Use when the user says "convert this post", "make this convert", "why isn't anyone buying", "what should the CTA be", or is writing the ask on a post that is supposed to lead somewhere.
---

# ig-conversion

A post that gets watched and a post that gets bought are two different things, and the distance between them is a path. This skill draws that path for one post, finds where it breaks, and rewrites the parts that break it: the ask, where the link lives, the DM opener, the offer, the lever to watch.

```bash
python3 tools/caption_linter.py caption.txt --keywords "client proposals,agency pricing"
python3 tools/content_scorer.py caption.txt --type caption --scores conversion
python3 tools/content_scorer.py draft.txt --type reel
python3 tools/detector.py dm.txt
```

## Before you write

1. Read `shared/brand-memory/products.md`. That is the offer, and the offer is where the path ends. If it is still `{{placeholders}}`, ask for the price, what is included, and who it is for. **Do not invent an offer.** A made-up offer is the one failure this skill cannot catch, because there is no source to check it against.
2. Read `shared/brand-memory/positioning.md`, `shared/brand-memory/audience.md` and `shared/brand-memory/prohibited-claims.md`. The path has to end somewhere the account actually stands, the ask suits one segment rather than everyone, and the prohibited list is part of the conversion rather than a legal appendix.
3. Read the post, its caption and its script. The ask cannot promise something the post did not deliver. Then read `shared/guidelines/writing-rules.md` and `shared/guidelines/platform-facts.md`: the canonical copy. A skill that disagrees with them is wrong.

## The pipeline

**1. Input & Context.** The post, the goal, and where the path should end. All three come from the user. If the goal is "more sales" without naming the offer, ask which offer. "Sell more" is not a target.

**2. Research.** What this account already shipped, from `shared/brand-memory/examples/best-content.md` and `examples/rejected-content.md`. If a previous post did this ask properly, do not rebuild it.

**3. Generation.** The path end to end: post, ask, DM, offer, follow. Name the break at each step where one exists.

**4. Scoring.** `content_scorer.py --scores conversion` and `caption_linter.py`. Conversion has four components: CTA, INTENT, AUDIENCE FIT and PATH. Two are computed and two are reviewed. Compute the two you can, judge the two you cannot, and never report a reviewed score as a measured one.

**5. Optimization.** Fix the break, not the post. If the path breaks between the DM and the offer, rewriting the hook does not help. Fix the weakest component the scorer names and re-run.

**6. Validation.** One ask. One idea. No dead link in the caption. No claim from the prohibited list. No number the user did not supply.

**7. Final Output.** The conversion path block, and nothing else.

## The path

```
post  ->  ask  ->  DM  ->  offer  ->  follow
```

Five steps, and **every one of them is a place the path breaks**. The question at each step is not "did they see it" but "can the next person act on it". The most common break is not a weak post. It is a post whose **ask does not match what the post promised**: a post about pricing that asks for a follow has broken the path at step one, because the viewer came for a number and the ask asked for a subscription. The fix is the ask.

| step | what it needs | how it breaks |
| --- | --- | --- |
| post | one idea, one promise | two ideas, so nobody knows what they would get |
| ask | one ask, matching the promise | asks for a follow when it promised a number |
| DM | the thing, sent first | gates the delivery behind a question |
| offer | price, contents, who it is for | a description with no price and no fit |
| follow | a reason to want more | never says what the account is for |

## One ask, and the right one

One ask per post. Two asks is the same as none, and the linter counts them. But one is not enough either: it has to be the ask that **continues the path**, and each ask continues into a different path.

| ask | what it continues into | use it when |
| --- | --- | --- |
| **comment a keyword** | the DMs. The only ask that opens a conversation | the post is a reference post worth delivering |
| **save this** | nothing yet, and that is the point | the post is reference material, goal is the library |
| **share this** | someone else's feed | the post is true in a way a colleague needs |
| **follow** | the feed, and the next post's audience size | the post proved what the account is for |
| **DM me** | the DMs, directly | the post is about the offer itself |

A save ask is a deliberate choice on a reference post, not a failure. Say so in the block rather than pretending it is a step in a funnel.

**The keyword ask.** One word. Typeable, and sayable out loud in the video, because the caption and the video have to name the same word. `Comment CONTRACT` works. `Comment "the contract guide"` does not, because nobody types that. `Comment below` is a WARN, not a keyword, because it names no word to type.

The linter finds the keyword and names it, and FAILs the draft when the keyword has punctuation, an emoji, or extra words after it. **When it FAILs the keyword**, do not argue with it and do not silence it. Take the word it printed, cut it to one word, and make sure the video says the same one out loud. A keyword the viewer cannot type is an ask that does not exist.

### Where the link lives

**Not in the caption.** Caption bodies are not clickable. A URL in a caption is dead text that says "I do not use this platform". The scorer WARNs on it and the linter warns on it. The link goes in the **bio** (set for this post, not a permanent account link), in the **DM** (sent with the keyword delivery, where it converts), or in the **first comment** where the platform allows it. Say which one in the block. A post that says "link in bio" without the bio set for this post is a break at step two.

## The offer

The end of the path, and it has to be clear to a stranger reading this on a phone in a DM thread. Four things, and if one is missing the path breaks at step four: **what it is**, in the words a customer would use; **what it costs**, the real price from `products.md`; **who it is for**, the one segment, not everybody; and **what happens after they pay**, how and how fast.

If `products.md` is still `{{placeholders}}`, say so and ask for these four. Do not write "our comprehensive solution" and do not guess a price. A price the user did not supply is written as `{{your number}}` and flagged, like any other missing fact.

**The prohibited claims list is a gate here, not background.** The scorer FAILs a draft that trips it and exits non-zero, so the draft does not ship. Conversion copy is where the fabrication pressure is highest, because the job of the copy is to make a number feel real. A plausible invented number is the worst thing this skill can produce, and the easiest to produce by accident.

## The DM handoff

A cold DM goes to the **message request queue**. A message request is not a read message, and it never has been. Treat every cold DM as a request that has to earn the open.

**Never automate outreach DMs.** Automated outreach breaks Instagram's Terms of Use and is the fastest route to a restricted account. The only legitimate automation is Instagram's own keyword reply tool for professional accounts, and only for people who acted first. They act first, then you reply.

`/ig-dm` writes the opener. What makes it earn the open rather than ask for it: they moved first (commented the keyword, answered the poll, replied to the story); the thing is sent first, in message one, with no gate, because a keyword post that then asks "before I send it, what do you do?" is a bait and switch; give before asking, with a number, a template or a name; and one small ask at the end, a question they can answer in four words.

## The story path

A story is not a smaller feed post. The feed is how strangers find you; the story is how the people who already follow you decide whether you are worth buying from. Depth, not reach.

Three conversions a story can do that a feed post cannot: the **link sticker**, the only clickable surface besides the bio, so the offer link belongs there; the **poll**, the cheapest tap there is, which produces volume of response rather than information, so use it to hear "that's me" without asking for anything; and the **question box**, which harvests the exact words people use, and those become the next caption and the next DM opener in the audience's own voice.

So: a story that names a problem, a poll or question box that lets people say "that's me", and a reply to each person who answered. `/ig-story` for the frames, `/ig-dm` for the replies.

## What to measure

From `intelligence/performance/performance-model.json`. The levers are not points on one scale, they are different intents, and the ordering is the whole point.

| lever | what it says | strength |
| --- | --- | --- |
| like | "I saw it." | weakest. Cheap, and easy to get by accident |
| comment | "I have something to say about this." | strong |
| save | "I want this again." | strong |
| share | "Somebody else needs this." | stronger |
| follow | "I want more of this." | strongest, and the only one that changes the next post's audience size |

**A post with high likes and no saves is not converting. It is just being seen.** Nothing in it was worth keeping. The fix is usually specificity: a number, a template, a clause somebody would want to reuse, or a keyword they can actually type. Pick the one lever that matches the ask and watch that one, because a keyword ask is watched with comments and DMs, a follow ask with follows, and a save ask with saves - a save post looks like a failure on every other metric. There is no published benchmark for a good engagement rate in a niche: the baseline is the user's own last twenty posts, compared against each other on the same account over the same period.

## The honest limit

**Content cannot convert a person who does not want the thing.** This skill makes the path unbroken. It cannot make somebody who does not want it want it, and any copy that appears to do that is a fabrication.

This skill does not forecast sales, produce a conversion rate, or invent a denominator. A conversion rate quoted without the denominator is a number invented for a slide, and the denominator is the number of people who saw the post, which nobody controls and which the platform does not report honestly. If the user asks what this post will make, the answer is that nobody can say, and what can be said is which step of the path is broken.

## Output

The conversion path block, and nothing else unless it is asked for.

```
CONVERSION PATH  ·  post: "what a scope clause is worth"  ·  reel

THE PATH
  post       priced scope clause, one number, one idea
  ask        comment KEYWORD  ->  one word, typeable, said aloud in the video
  DM         "here it is: the clause, as promised."  ->  the thing first, no gate
  offer      {{your price}}  ·  {{deliverable 1, 2, 3}}  ·  for {{the one segment}}
  follow     after the delivery, not in this post

BREAK AT
  step 4  offer  -  price and segment are still {{placeholders}} in products.md.
            Asked the user for both. Nothing invented.

LINK LIVES
  bio (set for this post)  ·  not the caption, captions are not clickable

LEVER TO WATCH
  comments and DMs  -  a keyword ask is measured by replies, not by likes

score      conversion 82.5  (CTA 80 measured, PATH 85 measured,
                            INTENT and AUDIENCE FIT reviewed, not computed)
weakest    CTA - one clear next step that matches the post's job
fix        the ask is a comment for a keyword, but it does not say what the
           reader gets. Make the payoff one clause, not a promise.
```

The two reviewed components never appear as the weakest one. The scorer
picks the lowest **computed** component, so a post with a good ask and a
clean path reports CTA, not the intent it could not measure. When you judge
intent yourself, put it in the path block above the score, and label it
reviewed.

**Never publish.** This skill produces a path. The user posts, replies and sends.

## What this skill does not do

1. It does not forecast sales, produce a conversion rate, or invent a denominator. A path is not a projection.
2. It does not write the caption, the reel or the story. It writes the ask and the path, and hands the caption to `/ig-caption`, the script to `/ig-reel`, the frames to `/ig-story` and the opener to `/ig-dm`.
3. It does not send DMs, reply to comments, or automate anything.
4. It does not invent an offer. If `products.md` is empty, the offer block stays a set of questions to the user.
5. It does not promise that a post will perform. A score is an estimate against written criteria in `intelligence/scoring/dimensions.json`, not a prediction of what the algorithm will do.

## Files

```
intelligence/performance/performance-model.json what each engagement means
intelligence/scoring/dimensions.json     the scoring spec, editable
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/prohibited-claims.md
skills/ig-caption/SKILL.md
skills/ig-dm/SKILL.md
skills/ig-reel/SKILL.md
skills/ig-story/SKILL.md
```
