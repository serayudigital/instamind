#!/usr/bin/env python3
"""
analytics.py - turn the numbers your posts already produced into the next
post, and tell you which lever to pull.

What this is:  it reads a table of your own posts with their metrics and
answers three questions. Which format earns the most attention per view.
Whether a higher hook score actually paid off for you, which is the only
version of the hook score worth anything. And which of the four engagement
levers - like, comment, save, share - is the one your content is not
pulling, which is usually the cheapest one to fix.

What this is NOT:  a benchmark against other accounts. It has no idea what
a good engagement rate is for your niche, and it does not have Instagram's
data. Every number it reports comes out of the table you give it, and every
conclusion is drawn from your own posts. If the table is small, it says the
table is small instead of drawing a line through six points.

Input is a tab-separated file, one post per row, with a header line naming
the columns. Only views and the hook are required:

    post_id  date    format  hook                              views  reach  likes  comments  saves  shares  follows
    p1       03-02   reel    nobody tells you your first 30 flop  41200  38000  2100    140      380     95

`format` is reel, carousel, image or story. `reach` is optional and the
script falls back to views when it is missing. `follows` is the follows
attributed to the post. Everything else is optional.

Usage
  python3 analytics.py posts.tsv
  python3 analytics.py posts.tsv --json
  python3 analytics.py posts.tsv --out analytics.md
"""

import argparse
import json
import os
import re
import statistics
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))

try:
    sys.path.insert(0, HERE)
    from hookscore import run as score_hook       # noqa: E402
except Exception:
    score_hook = None

# Enough posts to say "these posts behave differently" rather than "this
# post did well". Below this the script refuses to compare anything.
MIN_ROWS = 5
# A rate below this on a decent sample is worth naming as a real gap.
MIN_FORMAT_ROWS = 3

NUM_COLS = ("views", "reach", "likes", "comments", "saves", "shares", "follows")
FORMATS = ("reel", "carousel", "image", "story")
LEVERS = ("like", "comment", "save", "share")


def read_rows(path):
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    lines = [l for l in raw.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    if not lines:
        return []
    head = [c.strip().lower() for c in lines[0].split("\t")]
    if "views" in head:
        cols, body = head, lines[1:]
    else:
        cols, body = ["views", "hook"], lines
    rows = []
    for line in body:
        cells = line.split("\t")
        if len(cells) < len(cols):
            cells += [""] * (len(cols) - len(cells))
        r = dict(zip(cols, [c.strip() for c in cells]))
        for k in NUM_COLS:
            digits = re.sub(r"[^\d]", "", r.get(k, "") or "")
            r[k] = int(digits) if digits else 0
        r.setdefault("hook", "")
        r.setdefault("format", "")
        if r["views"]:
            rows.append(r)
    return rows


def normalise_format(value):
    v = (value or "").strip().lower()
    if not v:
        return "unspecified"
    for f in FORMATS:
        if f in v:
            return f
    return v


def pearson(xs, ys):
    """Correlation, or None when there is not enough spread to compute one."""
    pairs = [(x, y) for x, y in zip(xs, ys) if x is not None and y is not None]
    if len(pairs) < 3:
        return None
    ax = [p[0] for p in pairs]
    ay = [p[1] for p in pairs]
    mx, my = statistics.mean(ax), statistics.mean(ay)
    num = sum((a - mx) * (b - my) for a, b in pairs)
    dx = sum((a - mx) ** 2 for a in ax) ** 0.5
    dy = sum((b - my) ** 2 for b in ay) ** 0.5
    if dx == 0 or dy == 0:
        return None
    return num / (dx * dy)


def median(values):
    vals = [v for v in values if v is not None]
    return round(statistics.median(vals), 4) if vals else None


def rate(part, whole):
    return round(part / whole, 5) if whole else None


def analyse(rows):
    for r in rows:
        r["format"] = normalise_format(r.get("format"))
        base = r["reach"] or r["views"]
        r["base"] = base
        r["engagements"] = r["likes"] + r["comments"] + r["saves"] + r["shares"]
        r["er"] = rate(r["engagements"], base)
        r["like_rate"] = rate(r["likes"], base)
        r["comment_rate"] = rate(r["comments"], base)
        r["save_rate"] = rate(r["saves"], base)
        r["share_rate"] = rate(r["shares"], base)
        r["follow_rate"] = rate(r["follows"], base)
        if score_hook and r.get("hook"):
            _, overall, verdict, _ = score_hook(r["hook"])
            r["hook_score"], r["hook_verdict"] = round(overall, 1), verdict
        else:
            r["hook_score"], r["hook_verdict"] = None, None

    ranked = sorted([r for r in rows if r["er"] is not None],
                     key=lambda r: -r["er"])

    # Which format earns attention per view, not per post.
    by_format = {}
    for r in rows:
        by_format.setdefault(r["format"], []).append(r)
    formats = []
    for name, items in by_format.items():
        ers = [i["er"] for i in items if i["er"] is not None]
        formats.append({
            "format": name,
            "n": len(items),
            "median_er": median(ers),
            "median_views": median([i["views"] for i in items]),
            "median_saves": median([i["save_rate"] for i in items]),
            "median_shares": median([i["share_rate"] for i in items]),
        })
    formats.sort(key=lambda f: -(f["median_er"] or 0))

    # Does a higher hook score pay off for this account? The correlation
    # is the honest answer, and it is often much weaker than the score
    # suggests. A number with no correlation says the score is measuring
    # something real that the algorithm does not reward on this account.
    hooked = [r for r in rows if r["hook_score"] is not None and r["er"] is not None]
    corr = pearson([r["hook_score"] for r in hooked], [r["er"] for r in hooked])

    bands = []
    for label, lo, hi in (("weak hook (under 50)", 0, 50),
                          ("middle hook (50-74)", 50, 75),
                          ("strong hook (75 and over)", 75, 101)):
        items = [r for r in hooked if lo <= r["hook_score"] < hi]
        if items:
            bands.append({
                "band": label,
                "n": len(items),
                "median_er": median([i["er"] for i in items]),
            })

    # The cheapest lever to pull is the one the content is barely pulling.
    lever_medians = {
        lever: median([r[f"{lever}_rate"] for r in rows]) for lever in LEVERS
    }
    lever_medians = {k: v for k, v in lever_medians.items() if v is not None}
    weakest_lever = min(lever_medians, key=lever_medians.get) if lever_medians else None
    strongest_lever = max(lever_medians, key=lever_medians.get) if lever_medians else None

    # The strongest lever is the one the audience already rewards, and it
    # is the format worth making more of. A format needs enough posts on
    # it before it can be called better than another one.
    qualified = [f for f in formats
                 if f["format"] != "unspecified" and f["n"] >= MIN_FORMAT_ROWS]
    top_format = max(qualified, key=lambda f: f["median_er"] or 0) if qualified else None
    others = [f for f in formats if f is not top_format and f["median_er"] is not None]
    best_other = others[0] if others else None

    findings, recommendations = [], []
    n = len(rows)
    if n < MIN_ROWS:
        findings.append(
            f"{n} posts is below the {MIN_ROWS} this script needs before it "
            "compares anything. Add more rows and run it again.")
    else:
        findings.append(f"{n} posts, median engagement rate "
                        f"{_pct(median([r['er'] for r in rows]))}.")

    if top_format:
        # A format that is ahead but thin does not get to win. Say so
        # instead of quietly promoting the format with more posts.
        ahead = [f for f in formats
                 if f is not top_format and f["format"] != "unspecified"
                 and (f["median_er"] or 0) > (top_format["median_er"] or 0)]
        if ahead:
            lead = ahead[0]
            gap = MIN_FORMAT_ROWS - lead["n"]
            findings.append(
                f"{lead['format']} is ahead on paper at {_pct(lead['median_er'])} "
                f"against {_pct(top_format['median_er'])} for {top_format['format']}, "
                f"but it has {lead['n']} post{'s' if lead['n'] != 1 else ''} and "
                f"{top_format['format']} has {top_format['n']}. That is a hint, "
                "not a finding.")
            recommendations.append(
                f"Post {gap} more {lead['format']}"
                f"{'s' if gap != 1 else ''} before you commit to it. Until then "
                f"keep posting {top_format['format']}, which is the only one with "
                "enough posts to judge.")
        else:
            findings.append(
                f"{top_format['format']} has the best median engagement rate at "
                f"{_pct(top_format['median_er'])} over {top_format['n']} posts.")
            if best_other:
                recommendations.append(
                    f"Post more {top_format['format']}. It earns "
                    f"{_pct(top_format['median_er'])} per view against "
                    f"{_pct(best_other['median_er'])} for {best_other['format']}.")
            else:
                recommendations.append(
                    f"Post more {top_format['format']}. It earns "
                    f"{_pct(top_format['median_er'])} per view.")
    elif formats:
        thin = ", ".join(f"{f['format']} ({f['n']})" for f in formats
                         if f["format"] != "unspecified")
        findings.append(
            "No format has enough posts on it to compare - "
            + (thin or "no formats recorded")
            + f". At least {MIN_FORMAT_ROWS} posts each before one can be "
            "called better than another.")
        leader = next((f for f in formats if f["format"] != "unspecified"), None)
        if leader:
            recommendations.append(
                f"Spread the next few posts across the formats you use. "
                f"{leader['format']} is ahead on paper at "
                f"{_pct(leader['median_er'])}, but on {leader['n']} post"
                f"{'s' if leader['n'] != 1 else ''} that is a hint, not a finding.")

    if corr is not None:
        strength = ("does not" if abs(corr) < 0.3 else
                    "barely does" if abs(corr) < 0.5 else "does")
        findings.append(
            f"Hook score against engagement rate on your own posts: "
            f"correlation {corr:+.2f}. A higher hook score {strength} "
            "predict more engagement here.")
        if corr < 0.3:
            recommendations.append(
                "Do not trust the hook score to pick winners on this account. "
                "Write the hook for the viewer, not for the score, and let "
                "the format and the lever below carry the post.")
        elif corr > 0.5:
            recommendations.append(
                "Hook score and engagement move together here. Keep scoring "
                "hooks before you shoot, and keep the strong ones.")
    elif len(hooked) >= 3:
        findings.append(
            "Hook score and engagement cannot be compared yet - one of them "
            "has no spread across these posts.")

    if weakest_lever and strongest_lever and weakest_lever != strongest_lever:
        findings.append(
            f"Weakest lever is {weakest_lever} at {_pct(lever_medians[weakest_lever])} "
            f"per view. Strongest is {strongest_lever} at "
            f"{_pct(lever_medians[strongest_lever])}.")
        recommendations.append(
            f"Fix the {weakest_lever} lever. It is the one your posts are "
            f"barely pulling, and on this platform it is usually the closest "
            f"to the intent that sells. Give the {weakest_lever} a reason to "
            f"happen - a specific claim to agree with, a number to remember, "
            f"a template to keep.")
    if strongest_lever == "save":
        findings.append(
            "Saves are your strongest lever. That is the one that extends the "
            "life of a post, so treat saves as the goal, not likes.")
    if strongest_lever == "share":
        findings.append(
            "Shares are your strongest lever. You are writing something people "
            "send to one other person, and that is worth protecting.")

    return {
        "n": n,
        "posts": rows,
        "median_er": median([r["er"] for r in rows]),
        "formats": formats,
        "hook_correlation": round(corr, 3) if corr is not None else None,
        "hook_bands": bands,
        "lever_medians": lever_medians,
        "weakest_lever": weakest_lever,
        "strongest_lever": strongest_lever,
        "top_posts": ranked[:3],
        "bottom_posts": list(reversed(ranked[-3:])) if len(ranked) >= 3 else [],
        "findings": findings,
        "recommendations": recommendations,
    }


def _pct(value):
    if value is None:
        return "n/a"
    return f"{value * 100:.2f}%"


def render(a):
    head = f"ANALYTICS  ·  {a['n']} posts  ·  median engagement rate {_pct(a['median_er'])}"
    print("\n" + head)
    print("=" * max(len(head), 78))
    print("\nWHAT THE NUMBERS SAY")
    for f in a["findings"]:
        print(f"  - {f}")
    if a["formats"]:
        print("\nBY FORMAT")
        for f in a["formats"]:
            print(f"  {f['format']:<12} n={f['n']:<3} median ER {_pct(f['median_er']):>8}   "
                  f"median views {int(f['median_views'] or 0):>9,}   "
                  f"saves {_pct(f['median_saves']):>7}   shares {_pct(f['median_shares']):>7}")
    if a["hook_bands"]:
        print("\nHOOK SCORE BANDS")
        for b in a["hook_bands"]:
            print(f"  {b['band']:<26} n={b['n']:<3} median ER {_pct(b['median_er']):>8}")
    if a["lever_medians"]:
        print("\nLEVERS  (per view)")
        for lever in LEVERS:
            if lever in a["lever_medians"]:
                mark = " <-- weakest" if lever == a["weakest_lever"] else (
                    " <-- strongest" if lever == a["strongest_lever"] else "")
                print(f"  {lever:<9} {_pct(a['lever_medians'][lever]):>8}{mark}")
    if a["top_posts"]:
        print("\nTOP POSTS")
        for r in a["top_posts"]:
            print(f"  {_pct(r['er']):>8}  {r['format']:<10} "
                  f"hook {str(r['hook_score']):>5}  \"{r.get('hook', '')[:60]}\"")
    if a["bottom_posts"]:
        print("\nBOTTOM POSTS")
        for r in a["bottom_posts"]:
            print(f"  {_pct(r['er']):>8}  {r['format']:<10} "
                  f"hook {str(r['hook_score']):>5}  \"{r.get('hook', '')[:60]}\"")
    if a["recommendations"]:
        print("\nWHAT TO DO NEXT")
        for i, r in enumerate(a["recommendations"], 1):
            print(f"  {i}. {r}")
    print("\n  These are your own numbers, read against your own posts. There is\n"
          "  no benchmark here and no model of the algorithm. Post more, read the\n"
          "  retention graph, and run this again with the new rows.\n")


def to_markdown(a):
    lines = ["# Analytics", "",
             f"{a['n']} posts. Median engagement rate {_pct(a['median_er'])}.", "",
             "## What the numbers say", ""]
    lines += [f"- {f}" for f in a["findings"]]
    if a["formats"]:
        lines += ["", "## By format", "",
                  "| format | posts | median ER | median views |", "| --- | --- | --- | --- |"]
        for f in a["formats"]:
            lines.append(f"| {f['format']} | {f['n']} | {_pct(f['median_er'])} | "
                         f"{int(f['median_views'] or 0):,} |")
    if a["recommendations"]:
        lines += ["", "## What to do next", ""]
        lines += [f"{i}. {r}" for i, r in enumerate(a["recommendations"], 1)]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Read your post metrics, get the next post.")
    ap.add_argument("input", nargs="?", default="-", help="TSV file, or - for stdin")
    ap.add_argument("--out", help="also write the report as markdown here")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    try:
        rows = read_rows(args.input)
    except OSError as exc:
        print(f"cannot read the file: {exc}", file=sys.stderr)
        sys.exit(2)
    if not rows:
        print("no usable rows. Need a tab-separated file with at least a views column.",
              file=sys.stderr)
        sys.exit(2)
    if score_hook is None:
        print("note: hookscore.py not importable, hook scores skipped.", file=sys.stderr)

    a = analyse(rows)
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
