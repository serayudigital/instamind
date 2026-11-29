#!/usr/bin/env python3
"""
trend_analyzer.py - decide which trend to jump on and which one to let pass.

What this is:  you collect the trends you see - an audio, a format, a topic,
a visual - and this script ranks them against four things that actually
matter. How crowded it already is, how fast it is going stale, how much
attention it is getting for how long it has been alive, and whether it
serves a pillar you actually post on. A trend that is huge but crowded and
stale is worse than a small one you can own.

What this is NOT:  a reach predictor. It has no access to Instagram and it
does not know what the algorithm will do. It ranks the rows you give it
against each other, using the four things above, and it says out loud which
part of the score is doing the work. A JUMP verdict means "this is the best
of what you collected", not "this will work".

Input is a tab-separated file, one trend per row, with a header line naming
the columns:

    trend_id  name          type    accounts_using  days_old  mentions  cost  pillar
    t1        something new audio   42              3         18000     med   education

`type` is audio, format, topic, hashtag or visual. `accounts_using` is how
many accounts in your niche are already doing it. `days_old` is how long it
has been around. `mentions` is roughly how often you saw it. `cost` is low,
med or high - how much work it is to make. `pillar` is optional and should
name one of your content pillars.

Usage
  python3 trend_analyzer.py trends.tsv
  python3 trend_analyzer.py trends.tsv --pillars "education,systems"
  python3 trend_analyzer.py trends.tsv --json
"""

import argparse
import json
import math
import os
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

TYPES = ("audio", "format", "topic", "hashtag", "visual")
COSTS = {"low": 100.0, "med": 70.0, "high": 40.0, "": 70.0}
# The four components and what each one is worth. The weights are printed
# with the output so nobody has to guess why a row came out where it did.
WEIGHTS = {"crowding": 0.25, "freshness": 0.30, "momentum": 0.20,
           "fit": 0.25}
# A trend loses its edge over roughly two weeks. Audio moves fastest.
HALF_LIFE = {"audio": 7.0, "format": 21.0, "visual": 14.0,
              "topic": 30.0, "hashtag": 21.0, "": 21.0}
# Above this many accounts already doing it, being early stops being
# possible and you are joining a crowd.
CROWD_LIMIT = 150


def read_rows(path):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        return []
    head = [c.strip().lower() for c in lines[0].split("\t")]
    if "name" in head or "trend" in head:
        cols, body = head, lines[1:]
    else:
        cols, body = ["name"], lines
    rows = []
    for line in body:
        cells = line.split("\t")
        if len(cells) < len(cols):
            cells += [""] * (len(cols) - len(cells))
        r = dict(zip(cols, [c.strip() for c in cells]))
        r.setdefault("name", "")
        r.setdefault("type", "")
        r.setdefault("pillar", "")
        if not r["name"]:
            continue
        for k in ("accounts_using", "days_old", "mentions"):
            digits = "".join(ch for ch in (r.get(k) or "") if ch.isdigit())
            r[k] = int(digits) if digits else 0
        rows.append(r)
    return rows


def normalise_type(value):
    v = (value or "").strip().lower()
    for t in TYPES:
        if t in v:
            return t
    return v


def crowding_score(accounts):
    """100 means nobody is doing it. The floor is a full room."""
    if accounts <= 0:
        return 100.0
    if accounts >= CROWD_LIMIT:
        return 0.0
    return round(100.0 * (1 - accounts / CROWD_LIMIT), 1)


def freshness_score(days, kind):
    """Exponential decay. Day zero is 100, and it halves at the half-life."""
    half = HALF_LIFE.get(kind, 21.0)
    return round(100.0 * math.exp(-math.log(2) * days / half), 1)


def momentum_score(mentions, days, best_rate):
    """Attention per day, scaled against the best row in this batch."""
    if mentions <= 0:
        return 0.0
    rate = mentions / max(days, 0) if days else float(mentions)
    if best_rate <= 0:
        return 0.0
    return round(min(100.0, 100.0 * rate / best_rate), 1)


def fit_score(pillar, pillars):
    """Does this serve a pillar the account actually posts on."""
    if not pillars:
        return 60.0, "no pillars given, so fit was not scored"
    if not pillar:
        return 60.0, "no pillar on the row, so fit was not scored"
    wanted = {p.strip().lower() for p in pillars if p.strip()}
    if pillar.strip().lower() in wanted:
        return 100.0, f"serves your {pillar} pillar"
    return 25.0, f"does not serve any of your pillars, and {pillar} is not one of them"


def article(word):
    """'a' or 'an', so the sentences read like English and not like data."""
    return "an" if (word[:1].lower() in "aeiou") else "a"


# What each component being the weakest one means in a sentence.
WEAKEST_MEANING = {
    "crowding": "too many accounts are already on it",
    "freshness": "it is going stale",
    "momentum": "attention per day is low",
    "fit": "it does not serve a pillar you post on",
}


def analyse(rows, pillars):
    for r in rows:
        r["type"] = normalise_type(r.get("type"))
        r["cost"] = (r.get("cost") or "").strip().lower()
        r["cost_score"] = COSTS.get(r["cost"], 70.0)

    best_rate = 0.0
    for r in rows:
        rate = r["mentions"] / max(r["days_old"], 0) if r["days_old"] else float(r["mentions"])
        best_rate = max(best_rate, rate)

    out = []
    for r in rows:
        crowding = crowding_score(r["accounts_using"])
        freshness = freshness_score(r["days_old"], r["type"])
        momentum = momentum_score(r["mentions"], r["days_old"], best_rate)
        fit, fit_note = fit_score(r.get("pillar", ""), pillars)
        components = {"crowding": crowding, "freshness": freshness,
                      "momentum": momentum, "fit": fit}
        score = round(sum(components[k] * WEIGHTS[k] for k in WEIGHTS), 1)
        weakest = min(components, key=components.get)
        # Production cost is a tiebreak, not a score. A trend you cannot
        # make this week is not a trend you should jump on.
        if r["cost_score"] <= 40.0 and score >= 50.0:
            verdict = "WATCH"
            verdict_note = "worth it, but it is expensive to make"
        elif score >= 70.0 and fit >= 60.0:
            verdict = "JUMP"
            verdict_note = "the best of what you collected, and it serves a pillar"
        elif score >= 45.0:
            verdict = "WATCH"
            verdict_note = f"the weakest part is {weakest}: {WEAKEST_MEANING[weakest]}"
        else:
            verdict = "SKIP"
            verdict_note = f"the weakest part is {weakest}: {WEAKEST_MEANING[weakest]}"
        reasons = []
        if crowding <= 20:
            reasons.append(f"{r['accounts_using']} accounts are already on it")
        elif crowding >= 80:
            reasons.append("almost nobody is doing it yet")
        if freshness <= 30:
            reasons.append(f"{r['days_old']} days old and already decaying")
        elif freshness >= 80:
            reasons.append("fresh")
        if momentum >= 80:
            reasons.append("attention per day is the highest in this batch")
        if fit <= 25:
            reasons.append(fit_note)
        if not reasons:
            reasons.append("nothing stands out for or against it")
        out.append({
            "name": r["name"],
            "type": r["type"],
            "pillar": r.get("pillar", ""),
            "accounts_using": r["accounts_using"],
            "days_old": r["days_old"],
            "mentions": r["mentions"],
            "cost": r["cost"] or "unspecified",
            "components": components,
            "score": score,
            "verdict": verdict,
            "verdict_note": verdict_note,
            "reasons": reasons,
            "angle": (f"Make it {article(r.get('pillar'))} {r.get('pillar')} post, "
                      f"not {article(r['type'])} {r['type']} post. Use "
                      f"{r['name']} as the frame, then say the thing only you can "
                      "say inside it.")
            if r.get("pillar") else
            f"Use {r['name']} as the frame, then say the thing only you can say "
            "inside it. Name the pillar it serves before you shoot it.",
        })
    out.sort(key=lambda r: -r["score"])
    counts = {}
    for r in out:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
    return {
        "n": len(out),
        "weights": WEIGHTS,
        "pillars": pillars or [],
        "trends": out,
        "verdict_counts": counts,
        "jump": [r for r in out if r["verdict"] == "JUMP"],
        "skip": [r for r in out if r["verdict"] == "SKIP"],
    }


def render(a):
    head = (f"TRENDS  ·  {a['n']} collected  ·  "
            f"{a['verdict_counts'].get('JUMP', 0)} jump  "
            f"{a['verdict_counts'].get('WATCH', 0)} watch  "
            f"{a['verdict_counts'].get('SKIP', 0)} skip")
    print("\n" + head)
    print("=" * max(len(head), 78))
    if a["pillars"]:
        print(f"  pillars in play: {', '.join(a['pillars'])}")
    print("\n  score = crowding 25% + freshness 30% + momentum 20% + fit 25%")
    print("  crowding  high means few accounts are doing it yet")
    print("  freshness high means it has not gone stale")
    print("  momentum  high means attention per day is high in this batch")
    print("  fit       high means it serves a pillar you post on\n")
    for r in a["trends"]:
        print(f"  {r['verdict']:<6} {r['score']:>5}  {r['name'][:44]:<44} "
              f"({r['type'] or 'type?'}, {r['cost']})")
        comp = r["components"]
        print(f"         crowding {comp['crowding']:>5}   freshness {comp['freshness']:>5}   "
              f"momentum {comp['momentum']:>5}   fit {comp['fit']:>5}")
        for reason in r["reasons"]:
            print(f"           - {reason}")
        print(f"         {r['verdict_note']}")
    if a["jump"]:
        print("\nTHE ONE TO DO")
        top = a["jump"][0]
        print(f"  {top['name']}")
        print(f"  {top['angle']}")
    print("\n  This ranks the trends you collected against each other. It has no\n"
          "  access to Instagram and it does not predict reach. A JUMP is the best\n"
          "  of your batch on the four things above, nothing more.\n")


def to_markdown(a):
    lines = ["# Trends", "",
             f"{a['n']} collected. {a['verdict_counts'].get('JUMP', 0)} jump, "
             f"{a['verdict_counts'].get('WATCH', 0)} watch, "
             f"{a['verdict_counts'].get('SKIP', 0)} skip.", "",
             "| trend | type | verdict | score | crowding | freshness | momentum | fit |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for r in a["trends"]:
        c = r["components"]
        lines.append(f"| {r['name']} | {r['type']} | {r['verdict']} | {r['score']} | "
                     f"{c['crowding']} | {c['freshness']} | {c['momentum']} | {c['fit']} |")
    if a["jump"]:
        lines += ["", "## The one to do", "", a["jump"][0]["name"], "", a["jump"][0]["angle"]]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Rank collected trends and say which to jump on.")
    ap.add_argument("input", nargs="?", default="-", help="TSV file, or - for stdin")
    ap.add_argument("--pillars", default="",
                    help="comma-separated content pillars this account posts on")
    ap.add_argument("--out", help="also write the analysis as markdown here")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    try:
        rows = read_rows(args.input)
    except OSError as exc:
        print(f"cannot read the file: {exc}", file=sys.stderr)
        sys.exit(2)
    if not rows:
        print("no usable rows. Need a tab-separated file with at least a name column.",
              file=sys.stderr)
        sys.exit(2)

    pillars = [p for p in (args.pillars or "").split(",") if p.strip()]
    a = analyse(rows, pillars)
    if args.json:
        print(json.dumps(a, indent=2, ensure_ascii=False))
    else:
        render(a)
    if args.out:
        path = os.path.expanduser(args.out)
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        open(path, "w", encoding="utf-8").write(to_markdown(a))
        print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
