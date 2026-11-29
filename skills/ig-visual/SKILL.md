---
name: ig-visual
description: Art direction for one post - the shot list, the on-screen text spec, and the frame reference - hung off the beat sheet so the edit has something to cut to. Use when the user says "shot list", "art direction", "what should this look like", "storyboard", "video brief", or is about to record and does not know what to film.
---

# ig-visual

A shooting brief, not a mood board. It takes an idea that already has a script or a beat
sheet and turns it into three things a person can act on: the shot list, the on-screen text
spec, and the frame reference. It does not write the words. `/ig-reel` does that.

```bash
python3 tools/beats.py script.txt --target 30     # the beat sheet the shots hang on
python3 tools/hookscore.py --hook "one line"      # the spoken hook, scored
python3 tools/content_scorer.py script.txt --type reel
```

## Before you write

1. Read `shared/guidelines/platform-facts.md` and `shared/guidelines/writing-rules.md`.
   They are the canonical copy. A skill disagreeing with them is wrong.
2. Read `shared/brand-memory/visual-guidelines.md`. Palette, type, texture, recurring
   motif, what is off-limits. If it is still `{{placeholders}}`, do not invent a palette for
   them. Ask for **three of their own posts they liked visually**, read them, infer the
   palette, the type and the framing habit from what they published, and fill the file in.
   A palette you made up for them quietly overwrites the one they already have.
3. Read `shared/brand-memory/voice.md`, `audience.md` and `content-pillars.md`. A shot list
   is aimed at one viewer, and serves one pillar.
4. If there is no script yet, send it to `/ig-reel` first and come back. A shot list for an
   idea with no beats is a list of pretty pictures.

## The pipeline

**1. Input & Context.** The goal, the pillar, the audience, the format and the beat sheet.
The first three come from brand memory. If the goal is missing, ask for it once, batched.

**2. Research.** Check `shared/brand-memory/examples/best-content.md` for their winners and `examples/rejected-content.md` for structures they know do not work.

**3. Generation.** The shot list first, one row per beat. Then the on-screen text cards, then the frame reference.

**4. Scoring.** Score the spoken hook and the script, not your opinion of the visuals. `python3 tools/hookscore.py --hook "one line"`, then `content_scorer.py script.txt --type reel`.

**5. Optimization.** Fix the weakest component the scorer names, and re-run. If the score does not move, that component was not the real problem.

**6. Validation.** Every number is theirs, or it is `{{your number}}` and it is flagged. No claim from `shared/brand-memory/prohibited-claims.md`. One idea, one ask, every text card inside the safe zone, and the shot count matching the beat count.

**7. Final Output.** The receipt.

## The shot list

**A shot is a beat.** `python3 tools/beats.py script.txt --target 30` splits the script into
beats and times them. A beat over four seconds is where a viewer decides to leave. If the
shot list has nine rows and the beat sheet has seven, you are shooting a different video
than the one that was written. The shot list is the beat sheet with a frame attached.

| beat | what happens on screen | framing | hold |
| --- | --- | --- | --- |
| 1 | the hook lands, the number is on screen | talking head | 1.8s |

- **Beat** is the number from the beat sheet, not a made-up count. **Framing** is one of the seven in the table below.
- **What happens on screen** is an action in the frame, not a topic. "The contract opens to
  clause four" is an action. "Contracts" is a topic.
- **Hold** is the beat's length in seconds. If a line needs longer than its beat, change
  what is on screen inside it rather than stretching the shot. A static frame for eight
  seconds is where the viewer leaves: if one row covers eight seconds with nothing
  changing, that row is two shots.

## Framing vocabulary

Seven terms, in plain words. What each is good for, and what it costs.

| framing | what it is | good for | what it costs to shoot |
| --- | --- | --- | --- |
| **Talking head** | Camera on the person, chest up, facing the lens | Hooks, opinions, anything that needs trust | Needs a person, decent light, one setup. The easiest to shoot boringly |
| **Over-the-shoulder** | Camera behind one shoulder, looking at the screen or the page | "Look at this" moments, showing somebody doing the work | Needs a second person, or a good angle over your own shoulder |
| **Screen recording** | The screen itself, no camera | Software walkthroughs, a spreadsheet, a dashboard | Costs nothing but attention. A flat screen needs a card, a zoom or a cursor move to feel alive |
| **B-roll cutaway** | A shot of the thing, not the person | A hand writing, a machine, a room, the clock | Cheap and fast to gather. Worthless if it is not about the beat it covers |
| **Desk top-down** | Camera pointing down at a surface | Writing, sketching, laying out objects, a template | Needs a mount and a clear surface. The framing is fixed, so everything in frame matters |
| **Whiteboard** | Handwriting or drawing on a board | Structure, frameworks, "here is the shape of it" | Reads as dated if it is not the account's look, and the handwriting has to be legible on a phone |
| **Static product shot** | The object alone, well lit | Showing the thing itself, a before and after | Needs light and a surface. Looks like an advert if there is no person in the video |

Do not invent camera jargon. If a term is not in this table, describe the frame in words the person can picture: what is in it, and where it sits.

## The on-screen text spec

A card per card. Three fields each.

| # | words | on at | off at |
| --- | --- | --- | --- |
| 1 | 5 HOURS -> 20 MIN | 0:00 | 0:03 |

- **Six words or fewer per card.** It is read at arm's length by somebody who is not
  listening yet.
- **A card has an entry and an exit.** "Appears here" and "stays on screen" are not a spec.
  The editor needs to know when it leaves.
- **The on-screen hook is a different sentence from the spoken hook.** Shorter and blunter,
  usually the number or the name on its own. The spoken hook carries the argument, in five
  to twelve words. They are siblings, not duplicates. `/ig-reel` writes the spoken one;
  this skill writes the other.
- **The hook card is up at frame 1**, not after a beat of silence.
- **On-screen text is not indexed by Instagram search.** A keyword that only appears on
  screen is a keyword nobody can find you by. The search phrase goes in the caption.
- **Burn in captions for the body.** Most people watch muted first, and a muted video with
  no text is a video nobody finishes. But the burned-in captions do **not** go at the
  bottom of the frame, where the caption and the action rail sit. Put them in the middle
  band, inside the safe zone.

## The safe zone

On a 1080x1920 frame: keep below y=230, keep above y=1440, keep the right 230 pixels
clear. The interface sits on top of everything outside that box: the caption, the action
rail, the audio strip. The bottom of the frame, where the caption goes, is covered.

**This is not a style preference.** A well-composed frame with its text under the caption
is a frame with no text. Check every row of the shot list and every text card against the
box before the shoot, not in the edit.

## Pattern interrupts

From `intelligence/retention/retention-patterns.json`, a pattern interrupt is "something
changes that the viewer did not expect - a cut, a face, a number, a volume drop, a prop."

Count the changes in the shot list. A cut to a new framing is one. A number appearing on
screen is one. A face entering the frame is one. A prop landing is one. A drop in volume
is one. A Reel with no visual change for eight seconds is where the swipe starts: one
framing for eight seconds is a paragraph of video. Two ways to kill the device, both in
the file: interrupting every second, which reads as nervous and spends the change before
it lands, and one change at the start and then nothing.
## The frame reference

Read `shared/brand-memory/visual-guidelines.md` and carry four things into the brief:
**palette** (background, text colour, accent, and the accent is what the eye goes to
first, so it is not for decoration); **type** (one family for the cover and the cards, at a
size legible on a phone in motion, and the file's own rule is that if it does not fit in
about seven words, cut it); **texture and recurring motif** (the surface, the framing habit
that appears in every post, and if there is one it goes in frame 1 and on the cover); and
**what is off-limits** (the prohibited colours, the styles the account does not use, the
logo placement rules). If the file is still `{{placeholders}}`, fill it in from three of
their own posts they liked visually, and do not invent a brand palette for them.

**The grid is the same rules.** The cover frame, the caption card, the pinned post and the
carousel slides are held to the same palette, type and motif. A carousel's slides have to
read as a set from the grid thumbnail, because the grid is where the account is judged
before any caption is read. Look at the last nine posts as a grid before publishing. If it
does not look like one account, `visual-guidelines.md` is stale.

## The honest limit

Art direction does not make a post work. A beautiful frame with nothing in it does not get
watched twice. The visual brief serves the idea, and if the idea is not there, no camera
angle saves it. When the script is thin, send it back to `/ig-reel` rather than dressing
it up in coverage.

## Output

Print the brief in one fenced block, then the receipt.

```
VISUAL BRIEF  ·  9 shots  ·  28.4s  ·  3 text cards

SHOT LIST
  beat  on screen                  framing           hold
  1     the number lands on screen  talking head      1.8s
  2     the old proposal on screen  screen recording  3.1s
  9     the ask, on screen          desk top-down     2.4s

ON-SCREEN TEXT
  1  "5 HOURS -> 20 MIN"   on 0:00   off 0:03
  2  "THE CLAUSE"          on 0:04   off 0:09
  3  "COMMENT TEMPLATE"    on 0:26   off 0:28

FRAME REFERENCE
  palette {{from visual-guidelines.md}}   type {{one family}}
  motif {{the recurring thing}}           off-limits {{from the file}}

SAFE ZONE  ·  1080x1920
  top below y=230 OK   bottom above y=1440 OK   right 230px clear OK
  captions burned in at mid-frame, not in the caption strip

VISUAL READY
goal:       {{the goal from stage one}}
length:     28.4s across 9 beats at 165 wpm
changes:    7 visual changes, longest static run 3.1s
score:      74.2 overall
weakest:    PACING - one shot holds longer than its beat
fix:        split beat 5 into two rows, second row is the desk shot
revised:    "5  the clause on screen | screen recording | 2.0s
             6  the clause highlighted | desk top-down   | 1.9s"
next:       shoot it
```

Never publish. This skill produces a brief. The user shoots it.

## What this skill does not do

- It does not write the script, the hook or the caption. `/ig-reel` and `/ig-caption` do that.
- It does not predict retention. The devices in `intelligence/retention/retention-patterns.json`
  are checks you can run on a draft, and a score estimates against written criteria, it does
  not predict reach.
- It does not invent a brand palette, a typeface or a look. If the brand memory is empty, it
  gets filled from the user's own posts or it stays empty.
- It does not shoot, edit, upload or post anything.

## Files

```
tools/beats.py                           the timed beat sheet
tools/content_scorer.py                  the seven-dimension score
tools/hookscore.py                       the five-property hook panel
intelligence/retention/retention-patterns.json what holds a viewer
intelligence/seo/seo-rules.json          where the searchable words go
shared/guidelines/platform-facts.md      caption lengths, hashtag cap, safe zone
shared/guidelines/writing-rules.md       the rules for every word
shared/brand-memory/audience.md
shared/brand-memory/content-pillars.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/voice.md
```
