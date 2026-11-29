#!/usr/bin/env python3
"""
content_scorer.py - score a draft on the seven InstaMind dimensions and print
what to fix.

What this is:  one scorer that produces the same shape of answer for every
skill. Each of the seven dimensions (Hook, Content, Retention, Engagement, SEO,
Brand, Conversion) returns an overall score, a score and a reason for every
component, the weakest component, and a concrete fix for it. That is the output
contract in intelligence/scoring/dimensions.json, and it is the difference
between a skill that produced text and a skill that produced something you can
evaluate.

What this is NOT:  a view predictor or an algorithm simulator. Every score is
an estimate of quality against written criteria. The criteria are in
intelligence/scoring/dimensions.json and you can edit them. Read the file if you
want to know exactly what a number means.

Two scoring modes:
  - COMPUTED: measured from the text by a local heuristic (Hook mostly, plus
    concrete-detail and structure checks that feed Content).
  - REVIEWED: needs judgement or context the text does not contain (Retention,
    Engagement, Brand, and the audience-fit parts of others). For these the tool
    asks the model to fill in a component score and reports the result in the
    same shape, so the output contract holds either way.

Usage
  python3 content_scorer.py draft.txt
  python3 content_scorer.py draft.txt --type reel --keywords "client contract,freelance pricing"
  python3 content_scorer.py draft.txt --type caption --brand ../shared/brand-memory
  python3 content_scorer.py draft.txt --json
  python3 content_scorer.py draft.txt --scores hook,content   # only these dimensions

Exit code is 0 when no dimension FAILs, 1 otherwise.
"""

import argparse
import json
import os
import re
import statistics
import sys

# Windows consoles default to a legacy code page, which mangles the box
# characters in this output and raises UnicodeEncodeError on some of them.
try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

DIMS_PATH = os.path.join(HERE, "..", "intelligence", "scoring", "dimensions.json")
BRAND_PATH = os.path.join(HERE, "..", "shared", "brand-memory")

try:
    from hookscore import run as score_hook
except Exception:
    score_hook = None

try:
    from caption_linter import analyse as lint_caption
    from caption_linter import find_asks
except Exception:
    lint_caption = None
    find_asks = None

SENT_RE = re.compile(r"[^.!?\n]+[.!?]*")
WORD_RE = re.compile(r"[A-Za-z0-9$%'’-]+")
NUMBER_RE = re.compile(r"\$\s?\d[\d,]*(?:\.\d+)?|\b\d[\d,.]*\b")
PROPER_RE = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}\b")
HASHTAG_RE = re.compile(r"(?:^|\s)(#[A-Za-z0-9_]+)")
LINK_RE = re.compile(r"https?://\S+|\bwww\.\S+")
EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF☀-➿]")
CONCRETE_RE = re.compile(r"\$\s?\d|\b\d[\d,.]*\b|(?<!^)\b[A-Z][a-z]{2,}\b")
FILLER_TAGS = {"#viral", "#fyp", "#explore", "#explorepage", "#foryou", "#foryoupage",
               "#trending", "#instagood", "#love", "#follow", "#like4like", "#reels",
               "#reelsinstagram", "#viralreels", "#instadaily"}
# Placeholders the user has not filled in yet. A draft full of these is a
# template, not a post, and must not score as if it were finished.
PLACEHOLDER_RE = re.compile(r"\{\{[^}]+\}\}")

ASKS = [
    (re.compile(r"(?i)\bcomment (?:the word |\")?[A-Z0-9]{2,}\b"), "comment a keyword"),
    (re.compile(r"(?i)\b(?:in the comments|drop it in the comments|comment below)\b"),
     "comment for the link"),
    (re.compile(r"(?i)\b(?:dm|message) me\b"), "DM me"),
    (re.compile(r"(?i)\bsave (?:this|it)\b"), "save this"),
    (re.compile(r"(?i)\bshare (?:this|it)\b"), "share this"),
    (re.compile(r"(?i)\bfollow (?:me|for)\b"), "follow"),
    (re.compile(r"(?i)\blink in (?:my )?bio\b"), "link in bio"),
    (re.compile(r"(?i)\b(?:swipe|tap) (?:through|left|right|for|to)\b"), "swipe or tap"),
    (re.compile(r"(?i)\btell me\b|\bwhat would you\b|\bwhich one\b"), "answer a question"),
]


def clamp(n):
    return max(0.0, min(100.0, n))


def detect_asks(text):
    """Every call to action in the text, each counted once.

    The linter and the scorer must agree on what an ask is, so this defers
    to the linter's detector when it is available. The local patterns are
    the fallback for a tools/ directory copied on its own.
    """
    if find_asks:
        return find_asks(text)[0]
    return [name for pat, name in ASKS if pat.search(text)]


def words(text):
    return WORD_RE.findall(re.sub(r"(?<=\d),(?=\d)", "", text))


def sentences(text):
    return [s.strip() for s in SENT_RE.findall(text) if len(s.split()) > 2]


def load_dimensions(path=DIMS_PATH):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def _clean(md):
    """Strip markdown emphasis so a bolded label still parses."""
    return re.sub(r"[*_`]+", "", md).strip()


def load_brand(brand_dir=BRAND_PATH):
    """Brand memory is markdown, so read it as text and look for the signal.

    The files are templates the user fills in. Any field left as a
    {{placeholder}} is treated as unset, so an unfilled brand memory never
    silently invents a rule.
    """
    out = {"off_limits": [], "positions": [], "ask": None, "pace": None,
           "never_say": [], "audience": None}
    prohibited = os.path.join(brand_dir, "prohibited-claims.md")
    voice = os.path.join(brand_dir, "voice.md")
    audience = os.path.join(brand_dir, "audience.md")

    if os.path.isfile(prohibited):
        text = open(prohibited, encoding="utf-8").read()
        for line in text.splitlines():
            line = line.strip()
            if line.startswith("- ") and not line.startswith("- [ ]"):
                # "- claim | reason" - only the claim is matched against a draft.
                claim = _clean(line[2:].split("|")[0])
                if claim and "{{" not in claim:
                    out["off_limits"].append(claim)

    if os.path.isfile(voice):
        text = open(voice, encoding="utf-8").read()
        # Single-line match: a heading that repeats the label must not let the
        # pattern run on to a colon several lines below.
        m = re.search(r"words i would never say[^\n:]*:(.+)", text, re.IGNORECASE)
        if m and "{{" not in m.group(1):
            # The whole field is one value: an unfilled {{placeholder}} means
            # the list is unset, not that the first word is real and the rest
            # is a template.
            out["never_say"] = [w for w in (_clean(x).lower() for x in m.group(1).split(","))
                                if w and "{{" not in w]
        m = re.search(r"my keyword cta[^\n:]*:(.+)", text, re.IGNORECASE)
        if m:
            ask = _clean(m.group(1))
            if ask and "{{" not in ask:
                out["ask"] = ask

    if os.path.isfile(audience):
        text = open(audience, encoding="utf-8").read()
        m = re.search(r"who i am talking to[^\n:]*:?\s*(.+)", text, re.IGNORECASE)
        if m:
            aud = _clean(m.group(1))
            if aud and "{{" not in aud:
                out["audience"] = aud
    return out


def placeholder_count(text):
    return len(PLACEHOLDER_RE.findall(text))


def hook_line(text):
    """The part of the draft a viewer sees first.

    For a caption that is the first line, because Instagram truncates there.
    For a script it is the opening line. If the opening line is a long
    paragraph, the hook is its first sentence - the rest is body.
    """
    for line in text.splitlines():
        if line.strip():
            first = line.strip()
            break
    else:
        return text.strip()
    if len(first) <= 140:
        return first
    sents = sentences(first)
    return sents[0] if sents else first[:140]


# ---------------------------------------------------------------- hook

def score_hook_dim(text):
    """The five-property panel, reused from hookscore.py."""
    if score_hook is None:
        return None
    results, overall, verdict, flags = score_hook(hook_line(text))
    comps = {}
    for name, (val, detail) in results.items():
        comps[name.lower()] = {"score": round(val, 1), "detail": detail,
                               "basis": "", "source": "computed"}
    return {
        "dimension": "hook",
        "overall": round(overall, 1),
        "verdict": verdict,
        "components": comps,
        "flags": flags,
        "source": "computed",
    }


# ------------------------------------------------------------- content

def score_content_dim(text):
    """Value, clarity, originality, structure - the parts the text can show."""
    w = words(text)
    sents = sentences(text)
    concrete = len(NUMBER_RE.findall(text)) + len(set(PROPER_RE.findall(text)))
    density = concrete * 100 / max(len(w), 1)

    if not w:
        return {"dimension": "content", "overall": 0, "verdict": "WEAK",
                "components": {}, "source": "computed"}

    value = clamp(density * 12) if concrete else 10.0
    lens = [len(s.split()) for s in sents]
    mean_len = statistics.mean(lens) if lens else 0
    clarity = 100.0 if 6 <= mean_len <= 22 else clamp(100 - abs(mean_len - 14) * 4)
    if len(sents) <= 1 and len(w) > 40:
        clarity = clamp(clarity - 25)

    unique_ratio = len(set(x.lower() for x in w)) / max(len(w), 1)
    originality = clamp(unique_ratio * 100 * 1.1)

    has_shape = bool(re.search(r"(?im)^\s*(hook|stake|body|payoff|loop|cta)\b", text))
    structure = 80.0 if has_shape else 55.0
    if len(sents) >= 3:
        structure += 10
    structure = clamp(structure)

    comps = {
        "value":       {"score": round(value, 1), "source": "computed",
                        "detail": f"{concrete} concrete marker(s), {density:.1f} per 100 words",
                        "basis": "Does the viewer learn something they could not get elsewhere?"},
        "clarity":     {"score": round(clarity, 1), "source": "computed",
                        "detail": f"mean sentence {mean_len:.1f} words across {len(sents)} sentence(s)",
                        "basis": "One idea per beat. Could a stranger repeat it back?"},
        "originality": {"score": round(originality, 1), "source": "computed",
                        "detail": f"{unique_ratio * 100:.0f}% distinct words",
                        "basis": "A position, a specific experience, or a number that is not stock."},
        "structure":   {"score": round(structure, 1), "source": "computed",
                        "detail": "named beat shape found" if has_shape else "no named beat shape found",
                        "basis": "Does it hold the format's shape?"},
    }
    scores = [c["score"] for c in comps.values()]
    overall = statistics.mean(scores) * 0.6 + min(scores) * 0.4
    if concrete == 0:
        overall = min(overall, 40)
    return {"dimension": "content", "overall": round(clamp(overall), 1),
            "verdict": None, "components": comps, "source": "computed"}


# ------------------------------------------------------------ retention

def score_retention_dim(text):
    """Pacing and information density are measurable; storytelling and loop are not."""
    sents = sentences(text)
    lens = [len(s.split()) for s in sents]
    pacing = 100.0
    long_beats = [n for n in lens if n > 18]
    if long_beats:
        pacing = clamp(100 - (len(long_beats) * 20))

    repeats = 0
    if len(sents) >= 2:
        first = set(x.lower() for x in words(sents[0]))
        last = set(x.lower() for x in words(sents[-1]))
        overlap = first & last
        if len(overlap) >= 2:
            repeats = 1

    comps = {
        "pacing": {"score": round(pacing, 1), "source": "computed",
                   "detail": (f"{len(long_beats)} beat(s) over 18 words" if long_beats
                              else "no beat over 18 words"),
                   "basis": "Beat length under 4 seconds. A static frame is where people leave."},
        "information_density": {"score": round(clamp(100 - len(long_beats) * 15), 1),
                                 "source": "computed",
                                 "detail": f"{len(sents)} sentence(s), {len(words(text))} words",
                                 "basis": "Is there something new in each beat?"},
        "storytelling": {"score": None, "source": "reviewed",
                         "detail": "needs judgement: is there an open loop that closes?",
                         "basis": "Open loop, tension, payoff."},
        "loop": {"score": None, "source": "reviewed",
                 "detail": (f"first and last sentence share {repeats} content word(s)"
                            if repeats else "first and last sentence share no content words"),
                 "basis": "Does the last line echo the hook?"},
    }
    computed = [c["score"] for c in comps.values() if c["score"] is not None]
    overall = statistics.mean(computed) if computed else 0
    if long_beats:
        overall = min(overall, 60)
    return {"dimension": "retention", "overall": round(overall, 1),
            "verdict": None, "components": comps, "source": "partial"}


# ----------------------------------------------------------- engagement

def score_engagement_dim(text, lint=None):
    asks = detect_asks(text)
    if lint:
        asks = lint.get("asks", asks) or asks
    w = words(text)
    question = bool(re.search(r"\?", text))
    opinion = bool(re.search(r"(?i)\b(should|i think|i believe|the truth is|most people|everyone|nobody)\b", text))

    comps = {
        "discussion":  {"score": 70.0 if opinion else 40.0, "source": "computed",
                        "detail": "opinion language found" if opinion else "no opinion language found",
                        "basis": "Is there a point of view somebody would argue with?"},
        "relevance":   {"score": None, "source": "reviewed",
                        "detail": "needs the audience profile to judge",
                        "basis": "Does it speak to the stated audience, not to everyone?"},
        "interaction": {"score": round(clamp(70 + len(asks) * 15), 1), "source": "computed",
                        "detail": f"{len(asks)} ask(s): {', '.join(asks)}" if asks else "no ask",
                        "basis": "One ask, and it is the right ask for this post's job."},
        "shareability":{"score": 60.0 if question else 45.0, "source": "computed",
                        "detail": "asks a question" if question else "no question to answer",
                        "basis": "Would somebody send this to one person?"},
    }
    computed = [c["score"] for c in comps.values() if c["score"] is not None]
    overall = statistics.mean(computed) if computed else 0
    if len(asks) > 1:
        overall = min(overall, 50)
    return {"dimension": "engagement", "overall": round(overall, 1),
            "verdict": None, "components": comps, "source": "partial"}


# ----------------------------------------------------------------- seo

def score_seo_dim(text, keywords=None, lint=None):
    low = text.lower()
    window = text.strip()[:125].lower()
    keywords = [k.strip() for k in (keywords or []) if k.strip()]
    tags = HASHTAG_RE.findall(text)
    filler = [t for t in tags if t.lower() in FILLER_TAGS]

    if keywords:
        found = [k for k in keywords if k.lower() in low]
        in_window = [k for k in keywords if k.lower() in window]
        missing = [k for k in keywords if k.lower() not in low]
        kw_score = clamp(len(found) / len(keywords) * 100)
        disc = clamp(len(in_window) / len(keywords) * 100)
        kw_detail = f"{len(found)}/{len(keywords)} present" + (f", missing: {', '.join(missing)}" if missing else "")
    else:
        kw_score = 60.0
        disc = 50.0
        kw_detail = "no keywords supplied"

    stuffed = len(tags) > 5 or len(filler) >= 2
    if lint:
        for c in lint.get("checks", []):
            if c["check"] == "HASHTAGS" and c["status"] == "FAIL":
                stuffed = True
            if c["check"] == "TAG PLACEMENT" and c["status"] == "WARN":
                # A tag inside the visible window spends feed space on a label.
                disc = min(disc, 45.0)
    comps = {
        "keyword": {"score": round(kw_score, 1), "source": "computed", "detail": kw_detail,
                    "basis": "Target terms present in the caption text, not only in hashtags."},
        "topic_relevance": {"score": None, "source": "reviewed",
                            "detail": "needs the search intent to judge",
                            "basis": "Does the content actually answer what the searcher typed?"},
        "discoverability": {"score": round(disc, 1), "source": "computed",
                            "detail": f"{len(in_window) if keywords else 0} term(s) in the 125-char window",
                            "basis": "Terms inside the visible window, not below the fold."},
        "naturalness": {"score": 20.0 if stuffed else 85.0, "source": "computed",
                        "detail": f"{len(tags)} tag(s), {len(filler)} generic" + (" - reads as stuffing" if stuffed else ""),
                        "basis": "Keywords read as language. Stuffing is a penalty, not a boost."},
    }
    computed = [c["score"] for c in comps.values() if c["score"] is not None]
    overall = statistics.mean(computed) if computed else 0
    if stuffed:
        overall = min(overall, 40)
    return {"dimension": "seo", "overall": round(overall, 1),
            "verdict": None, "components": comps, "source": "partial"}


# --------------------------------------------------------------- brand

def score_brand_dim(text, brand):
    low = text.lower()
    placeholders = placeholder_count(text)
    never_say = [w for w in brand.get("never_say", []) if w and w in low]
    claims = [c for c in brand.get("off_limits", []) if c and c.lower() in low]

    if claims:
        overall = 0.0
        note = f"prohibited claim detected: {claims[0]}"
    elif never_say:
        overall = 40.0
        note = f"off-limits word used: {', '.join(never_say)}"
    elif placeholders:
        overall = 30.0
        note = f"{placeholders} unfilled placeholder(s)"
    else:
        overall = 80.0
        note = "no brand violations detected"

    comps = {
        "voice": {"score": None, "source": "reviewed",
                  "detail": "needs the voice profile to judge",
                  "basis": "Matches the voice profile: pace, contractions, register."},
        "consistency": {"score": None, "source": "reviewed",
                        "detail": "needs the last five posts to judge",
                        "basis": "Says the same thing as the last five posts."},
        "positioning": {"score": None, "source": "reviewed",
                        "detail": "needs the position list to judge",
                        "basis": "Reinforces the stated position rather than drifting."},
        "claims_safety": {"score": round(overall, 1), "source": "computed",
                          "detail": note,
                          "basis": "No claim outside the allowed set. No fabricated number."},
    }
    return {"dimension": "brand", "overall": round(overall, 1),
            "verdict": None, "components": comps, "source": "partial"}


# ---------------------------------------------------------- conversion

def score_conversion_dim(text, brand):
    asks = detect_asks(text)
    links = LINK_RE.findall(text)
    has_link_in_caption = bool(links)

    comps = {
        "cta": {"score": round(clamp(60 + len(asks) * 20), 1), "source": "computed",
                "detail": f"{len(asks)} ask(s): {', '.join(asks)}" if asks else "no ask",
                "basis": "One clear next step that matches the post's job."},
        "intent": {"score": None, "source": "reviewed",
                   "detail": "needs the funnel stage to judge",
                   "basis": "The audience is in a buying frame, not a browsing frame."},
        "audience_fit": {"score": None, "source": "reviewed",
                         "detail": "needs the audience profile to judge",
                         "basis": "The ask suits this specific segment."},
        "path": {"score": 30.0 if has_link_in_caption else 85.0, "source": "computed",
                 "detail": "link in caption body" if has_link_in_caption else "no dead link in the body",
                 "basis": "The next step is frictionless. Where does the click land?"},
    }
    computed = [c["score"] for c in comps.values() if c["score"] is not None]
    overall = statistics.mean(computed) if computed else 0
    if not asks:
        overall = min(overall, 30)
    return {"dimension": "conversion", "overall": round(overall, 1),
            "verdict": None, "components": comps, "source": "partial"}


# ------------------------------------------------------------------ api

def score_all(text, dims, keywords=None, brand=None, only=None, draft_type="generic"):
    brand = brand if brand is not None else load_brand()
    lint = lint_caption(text) if (lint_caption and draft_type == "caption") else None
    results = []
    builders = {
        "hook":       lambda: score_hook_dim(text),
        "content":    lambda: score_content_dim(text),
        "retention":  lambda: score_retention_dim(text),
        "engagement": lambda: score_engagement_dim(text, lint),
        "seo":        lambda: score_seo_dim(text, keywords, lint),
        "brand":      lambda: score_brand_dim(text, brand),
        "conversion": lambda: score_conversion_dim(text, brand),
    }
    for key, spec in dims["scores"].items():
        if only and key not in only:
            continue
        r = builders[key]()
        if r is None:
            continue
        r["label"] = spec["label"]
        r["weight"] = spec["weight"]
        r["ceiling_rule"] = spec["ceiling_rule"]
        r["measured"] = spec.get("measured")
        # The spec carries the basis for each component. hookscore returns a
        # detail line but no basis, so fill the basis in from the spec.
        spec_comps = spec.get("components", {})
        for cname, c in r["components"].items():
            if not c.get("basis"):
                for skey, scomp in spec_comps.items():
                    if skey.lower() == cname.lower():
                        c["basis"] = scomp.get("basis", "")
                        break
        results.append(r)
    return results


def apply_overrides(text, dims, brand):
    """The FAIL/WARN overrides in dimensions.json, evaluated against the draft."""
    hits = []
    low = text.lower()
    for ov in dims.get("overrides", []):
        if ov["id"] == "no-fabricated-metrics":
            continue  # fabrication needs the supplied facts; the model reports it
        if ov["id"] == "unfilled-placeholder":
            n = placeholder_count(text)
            if n:
                hits.append({**ov, "evidence": f"{n} placeholder(s)"})
        elif ov["id"] == "prohibited-claim":
            for claim in brand.get("off_limits", []):
                if claim and claim.lower() in low:
                    hits.append({**ov, "evidence": claim})
        elif ov["id"] == "link-in-caption":
            if LINK_RE.search(text):
                hits.append({**ov, "evidence": "URL in caption body"})
        elif ov["id"] == "off-voice":
            for w in brand.get("never_say", []):
                if w and w in low:
                    hits.append({**ov, "evidence": w})
    return hits


def verdict_for(score, dims):
    for name, spec in dims["verdicts"].items():
        if score >= spec["min"]:
            return name, spec["note"]
    return "WEAK", dims["verdicts"]["WEAK"]["note"]


def weakest_component(result):
    scored = [(n, c) for n, c in result["components"].items()
              if isinstance(c.get("score"), (int, float))]
    if not scored:
        return None, None
    return min(scored, key=lambda kv: kv[1]["score"])


def weighted_overall(results, dims):
    """The seven dimensions combined, weighted as dimensions.json specifies.

    Only dimensions with a computed score count. A dimension that is entirely
    REVIEW is left out of the weighting rather than guessed at, and the
    report says so.
    """
    total_w = 0.0
    total = 0.0
    skipped = []
    for r in results:
        computed = [c["score"] for c in r["components"].values()
                    if isinstance(c.get("score"), (int, float))]
        if not computed:
            skipped.append(r["label"])
            continue
        total_w += r["weight"]
        total += r["overall"] * r["weight"]
    if not total_w:
        return None, skipped
    return round(total / total_w, 1), skipped


def render(results, dims, overrides, text, out=sys.stdout):
    print("\nCONTENT SCORE  -  7 dimensions", file=out)
    print("=" * 66, file=out)
    print("  Scores estimate quality against written criteria.", file=out)
    print("  They do not predict how the algorithm will perform the post.", file=out)
    print("", file=out)

    for r in results:
        name, note = verdict_for(r["overall"], dims)
        bar_w = 22
        filled = round(r["overall"] / 100 * bar_w)
        print(f"  {r['label']:<18} {'#' * filled}{'.' * (bar_w - filled)} {r['overall']:5.1f}  {name}", file=out)
        for cname, c in r["components"].items():
            if c.get("score") is None:
                mark = "REVIEW"
                val = "  ?  "
            else:
                mark = ""
                val = f"{c['score']:5.1f}"
            print(f"      {cname:<22} {val}  {mark} {c.get('detail', '')}".rstrip(), file=out)
        wname, wcomp = weakest_component(r)
        if wname:
            print(f"      weakest: {wname.upper()} - {wcomp.get('basis', '')}", file=out)
        for flag in r.get("flags", []):
            print(f"      DEALBREAKER: {flag}", file=out)
        print("", file=out)

    if overrides:
        print("  OVERRIDES", file=out)
        print("  " + "-" * 62, file=out)
        for ov in overrides:
            print(f"  {ov['effect']:<5} {ov['message']}  [{ov.get('evidence', '')}]", file=out)
        print("", file=out)

    overall, skipped = weighted_overall(results, dims)
    print("  " + "-" * 62, file=out)
    if overall is not None:
        name, note = verdict_for(overall, dims)
        print(f"  OVERALL  {overall:5.1f}  {name} - {note}", file=out)
    if skipped:
        print(f"  weighted over {len(results) - len(skipped)} of {len(results)} dimensions; "
              f"left out (no computed score): {', '.join(skipped)}", file=out)
    print("  Each score needs the weakest component fixed before the next draft.", file=out)
    print("  'REVIEW' rows are for the model to judge, not for a script to compute.", file=out)
    print("", file=out)


def main():
    ap = argparse.ArgumentParser(description="Score a draft on the seven InstaMind dimensions.")
    ap.add_argument("input", nargs="?", default="-", help="draft file, or - for stdin")
    ap.add_argument("--type", default="generic", choices=["generic", "reel", "caption", "story", "carousel"],
                    help="which format the draft is")
    ap.add_argument("--keywords", default="", help="comma-separated SEO target terms")
    ap.add_argument("--brand", default=BRAND_PATH, help="path to the brand-memory directory")
    ap.add_argument("--scores", default="", help="comma-separated dimension keys to score only")
    ap.add_argument("--dimensions", default=DIMS_PATH, help="path to dimensions.json")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    raw = sys.stdin.read() if args.input == "-" else open(args.input, encoding="utf-8").read()
    dims = load_dimensions(args.dimensions)
    brand = load_brand(args.brand)
    only = [k.strip() for k in args.scores.split(",") if k.strip()] or None
    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]

    results = score_all(raw, dims, keywords=keywords, brand=brand, only=only,
                        draft_type=args.type)
    overrides = apply_overrides(raw, dims, brand)
    fails = [o for o in overrides if o["effect"] == "FAIL"]
    placeholders = placeholder_count(raw)

    if args.json:
        overall, skipped = weighted_overall(results, dims)
        print(json.dumps({
            "type": args.type,
            "overall": overall,
            "overall_skipped_dimensions": skipped,
            "dimensions": results,
            "overrides": overrides,
            "unfilled_placeholders": placeholders,
        }, indent=2, ensure_ascii=False))
    else:
        render(results, dims, overrides, raw)

    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
