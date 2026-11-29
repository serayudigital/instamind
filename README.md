<p align="center">
  <img src="assets/instamind.webp" alt="InstaMind — Instagram intelligence &amp; agent skills" width="100%">
</p>

# InstaMind

**Instagram intelligence & agent skills.**

An Instagram content toolkit that scores what it produces. Not a generator
that hands you text — a set of skills that hand you a draft, the scores that
say where it is weak, and the one thing to fix next.

Built by [Serayu Digital](https://github.com/serayudigital).

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/serayudigital)

---

## What makes it different

Three things, and they are the reason this exists rather than another prompt
collection.

### Brand Memory

Eleven files in `shared/brand-memory/` hold who you are, who you talk to,
what you sell, what you may not claim, and what your good posts looked like.

Every skill reads them. The result is that no skill ever asks "who are you
talking to?" twice, and that a reel and the caption under it sound like the
same person.

### The Intelligence Layer

Content is scored on **seven independent dimensions** — Hook, Content,
Retention, Engagement, SEO, Brand, Conversion — each broken into weighted
components.

Every score comes with the weakest component named, a concrete fix for it,
and a revised version of that one component. Not a total number and a shrug.

The criteria live in `intelligence/scoring/dimensions.json` and you can edit
them. The score is only as good as the criteria behind it.

Around that sit five more specs, one per layer — `intelligence/hooks/`,
`intelligence/retention/`, `intelligence/seo/`, `intelligence/trends/` and
`intelligence/performance/`. Each one holds the reasoning for a decision a
skill has to make: what kind of hook this post needs, what holds a viewer
past the first three seconds, where the searchable words have to go, how a
trend decays, and what a save actually means compared to a like.

### It reads your own numbers back

Two tools take the tables you fill in by hand and give them back as a
decision. `analytics.py` reads your post metrics and answers which format
earns the most per view, which lever your content is not pulling, and
whether a higher hook score actually paid off **for you**. `trend_analyzer.py`
ranks the trends you collected against crowding, freshness, momentum and
pillar fit, and names the one worth making.

Neither has a benchmark in it, because there is no published benchmark for a
good engagement rate in your niche. Both compare your rows to each other and
tell you when the sample is too small to conclude anything.

### The Quality Control Pipeline

Seven stages, every time: Input & Context → Research → Generation →
Scoring → Optimization → Validation → Final Output.

The stages with a tool behind them use the tool. The scoring stage is not
optional and the validation stage can fail a draft.

---

## Install

```bash
/plugin marketplace add serayudigital/instamind
/plugin install instamind@serayu-mind
```

Or clone and point Claude Code at it:

```bash
git clone https://github.com/serayudigital/instamind
```

Then set up your brand memory — ten minutes, and it is the difference
between content you shoot and content you rewrite:

```
shared/brand-memory/identity.md
shared/brand-memory/voice.md
shared/brand-memory/audience.md
shared/brand-memory/positioning.md
shared/brand-memory/products.md
shared/brand-memory/competitors.md
shared/brand-memory/content-pillars.md
shared/brand-memory/visual-guidelines.md
shared/brand-memory/prohibited-claims.md
shared/brand-memory/examples/best-content.md
shared/brand-memory/examples/rejected-content.md
```

Every field is a `{{placeholder}}` until you fill it. An unfilled file is
treated as unset rather than guessed at.

---

## The skills

Twenty-four skills: one orchestrator, twenty-three specialists.

### The orchestrator

| Skill | What it does |
| --- | --- |
| `ig-core` | Routes any request to the right specialist, holds the shared context, runs the QC pipeline |

### Content

| Skill | What it does |
| --- | --- |
| `ig-reel` | Script, on-screen text, and a timed beat sheet from one idea |
| `ig-caption` | Caption linted against the feed truncation, with search terms placed |
| `ig-carousel` | Slide sequence with a swipe arc and one idea per slide |
| `ig-story` | Sequence, poll, and link sticker timed to the funnel |
| `ig-repurpose` | One piece of content into the other formats, without repeating itself |
| `ig-visual` | Art direction, shot list, and on-screen text spec |

### Strategy and research

| Skill | What it does |
| --- | --- |
| `ig-plan` | Content calendar with a pillar mix and a reason for every slot |
| `ig-campaign` | Multi-post campaign with a spine and a payoff |
| `ig-viral` | Research from your own collected reels, ranked by outlier multiple |
| `ig-trend` | The five trend types, how fast each decays, and the three questions to ask before jumping on one |
| `ig-competitor` | The account your audience actually treats as the alternative, and the gap you can use |

### Engagement

| Skill | What it does |
| --- | --- |
| `ig-comment` | Comments that read like a person wrote them |
| `ig-reply` | Reply routing by intent and sentiment |
| `ig-dm` | Lead qualification and follow-up sequences |
| `ig-community` | Community growth that does not depend on giveaways |

### Brand and optimization

| Skill | What it does |
| --- | --- |
| `ig-human` | The AI-fingerprint pass — rhythm, structure, and stock phrases |
| `ig-profile` | Profile audit against a weighted rubric |
| `ig-brand` | Brand identity and voice consistency |
| `ig-seo` | Instagram search optimization |
| `ig-conversion` | Post-to-conversion path |
| `ig-audit` | Performance diagnosis and what to fix |
| `ig-analytics` | Numbers in, recommendations out |
| `ig-experiment` | A/B testing hooks, formats and CTAs |

---

## The tools

All local, all Python, no network, no API key. They run on your machine and
the data never leaves it.

```bash
# the seven-dimension score
python3 tools/content_scorer.py draft.txt --type reel --keywords "term one,term two"

# the hook panel, ranked
python3 tools/hookscore.py hooks.txt

# the caption checks
python3 tools/caption_linter.py caption.txt

# the AI-fingerprint pass
python3 tools/humanizer.py draft.txt
python3 tools/detector.py draft.txt

# the timed beat sheet
python3 tools/beats.py script.txt --target 30

# the ranked research file
python3 tools/swipe.py captured.tsv

# your own post metrics, read back
python3 tools/analytics.py posts.tsv

# the trends you collected, ranked
python3 tools/trend_analyzer.py trends.tsv --pillars "education,systems"
```

`content_scorer.py` exits non-zero when a draft trips a FAIL override — an
unfilled placeholder, a prohibited claim, an off-limits word. That makes it
usable as a gate, not just a report.

---

## Tests

```bash
python tests/test_tools.py
```

Forty-six tests over the nine tools and the pack itself: every tool runs,
every skill's frontmatter parses, every `tools/` path a skill names exists,
every `intelligence/` layer has a spec, and the FAIL overrides actually fail.
No dependencies beyond the standard library.

---

## What this will not do

Being straight about the edges matters more than the feature list.

- **It does not predict performance.** Every score estimates quality against
  written criteria. The hook scorer was measured separating real hooks from
  deliberately bad ones at AUC 0.83, and a creator's hits from their own
  misses at AUC 0.56 — where 0.50 is a coin flip. It is good at killing weak
  hooks. It cannot tell you which of two good hooks wins. Nothing that reads
  text can, because that is decided by your face, your edit, your audio, and
  who Instagram shows it to.
- **It does not fabricate.** No invented metrics, clients, revenue, or
  credentials under your name. Not even as a placeholder that looks
  plausible. If a number is needed and you did not supply it, the draft ships
  with `{{your number}}` in it and a flag.
- **It does not scrape Instagram.** No scraping, no automation, no access to
  a private account. The research skills work from reels you collect
  yourself.
- **It does not post.** It produces drafts, scripts and scores. You shoot,
  write, and post.
- **It does not promise a result.** It measures, and it tells you what it
  measured.

---

## Repository layout

```
serayudigital/instamind/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/                      images used by this README
├── skills/                      23 specialists + ig-core as the orchestrator
│   ├── ig-core/                 the orchestrator
│   ├── ig-reel/  ig-caption/  ig-carousel/  ig-story/
│   ├── ig-viral/ ig-plan/  ig-human/  ig-profile/
│   ├── ig-comment/ ig-reply/ ig-dm/ ig-repurpose/ ig-audit/
│   └── ig-competitor/ ig-trend/ ig-seo/ ig-brand/ ig-visual/
│       ig-community/ ig-campaign/ ig-conversion/ ig-experiment/ ig-analytics/
├── intelligence/
│   ├── scoring/                 the scoring spec, editable
│   ├── hooks/                   what kind of hook this post needs
│   ├── retention/               what holds a viewer
│   ├── seo/                     where the searchable words go
│   ├── trends/                  what a trend is and how it decays
│   └── performance/             what each engagement actually means
├── shared/
│   ├── brand-memory/            eleven files, yours to fill
│   ├── knowledge/               hook formulas, AI-slop lexicon, profile rubric
│   ├── guidelines/              platform facts and the writing rules
│   ├── templates/               brief, receipt, hook bank
│   └── state/                   runtime output: swipe, plan, log
├── tools/                       nine Python tools
├── tests/                       one suite, every tool and every skill
└── LICENSE
```

---

## License

MIT. See [LICENSE](LICENSE).

> Developed by Serayu Digital
> Smarter Agents. Better Social Media.
