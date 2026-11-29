---
name: ig-brand
description: Create and keep the brand identity on an Instagram account - the name field, the bio line, the pinned three, the grid and the way the captions sound - as one system, and audit the last ten posts for drift. Use when the user says "build my brand", "keep my voice consistent", "audit my brand", "why does my feed look like ten different accounts", or wants the whole account to read as one person.
---

# ig-brand

Turns a set of scattered brand files into one account that reads as one person, and keeps it that way as the posts keep coming. It produces the brand files in the order they have to be built, a five-surface audit of the account as it stands, and a drift report on the last ten posts.

```bash
python3 tools/content_scorer.py draft.txt --type caption   # brand dimension
python3 tools/content_scorer.py draft.txt --scores brand   # brand dimension only
python3 tools/detector.py draft.txt                       # machine-fingerprint checks
python3 tools/humanizer.py draft.txt --report             # clean a voice file
```

## Before you write

The rules for every word written here live in `shared/guidelines/writing-rules.md`, and the platform mechanics in `shared/guidelines/platform-facts.md`. Read them before writing - they are the canonical copy, and a skill that disagrees with them is wrong.

1. Read `shared/brand-memory/identity.md`. Who is speaking. Nothing creative in that file, it is the record.
2. Read `shared/brand-memory/voice.md`. How they talk and what they never say.
3. Read `shared/brand-memory/positioning.md`. The position, the three allowed claims, the territory deliberately not claimed.
4. Read `shared/brand-memory/prohibited-claims.md`. Part of the brand, not a legal appendix.
5. Read `shared/brand-memory/visual-guidelines.md` and `shared/brand-memory/content-pillars.md`.

**If any of these are still `{{placeholders}}`, do not guess and do not proceed as if you knew.** Ask for the real material in one batched round: identity is the name, what they do, and one piece of proof; voice is three of their own reels, transcribed or read aloud; positioning is the position sentence and the claims they can back. An empty brand memory filled in by inference is worse than an empty one, because every later skill will obey it wrongly.

## The pipeline

**1. Input & Context.** The account as it is: the profile screenshot, the last ten posts, the brand files as they stand.
**2. Research.** The user's own material, not the internet. Three reels for the voice, ten posts for the drift audit, and `shared/brand-memory/examples/best-content.md` for what already worked.
**3. Generation.** The brand files, in order: identity, voice, positioning, visual rules, examples. Each one written from the previous.
**4. Scoring.** Every draft is scored on the brand dimension before it is called consistent.
**5. Optimization.** Fix the weakest brand component the scorer names, then re-run. If the score does not move, that component was not the problem.
**6. Validation.** No prohibited claim. No unfilled placeholder. Every number is the user's. One audience, one position, one voice.
**7. Final Output.** The audit block: the five surfaces, what each says now, what it should say, and the one thing to fix first.

## The five surfaces

A stranger sees five things before they read a single word of the account. That is the whole surface of a brand on Instagram, and there is nowhere else for it to hide.

1. **The name field.** 30 characters, the bold line, indexed by search.
2. **The bio line.** One line of visible space.
3. **The pinned three.** Three posts at the top of the grid.
4. **The grid.** Nine covers, read top to bottom, three across.
5. **The way the captions sound.** The only one of the five a stranger reads with their own voice in their head.

Everything else - the font, the logo, the colour grade - is decoration on top of these five. `/ig-profile` scores and rewrites the profile screen field by field. This skill decides what the brand *is* and whether the account still holds it. Use both.

## The order of work

Do not start with a tagline. A tagline is the last thing, and the easiest to get wrong because it is the most fun.

**Identity, then voice, then positioning, then the visual rules, then the examples.**

- `identity.md` is **who is speaking**. Name, what they do, for whom, what makes them credible, what they are trying to be known for.
- `positioning.md` is **the position and the allowed claims**. Which territory, which three claims with proof, which territory they refuse.
- `voice.md` is **how they talk and what they never say**.

Identity first because everything else needs a speaker. Positioning second because a voice with no position is a personality. Voice third because voice without a position is a costume. Visual rules fourth because the look supports the words. Examples last, because examples are what you record once the first four are settled.

## Building the voice file from real material

**Derive the voice from what the user actually wrote, not from adjectives.** Three of their own reels, transcribed or read aloud, then infer the rules from what is there. Read them and answer, with evidence from the material:

| what to derive | the question |
| --- | --- |
| Sentence length | how many words, on average, and how much they vary |
| Contractions | always, sometimes, never |
| Emoji | none in captions, one on stories, or a row of them |
| How they open | the first sentence pattern, over and over |
| How they close | the last line pattern, over and over |
| What they never say | the words that never appear in any of the three |
| What they always say | the phrases that appear in all three |

Then write those into `voice.md` in the shape the file already has. The machine-readable lines at the top are read by `tools/content_scorer.py`: `Words I would never say out loud`, `My keyword CTA`, `Pace`. Keep their exact labels.

**A voice file written as "friendly and professional" is worse than an empty one.** Empty means nobody obeys it wrongly. "Friendly and professional" gets obeyed by every skill in the pack and produces content that is friendly, professional, and not the user's. Specific beats kind. "Never opens a caption with a greeting, states the number before the reason, and uses one contraction in three sentences" is a file. "Friendly" is not.

The user's own test is the one in the file: read a draft out loud. If you would not say it that way to a client, the voice is wrong. That catches more than any list of banned words.

## Checking consistency

`tools/detector.py` reports the machine-fingerprint checks on a draft: five signals - BURSTINESS, SPECIFICITY, SLOP DENSITY, FINGERPRINT and VOICE. The last three draw on `shared/knowledge/slop.json` for the words, phrases and structures; the first two are computed from the text alone. It answers "does this read as written by a person", not "does this read as this person". `tools/humanizer.py` is the same pass as a rewrite.

`tools/content_scorer.py` scores the brand dimension against the files. The four components, from `intelligence/scoring/dimensions.json`:

| component | weight | what it means |
| --- | --- | --- |
| VOICE | 0.35 | pace, contractions, register, words used and avoided |
| CONSISTENCY | 0.25 | says the same thing as the last five posts, not a new persona |
| POSITIONING | 0.25 | reinforces the stated position rather than drifting |
| CLAIMS SAFETY | 0.15 | no claim outside the allowed set, no fabricated number |

The scorer computes CLAIMS SAFETY from the text and marks VOICE, CONSISTENCY and POSITIONING as REVIEW rows for you to judge. That is honest, and it means the number alone does not settle the question. Read the whole dimension, not just the score.

**The ceiling rule matters more than the score.** Here is what the scorer actually does, because the spec is stricter than the code:

- a prohibited claim scores the brand dimension **0**
- a word from `never_say` caps it at **40**
- an unfilled `{{placeholder}}` caps it at **30**
- all three, plus a link in the caption body, trip a **FAIL override**, so the tool exits non-zero

A **fabricated metric is not checked by the script.** The scorer cannot tell an invented number from a supplied one - it has no list of the user's facts to compare against - so that override is left to you. Spotting the invented number is the model's job, and it is the one job the tool will not do for you.

## The prohibited claims list is part of the brand

`shared/brand-memory/prohibited-claims.md` is not a legal appendix, and it is not where you put the things you are unsure about. It is the set of claims the account may not make, and it is enforced mechanically.

`tools/content_scorer.py` reads that file and marks a draft containing a listed claim as a **FAIL override** on the Brand Score, and the tool exits non-zero. That exit code is the gate. A draft that trips the list does not ship until the claim is removed or the user gives evidence for it.

The list is written as `claim as it would appear | why it is prohibited`. Only the text before the pipe is matched, verbatim. So write each claim the way it would actually appear in a caption, or the check will not catch it. Everything still in `{{placeholder}}` form is treated as unset and is not checked, which means an unfilled brand memory has no prohibited claims at all. Fill it in before relying on it.

Claims that are not on the list can still be wrong. The file catches what you thought of; it does not catch what you did not.

## The consistency audit

Take the user's last ten posts. Score each one on the brand dimension. Find the ones that drifted.

```bash
python3 tools/content_scorer.py post_07.txt --scores brand
```

Drift has three usual causes, and the fix is different for each.

1. **A different audience.** The post was written for somebody else, or for everybody. Fix the audience, not the wording.
2. **A different goal.** The post was a sale, a hiring post, a personal announcement, a client project. Fix the goal. Not every post can sell.
3. **A different mood that was not the brand's.** The post was written angry, or tired, or celebrating, and the mood became the message. Fix the register.

Say which of the three it is. "This one drifted" is not a finding. "Post 7 is the only one written for a different audience, and it is the only one whose caption voice reads as a different person" is. Ten posts is enough to see a pattern and not enough to be certain about a cause. Say which it is: "three of the last ten drifted, all in the same direction, n=10, worth a look" is honest. Do not claim a cause from three examples.

## The pinned three

The highest-leverage three posts on the account. A pinned post is a profile landing page, and it is the only part of the account a visitor is guaranteed to see. Three slots, three different jobs: **the best proof** (the strongest result, with the number attached), **the clearest explanation of the offer** (what they do, for whom, what changes), and **the best introduction to the person** (who is speaking and why they are worth the next follow). Not the three highest-view posts by accident. A pinned set is chosen for the job it does, and if the same post could fill two slots, it is the wrong post. An unpinned grid shows whatever was posted last, which is a coin flip - and it is the first thing a visitor sees.

## The grid

The profile grid is the first read, and it is read before the caption. Three columns across, top to bottom, so nine posts make one image.

**The grid should look like a deliberate sequence, not a scrapbook.** Do the first nine covers read as one set at thumbnail size; is there a visible pattern — a colour, a type style, a recurring shape — or is each cover a different decision; and does the grid say what the account is about without a single tap. If the covers only work when you tap each one, they do not work as a grid. The visual rules live in `shared/brand-memory/visual-guidelines.md`, and that file is the hand-off to `/ig-visual` for the art direction.

## The honest limit

**Brand consistency is not engagement.** A perfectly consistent account that says nothing anybody wants is consistent and irrelevant.

This work makes the account recognisable. It does not make the content worth reading, it does not make a reel get views, and it does not grow the account. If the user wants more reach, this is the wrong skill and `/ig-audit` or `/ig-plan` is the right one. Say so plainly rather than making a consistency score sound like a growth strategy.

## Output

Print the audit block. One row per surface, what it says now, what it should say, and the one thing to fix first.

```
BRAND AUDIT  ·  @handle  ·  last 10 posts  ·  identity, voice, positioning: filled

SURFACE        NOW                          SHOULD BE                       VERDICT
name field    "Ana"                        "Ana | proposal templates"       weak
bio line      "Freelancer"                 "Proposals for people who hate    weak
                                                 writing them from scratch"
pinned 1      none                         the 4,200-word proposal post     missing
pinned 2      none                         "what I do, in 30 seconds"       missing
pinned 3      none                         "who I am and why I am credible" missing
grid          6 of 9 legible, no pattern   one visible pattern across nine  drifting
caption voice "Hey, excited to share"      number first, no greeting, one   drifting
                                                 contraction in three

DRIFT  ·  last 10 posts
  post 7   brand 40   drifted to a different audience - a client announcement
  post 3   brand 40   drifted to a different goal - a sale post
  2 of 10 drifted, in different directions, n=10

FIX FIRST
  the pinned three. Three slots, three jobs, and nothing is pinned.
  Take the posts from best-content.md, or make them.

GATE
  prohibited claims: 0 in the last 10 posts
  brand score, newest post: 80.0 claims safety; voice, consistency, positioning judged by eye
```

Every row needs a verdict. A row that says "fine" for all five is a useless audit.

## What this skill does not do

- It does not rewrite individual drafts. That is `/ig-human`, the one-draft pass: it strips the machine fingerprint and scores five checks. This skill is the account-wide system. `ig-human` answers "does this sound human", this answers "does this sound like this person, on every post, forever".
- It does not optimise the profile screen field by field. `/ig-profile` scores it out of 100 and rewrites the name field, the bio and the highlights.
- It does not measure performance. `/ig-audit` is the post-mortem on what worked. Drift is a different question, and a drifted post can still have been the best-performing post of the month.
- It does not post, schedule, or change anything on the account. The files are written locally and the user applies them.
- It does not invent a brand. If the brand memory is empty, it stays empty until the user fills it with real material.

## Files

```
shared/brand-memory/identity.md                who is speaking
shared/brand-memory/voice.md                   how they talk, what they never say
shared/brand-memory/positioning.md             the position and the allowed claims
shared/brand-memory/prohibited-claims.md       claims the account may not make
shared/brand-memory/visual-guidelines.md       how it looks, hand-off to /ig-visual
shared/brand-memory/audience.md                who is on the other side
shared/brand-memory/content-pillars.md         what they post about
shared/brand-memory/examples/best-content.md   what worked
shared/brand-memory/examples/rejected-content.md  what did not
shared/guidelines/writing-rules.md             the rules for every word
shared/guidelines/platform-facts.md            caption lengths, hashtag cap, safe zone
shared/knowledge/profile_rubric.json           the profile checks
shared/knowledge/slop.json                     the words that read as AI
intelligence/scoring/dimensions.json           the brand dimension and its weights
tools/content_scorer.py                        the seven-dimension score, exits 1 on a FAIL
tools/detector.py                              the five machine-fingerprint checks
tools/humanizer.py                             the same pass, as a rewrite
```

