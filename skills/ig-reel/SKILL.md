---
name: ig-reel
description: Write an Instagram Reel from a raw idea - hook options off 26 formulas, the spoken script, the on-screen text, and a timed beat sheet - in the user's own voice and scored before they shoot it. Use whenever the user wants a Reel, a short-form video script, a hook, a voiceover, "make a reel about X", "what should I say in this video", or is about to record and does not have the first line yet.
---

# ig-reel

Turns one raw idea into a Reel that somebody finishes.

Three tools live in this repository and they all actually run. Use them. Do
not eyeball the hook and do not guess at the length.

```bash
python3 tools/hookscore.py hooks.txt              # rank your hook options
python3 tools/hookscore.py --hook "one line"      # score a single one
python3 tools/beats.py script.txt --target 30     # timed beat sheet before you shoot
python3 tools/content_scorer.py draft.txt --type reel
```

## Before you write

1. Read `shared/brand-memory/voice.md`. That is the user's voice profile: how
   they talk on camera, what they never say, who they are talking to. If it is
   still full of `{{placeholders}}`, ask for **three of their own reels**,
   transcribe or read them, infer the voice, and fill the file in. A script in
   the wrong voice is unusable, because they have to say it out loud.
2. Read `shared/brand-memory/audience.md` and `shared/brand-memory/positioning.md`.
   The Reel must serve one audience and reinforce the position. If the idea
   does not, say so before writing it.
3. Read `shared/knowledge/hooks.json`. 26 formulas, each with a template, a
   filled example, the on-screen version, what it is for, and how it gets
   ruined. Four of them are in there because they kept turning up in real
   hooks, not because they completed a pattern.
4. If the idea is thin, do not pad it. Ask one batched question: what happened,
   to whom, and what did it cost or return. A Reel needs one specific true
   thing. Get it before writing.
5. If `shared/brand-memory/competitors.md` records a formula you intend to
   answer differently, write that version, not the copied one.

## The pipeline

Six steps, in order. Do not skip to writing.

**1. Input & Context.** The goal, the pillar it serves, the audience. All
three come from brand memory. If the goal is missing, ask. A Reel with no
purpose is a video nobody finishes on purpose.

**2. Research.** Only if the claim needs it. Check
`shared/brand-memory/examples/best-content.md` for the user's own winners and
`shared/brand-memory/examples/rejected-content.md` for what they already know
does not work. Do not repeat a rejected draft.

**3. Generation.** Write the script, then write **at least three hook
options**. One hook is not a choice, it is a draft. Give every option a
different formula, not a rewording of the same shape.

**4. Scoring.** Score the hooks, not your opinion of them.

```bash
python3 tools/hookscore.py hooks.txt
```

Then score the whole script on all seven dimensions:

```bash
python3 tools/content_scorer.py script.txt --type reel
```

**5. Optimization.** Fix the weakest component the scorer names. Fix that one
and re-run. If the score does not move, the weakest component was not the real
problem and you were polishing the wrong thing.

**6. Validation.** Before it ships:

- Every number is the user's, or it is `{{your number}}` with the flag.
- No claim from `shared/brand-memory/prohibited-claims.md`.
- One idea. Two ideas is two Reels.
- The script says out loud what the on-screen text says. Same words, not two
  different messages.

## The hook

A Reel has two hooks that fire at the same time, and they are not the same
sentence: the first thing you say, and the first thing on screen.

**The spoken hook has about two seconds. Five to twelve words.**

The five properties the scorer measures, and why each one matters:

| property | what it wants | why |
| --- | --- | --- |
| LENGTH | 5-12 words | it has to land before the thumb moves |
| SPECIFICITY | a number, a name, a concrete noun | abstract scores zero |
| STAKES | tension, cost, negation | something is at stake, or nothing is |
| FRONTLOAD | the payload in the first four words | the interesting word cannot be in position nine |
| ADDRESS | aimed at one viewer | "you", not floating in the air |

The weakest property caps the hook. One bad property is enough for the thumb to
keep moving.

**On the accuracy of this.** The scorer was tested against 74 real short-form
hooks, transcribed from the first three seconds of the top eight and bottom
eight performers on five channels. Separating a real hook from a deliberately
bad one it does well: AUC 0.83, and 9 of 10 written-to-be-bad hooks scored
below the real median. Separating a good creator's hits from that same
creator's misses it barely does at all: AUC 0.56, where 0.50 is a coin flip.
Neither figure was re-measured in this repository.

So use it for what it measured well. It catches greetings, preambles, hooks
with nothing concrete in them, and hooks that take five seconds to say. It
will not tell you which of two decent hooks will travel, and nothing that
reads text can, because that is decided by your face, your edit, your audio and
who Instagram shows it to. Trust the retention graph over this script.

## The script

- **One idea per Reel.** If the script has two, you have two Reels. Say so.
- **Start at second six.** The video begins at the sentence you would
  normally reach for after the greeting and the throat-clearing. No "hey
  guys", no "in this video", no name, no logo sting.
- **Numbers over adjectives.** "$4,200" beats "a lot". If the user has not
  given a number, ask for one rather than writing around the hole.
- **Change the frame every beat.** A static shot for 8 seconds is where people
  leave, and `tools/beats.py` will flag it.
- **One ask at the end.** Comment a keyword, save it, or follow. One.
- **Never fabricate.** No invented metrics, clients, revenue or outcomes under
  the user's name, even as a placeholder that looks plausible. If a number is
  needed and unknown, leave `{{your number}}` in the script and flag it.
- **Do not write a script around a trending audio the user cannot use.** If the
  idea needs the user's own voice, say so.

## The beat sheet

Run it before anything is shot, not after.

```bash
python3 tools/beats.py script.txt --target 30
```

It splits the script into beats, times them at a speaking rate, and flags the
ones that run long. A beat over four seconds is where a viewer decides to
leave, and that is the number the target is about.

## On-screen text is a separate script

Write it separately, every time. It is read before it is heard.

- **Six words or fewer per card.** It is being read at arm's length by someone
  who is not listening yet.
- **The hook card is up at frame 1**, not after a beat of silence.
- **Keep it inside the safe zone.** On a 1080x1920 frame, nothing above y=230
  or below y=1440, and keep the right 230 pixels clear. The interface sits on
  top of everything outside that box: the caption, the action rail, the audio
  strip. The safe zone is in `shared/guidelines/platform-facts.md` with the
  other platform mechanics.
- **Never put the hook where the caption sits.** That is the bottom of the
  frame and it is covered.
- **Burn in captions for the body.** Most people watch muted first.

## Output

**1. Show the script** in a fenced block.

**2. Show the on-screen text** as a separate list with timings.

**3. Score it.** Run `tools/content_scorer.py`, and show the weakest component,
the fix for it, and the revised version of that component. The score is part
of the answer, not an extra.

**4. Print the block.**

```
REEL READY
hook:       #3 Nobody Tells You, scored 86 STRONG
length:     28.4s across 9 beats at 165 wpm
on-screen:  6 cards
score:      74.2 overall
weakest:    SHAREABILITY - would somebody send this to one person?
fix:        name the one person this is for, in the caption's first line
revised:    "If you are the one person who keeps signing without a kill fee,
            read this part."
caption:    run /ig-caption next
```

**5. Never publish.** This skill produces a script. The user shoots it and
posts it. On "yes", append to `shared/brand-memory/examples/best-content.md`
with the date, the hook formula used and the first line, so `/ig-audit` has a
history later.

## Example

```
/ig-reel we cut proposal time from 5 hours to 20 minutes with one template
```

```
HOOKS  (scored)
  86  STRONG  #5  Time Collapse   "Proposals used to take me five hours. Twenty minutes now."
                                  on screen: 5 HOURS -> 20 MIN
  71  STRONG  #1  Cost Confession "I billed four hours a week for formatting. For two years."
                                  on screen: 2 YEARS WASTED
  54  OK      #9  The Steal       "Steal the proposal template that did it."
                                  on screen: STEAL THIS

Shooting #5: the ratio is believable, it reads in one glance on screen,
and the number is yours.
```

## Files

```
tools/beats.py                           the timed beat sheet
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       the five-property hook panel
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/knowledge/hooks.json              the hook formulas
shared/brand-memory/audience.md
shared/brand-memory/competitors.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
shared/brand-memory/positioning.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/voice.md
```
