"""Tests for the seven tools.

Run them all:

    python tests/test_tools.py

Or one file:

    python tests/test_tools.py TestHookscore

Every assertion here checks behaviour a SKILL.md depends on. If a tool
changes what it reports, the skill that documents it needs to change too,
and this suite is where that gets noticed.
"""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import ROOT, run, run_json, write  # noqa: E402


class TestHookscore(unittest.TestCase):

    def test_scores_a_good_hook_higher_than_a_greeting(self):
        good, _ = run_json("hookscore.py", "--hook",
                           "Nobody tells you your first 30 reels should flop")
        bad, _ = run_json("hookscore.py", "--hook",
                          "Hey guys welcome to my channel")
        self.assertGreater(good["score"], bad["score"])
        self.assertEqual(good["verdict"], "STRONG")

    def test_greeting_is_a_dealbreaker(self):
        bad, _ = run_json("hookscore.py", "--hook",
                          "Hey guys welcome to my channel")
        self.assertTrue(any("greeting" in f.lower() for f in bad["flags"]))

    def test_every_property_is_scored(self):
        hook, _ = run_json("hookscore.py", "--hook", "Your first 30 reels will flop")
        for prop in ("LENGTH", "SPECIFICITY", "STAKES", "FRONTLOAD", "ADDRESS"):
            self.assertIn(prop, hook["checks"])
            self.assertIn("score", hook["checks"][prop])

    def test_ranks_a_file_of_hooks(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "hooks.txt",
                         "Nobody tells you your first 30 reels should flop\n"
                         "Hey guys welcome to my channel\n"
                         "Stop putting this in your proposals\n")
            hooks, _ = run_json("hookscore.py", path)
            self.assertEqual(len(hooks), 3)
            scores = [h["score"] for h in hooks]
            self.assertEqual(scores, sorted(scores, reverse=True))


class TestCaptionLinter(unittest.TestCase):

    def test_reports_the_visible_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "c.txt", "Your contract should say this.\n\nMore.\n")
            data, _ = run_json("caption_linter.py", path)
            self.assertEqual(data["truncate_at"], 125)
            self.assertEqual(data["limit"], 2200)
            self.assertTrue(data["visible"].startswith("Your contract"))

    def test_finds_the_ask(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "c.txt",
                         "Your contract should say this.\n\nComment CONTRACT for the template.\n")
            data, _ = run_json("caption_linter.py", path)
            self.assertTrue(data["asks"])
            self.assertEqual(data["keyword"], "CONTRACT")

    def test_a_phrase_is_not_a_keyword(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "c.txt",
                         "Your contract should say this.\n\n"
                         "Comment \"the contract guide\" below.\n")
            data, _ = run_json("caption_linter.py", path)
            check = [c for c in data["checks"] if c["check"] == "KEYWORD"][0]
            self.assertEqual(check["status"], "FAIL")

    def test_comment_below_counts_as_one_ask(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "c.txt",
                         "Your contract should say this.\n\n"
                         "Comment below and I will send you the template.\n")
            data, _ = run_json("caption_linter.py", path)
            self.assertEqual(len(data["asks"]), 1)
            check = [c for c in data["checks"] if c["check"] == "ONE ASK"][0]
            self.assertEqual(check["status"], "PASS")

    def test_finds_a_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "c.txt",
                         "Your contract should say this.\n\nSee https://example.com/x for the template.\n")
            data, _ = run_json("caption_linter.py", path)
            self.assertTrue(data["links"])

    def test_too_many_hashtags_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            tags = " ".join(f"#tag{i}" for i in range(8))
            path = write(tmp, "c.txt", f"Your contract should say this.\n\n{tags}\n")
            data, _ = run_json("caption_linter.py", path)
            hashtag_check = [c for c in data["checks"] if c["check"] == "HASHTAGS"][0]
            self.assertEqual(hashtag_check["status"], "FAIL")

    def test_missing_search_term_is_flagged(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "c.txt", "Your contract should say this.\n\nMore text.\n")
            data, _ = run_json("caption_linter.py", path, "--keywords", "client proposals")
            search = [c for c in data["checks"] if c["check"] == "SEARCH TERMS"]
            self.assertTrue(search)
            self.assertEqual(search[0]["status"], "FAIL")

    def test_partly_present_search_term_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "c.txt",
                         "Client proposals for freelancers.\n\nMore text.\n")
            data, _ = run_json("caption_linter.py", path, "--keywords",
                               "client proposals,agency pricing")
            search = [c for c in data["checks"] if c["check"] == "SEARCH TERMS"]
            self.assertEqual(search[0]["status"], "WARN")


class TestContentScorer(unittest.TestCase):

    def test_reports_all_seven_dimensions(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "d.txt", "Your contract should say this.\n\nComment CONTRACT.\n")
            data, _ = run_json("content_scorer.py", path, "--type", "caption")
            dims = [d["dimension"] for d in data["dimensions"]]
            for d in ("hook", "content", "retention", "engagement", "seo",
                      "brand", "conversion"):
                self.assertIn(d, dims)

    def test_components_carry_a_basis_and_a_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "d.txt", "Your contract should say this.\n\nComment CONTRACT.\n")
            data, _ = run_json("content_scorer.py", path, "--type", "caption")
            for dim in data["dimensions"]:
                for comp in dim["components"].values():
                    self.assertTrue(comp["basis"])
                    self.assertIn(comp["source"], ("computed", "reviewed"))

    def test_prohibited_claim_fails_and_exits_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "d.txt",
                         "Your contract should say this.\n\nWe offer guaranteed results.\n")
            code, out, _ = run("content_scorer.py", path, "--type", "caption")
            self.assertEqual(code, 1)
            data, _ = run_json("content_scorer.py", path, "--type", "caption")
            ids = [o["id"] for o in data["overrides"]]
            self.assertIn("prohibited-claim", ids)

    def test_unfilled_placeholder_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "d.txt",
                         "We saved {{your number}} hours a week.\n\nComment CONTRACT.\n")
            code, _, _ = run("content_scorer.py", path, "--type", "caption")
            self.assertEqual(code, 1)
            data, _ = run_json("content_scorer.py", path, "--type", "caption")
            self.assertEqual(data["unfilled_placeholders"], 1)

    def test_clean_draft_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "d.txt",
                         "Your contract should say this.\n\n"
                         "Most freelancer contracts do not say who owns the file.\n\n"
                         "Comment CONTRACT and I will send you the clause.\n")
            code, _, _ = run("content_scorer.py", path, "--type", "caption")
            self.assertEqual(code, 0)

    def test_hook_is_scored_on_the_hook_line_only(self):
        """A long body must not drag the hook score down."""
        with tempfile.TemporaryDirectory() as tmp:
            short = write(tmp, "short.txt", "Your first 30 reels will flop.\n")
            long = write(tmp, "long.txt",
                         "Your first 30 reels will flop.\n" + ("Filler line here. " * 40))
            a, _ = run_json("content_scorer.py", short, "--type", "reel")
            b, _ = run_json("content_scorer.py", long, "--type", "reel")
            hook_a = [d for d in a["dimensions"] if d["dimension"] == "hook"][0]
            hook_b = [d for d in b["dimensions"] if d["dimension"] == "hook"][0]
            self.assertEqual(hook_a["overall"], hook_b["overall"])

    def test_dimensions_file_is_valid_json_with_the_spec_shape(self):
        import json
        with open(os.path.join(ROOT, "intelligence", "scoring", "dimensions.json"),
                  encoding="utf-8") as fh:
            spec = json.load(fh)
        self.assertEqual(len(spec["scores"]), 7)
        for dim in spec["scores"].values():
            self.assertIn("weight", dim)
            self.assertIn("components", dim)
        self.assertIn("overrides", spec)
        self.assertIn("verdicts", spec)


class TestHumanizer(unittest.TestCase):

    def test_removes_slop_words(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "d.txt",
                         "In today world, leverage synergy unlock revolutionary results.\n")
            data, _ = run_json("humanizer.py", path)
            self.assertNotIn("leverage", data["text"].lower())
            self.assertTrue(data["report"]["lexical"])

    def test_strips_invisible_characters(self):
        with tempfile.TemporaryDirectory() as tmp:
            # A zero-width space inside the word: invisible on screen, but it
            # breaks the word for anyone copying or searching for it.
            path = write(tmp, "d.txt", "Hel" + chr(0x200B) + "lo world\n")
            data, _ = run_json("humanizer.py", path)
            self.assertTrue(data["report"]["invisible"])
            self.assertNotIn(chr(0x200B), data["text"])

    def test_leaves_a_clean_draft_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            text = "My first reel flopped.\n\nI rewrote the hook four times.\n"
            path = write(tmp, "d.txt", text)
            data, _ = run_json("humanizer.py", path)
            self.assertEqual(data["text"].strip(), text.strip())


class TestDetector(unittest.TestCase):

    def test_clean_draft_scores_higher_than_slop(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean = write(tmp, "clean.txt",
                          "My first reel flopped. I rewrote the hook four times.\n"
                          "It finally got 4,200 views.\n")
            slop = write(tmp, "slop.txt",
                         "In today world, leverage synergy unlock revolutionary results. "
                         "This is a great tip that will help you.\n")
            a, _ = run_json("detector.py", clean)
            b, _ = run_json("detector.py", slop)
            self.assertGreater(a["human_score"], b["human_score"])

    def test_reports_five_checks(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "d.txt", "A short line.\n")
            data, _ = run_json("detector.py", path)
            self.assertEqual(len(data["checks"]), 5)


class TestBeats(unittest.TestCase):

    def test_splits_a_script_into_beats(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "s.txt",
                         "Your first reel will flop.\n"
                         "I made 4 of these last month.\n"
                         "Here is what changed it.\n")
            data, _ = run_json("beats.py", path, "--target", "30")
            self.assertTrue(data["beats"])
            self.assertAlmostEqual(sum(b["dur"] for b in data["beats"]),
                                   data["total_seconds"], places=1)

    def test_flags_a_long_beat(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "s.txt", " ".join(["word"] * 60) + "\n")
            data, _ = run_json("beats.py", path, "--target", "30")
            self.assertTrue(any(b["flags"] for b in data["beats"]))


class TestSwipe(unittest.TestCase):

    ROWS = ("account\tfollowers\tviews\thook\n"
            "acct_a\t100\t900\tNobody tells you your first 30 reels should flop\n"
            "acct_b\t100\t900\tHey guys welcome to my channel\n"
            "acct_c\t100\t4500\tStop putting this in your proposals\n")

    def test_ranks_by_outlier_multiple(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "s.tsv", self.ROWS)
            data, _ = run_json("swipe.py", path)
            self.assertEqual(data["n"], 3)
            self.assertEqual(data["reels"][0]["outlier"], 45.0)
            self.assertLess(data["reels"][-1]["outlier"], data["reels"][0]["outlier"])

    def test_counts_unclassified_hooks(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "s.tsv", self.ROWS)
            data, _ = run_json("swipe.py", path)
            self.assertGreaterEqual(data["unclassified"], 1)


class TestAnalytics(unittest.TestCase):

    ROWS = ("post_id\tformat\thook\tviews\treach\tlikes\tcomments\tsaves\tshares\tfollows\n"
            "p1\treel\tnobody tells you your first 30 reels flop\t41200\t38000\t2100\t140\t380\t95\t40\n"
            "p2\treel\tstop putting this in your proposals\t2400\t2200\t60\t4\t12\t2\t1\n"
            "p3\treel\they billed four hours a week for formatting\t18800\t17000\t940\t70\t210\t66\t25\n"
            "p4\treel\tthe first 30 reels should flop\t9100\t8800\t300\t20\t60\t14\t6\n"
            "p5\treel\tyour contract should say this\t7200\t7000\t260\t18\t50\t9\t4\n"
            "p6\tcarousel\twho owns the file you designed\t6100\t5800\t280\t25\t130\t18\t7\n")

    def _table(self, tmp, rows=None):
        return write(tmp, "posts.tsv", rows if rows is not None else self.ROWS)

    def test_computes_an_engagement_rate_per_post(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            data, _ = run_json("analytics.py", path)
            p1 = [p for p in data["posts"] if p["post_id"] == "p1"][0]
            # 2100 + 140 + 380 + 95 engagements over 38000 reach.
            self.assertAlmostEqual(p1["er"], 2715 / 38000, places=4)

    def test_names_the_weakest_lever(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            data, _ = run_json("analytics.py", path)
            self.assertIn(data["weakest_lever"], ("like", "comment", "save", "share"))
            self.assertTrue(data["recommendations"])

    def test_a_thin_format_does_not_win(self):
        """One carousel post must not be called a better format than four reels."""
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            data, _ = run_json("analytics.py", path)
            findings = " ".join(data["findings"])
            self.assertIn("carousel", findings)
            self.assertIn("hint, not a finding", findings)

    def test_says_when_the_table_is_too_small(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp, "post_id\tviews\np1\t1000\np2\t2000\n")
            data, _ = run_json("analytics.py", path)
            self.assertTrue(any("below the 5" in f for f in data["findings"]))

    def test_reports_the_hook_score_correlation(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            data, _ = run_json("analytics.py", path)
            self.assertIsNotNone(data["hook_correlation"])

    def test_an_empty_table_exits_two(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "posts.tsv", "")
            code, _, err = run("analytics.py", path)
            self.assertEqual(code, 2)
            self.assertTrue(err.strip())


class TestTrendAnalyzer(unittest.TestCase):

    ROWS = ("trend_id\tname\ttype\taccounts_using\tdays_old\tmentions\tcost\tpillar\n"
            "t1\tnew audio\taudio\t4\t1\t26000\tmed\tsystems\n"
            "t2\toverused format\tformat\t300\t45\t900\thigh\tsystems\n"
            "t3\tsome topic\ttopic\t8\t20\t2200\tlow\teducation\n")

    def _table(self, tmp, rows=None):
        return write(tmp, "trends.tsv", rows if rows is not None else self.ROWS)

    def test_ranks_by_the_score(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            data, _ = run_json("trend_analyzer.py", path, "--pillars", "systems,education")
            scores = [t["score"] for t in data["trends"]]
            self.assertEqual(scores, sorted(scores, reverse=True))

    def test_the_crowded_stale_trend_ranks_last(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            data, _ = run_json("trend_analyzer.py", path, "--pillars", "systems,education")
            self.assertEqual(data["trends"][-1]["name"], "overused format")
            self.assertEqual(data["trends"][-1]["verdict"], "SKIP")

    def test_every_row_gets_a_verdict_and_components(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            data, _ = run_json("trend_analyzer.py", path, "--pillars", "systems")
            for t in data["trends"]:
                self.assertIn(t["verdict"], ("JUMP", "WATCH", "SKIP"))
                self.assertEqual(set(t["components"]),
                                 {"crowding", "freshness", "momentum", "fit"})

    def test_pillar_fit_moves_the_score(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = self._table(tmp)
            on, _ = run_json("trend_analyzer.py", path, "--pillars", "systems")
            off, _ = run_json("trend_analyzer.py", path, "--pillars", "somethingelse")
            on_fit = [t["components"]["fit"] for t in on["trends"]
                      if t["name"] == "new audio"][0]
            off_fit = [t["components"]["fit"] for t in off["trends"]
                       if t["name"] == "new audio"][0]
            self.assertGreater(on_fit, off_fit)

    def test_an_empty_table_exits_two(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write(tmp, "trends.tsv", "")
            code, _, err = run("trend_analyzer.py", path)
            self.assertEqual(code, 2)
            self.assertTrue(err.strip())


class TestPack(unittest.TestCase):

    """The repository's own consistency checks."""

    def test_every_tool_runs(self):
        """No tool crashes on a simple input.

        Exit code 1 means a draft tripped a check, which is a gate working.
        Exit code 2 means the input was unusable, which the tool says out
        loud. A crash exits with a traceback on stderr, which is what this
        is actually looking for.
        """
        for tool in sorted(os.listdir(os.path.join(ROOT, "tools"))):
            if not tool.endswith(".py"):
                continue
            with tempfile.TemporaryDirectory() as tmp:
                path = write(tmp, "in.txt", "A short line.\n")
                code, out, err = run(tool, path)
                self.assertIn(code, (0, 1, 2), f"{tool} exited {code}\n{err}")
                self.assertNotIn("Traceback", err, f"{tool} crashed:\n{err}")
                if code == 2:
                    self.assertTrue(err.strip(), f"{tool} failed without saying why")

    def test_every_skill_has_valid_frontmatter(self):
        import yaml
        skills = os.path.join(ROOT, "skills")
        for name in sorted(os.listdir(skills)):
            path = os.path.join(skills, name, "SKILL.md")
            self.assertTrue(os.path.isfile(path), f"{name} has no SKILL.md")
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            self.assertTrue(text.startswith("---\n"), f"{name} has no frontmatter")
            front = text.split("---", 2)[1]
            meta = yaml.safe_load(front)
            self.assertEqual(meta["name"], name)
            self.assertTrue(meta["description"])
            self.assertNotIn("\n", meta["description"],
                             f"{name} description must be one line")

    def test_skill_files_refer_to_tools_that_exist(self):
        import re
        skills = os.path.join(ROOT, "skills")
        for name in sorted(os.listdir(skills)):
            path = os.path.join(skills, name, "SKILL.md")
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            for ref in set(re.findall(r"tools/([a-z_]+\.py)", text)):
                self.assertTrue(
                    os.path.isfile(os.path.join(ROOT, "tools", ref)),
                    f"{name} references tools/{ref}, which does not exist")

    def test_skill_files_refer_to_shared_files_that_exist(self):
        import re
        skills = os.path.join(ROOT, "skills")
        for name in sorted(os.listdir(skills)):
            path = os.path.join(skills, name, "SKILL.md")
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            for ref in set(re.findall(r"shared/[a-z-]+/[a-z-]+\.(?:md|json)", text)):
                # shared/state/ holds runtime output, written when a skill
                # runs and not versioned, so it is absent until then.
                if ref.startswith("shared/state/"):
                    continue
                self.assertTrue(
                    os.path.isfile(os.path.join(ROOT, ref)),
                    f"{name} references {ref}, which does not exist")

    def test_the_shared_guidelines_exist(self):
        for rel in ("shared/guidelines/platform-facts.md",
                    "shared/guidelines/writing-rules.md",
                    "shared/templates/content-brief.md",
                    "shared/templates/output-receipt.md",
                    "shared/templates/hook-bank.md"):
            self.assertTrue(os.path.isfile(os.path.join(ROOT, rel)), rel)

    def test_the_intelligence_layer_has_a_spec_for_each_layer(self):
        import json
        for rel in ("intelligence/scoring/dimensions.json",
                    "intelligence/hooks/hook-patterns.json",
                    "intelligence/retention/retention-patterns.json",
                    "intelligence/seo/seo-rules.json",
                    "intelligence/trends/trend-signals.json",
                    "intelligence/performance/performance-model.json"):
            path = os.path.join(ROOT, rel)
            self.assertTrue(os.path.isfile(path), rel)
            with open(path, encoding="utf-8") as fh:
                json.load(fh)

    def test_brand_memory_has_all_eleven_files(self):
        base = os.path.join(ROOT, "shared", "brand-memory")
        expected = ["identity.md", "voice.md", "audience.md", "positioning.md",
                    "products.md", "competitors.md", "content-pillars.md",
                    "visual-guidelines.md", "prohibited-claims.md",
                    os.path.join("examples", "best-content.md"),
                    os.path.join("examples", "rejected-content.md")]
        for rel in expected:
            self.assertTrue(os.path.isfile(os.path.join(base, rel)), rel)

    def test_the_readme_skill_count_matches_the_repo(self):
        """The README states how many skills there are. Keep it true.

        A wrong number in the README is a promise the pack does not keep,
        so the count is checked against the folders under skills/ and
        split back into the orchestrator and the specialists.
        """
        import re
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            readme = fh.read()
        match = re.search(r"^(\d+) skills: one orchestrator, "
                          r"(\d+) specialists\.$", readme, re.M)
        self.assertIsNotNone(match, "README lost its skill count sentence")
        total = int(match.group(1))
        specialists = int(match.group(2))
        actual = len([d for d in os.listdir(os.path.join(ROOT, "skills"))
                      if os.path.isdir(os.path.join(ROOT, "skills", d))])
        self.assertEqual(actual, total,
                         f"README says {total} skills, the repo has {actual}")
        self.assertEqual(total, specialists + 1,
                         "the README count does not split into one "
                         "orchestrator plus the specialists it names")

    def test_every_skill_is_listed_in_the_readme(self):
        """A skill that exists but is not in the README table is invisible.

        The README is the pack's index, so every folder under skills/ has
        to appear in it.
        """
        import re
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            readme = fh.read()
        listed = set(re.findall(r"^\| `(ig-[a-z-]+)` \|", readme, re.M))
        actual = {d for d in os.listdir(os.path.join(ROOT, "skills"))
                  if os.path.isdir(os.path.join(ROOT, "skills", d))}
        self.assertEqual(actual - listed, set(),
                         f"skills missing from the README: "
                         f"{sorted(actual - listed)}")
        self.assertEqual(listed - actual, set(),
                         f"README lists skills that do not exist: "
                         f"{sorted(listed - actual)}")

    def test_the_readme_package_counts_match_the_repo(self):
        """Every count the README states about the pack has to be true.

        The numbers are claims: how many brand memory files there are, how
        many tools, how many tests. A reader takes them at face value, so
        they are checked against what is actually in the repository.
        """
        import re
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as fh:
            readme = fh.read()

        def count_dirs(*parts):
            path = os.path.join(ROOT, *parts)
            return len([d for d in os.listdir(path)
                        if os.path.isdir(os.path.join(path, d))])

        def count_files(*parts):
            path = os.path.join(ROOT, *parts)
            total = 0
            for _, _, files in os.walk(path):
                total += len(files)
            return total

        tool_count = len([f for f in os.listdir(os.path.join(ROOT, "tools"))
                          if f.endswith(".py")])
        brand_memory = count_files("shared", "brand-memory")
        intelligence = count_dirs("intelligence")
        with open(os.path.join(ROOT, "intelligence", "scoring",
                               "dimensions.json"), encoding="utf-8") as fh:
            dimensions = len(json.load(fh)["scores"])
        with open(os.path.join(ROOT, "tests", "test_tools.py"),
                  encoding="utf-8") as fh:
            test_count = len(re.findall(r"^\s+def test_", fh.read(), re.M))

        claims = {
            r"^(\d+) files in `shared/brand-memory/`": brand_memory,
            r"^Content is scored on \*\*(\d+) independent dimensions\*\*":
                dimensions,
            r"^Around that sit (\d+) more specs": intelligence - 1,
            r"^(\d+) tools take the tables": 2,
            r"^(\d+) stages, every time": 7,
            r"^(\d+) tests over the (\d+) tools": (test_count, tool_count),
        }
        for pattern, expected in claims.items():
            match = re.search(pattern, readme, re.M)
            self.assertIsNotNone(match, f"README lost the count: {pattern}")
            if isinstance(expected, tuple):
                for got, want in zip(match.groups(), expected):
                    self.assertEqual(int(got), want,
                                     f"README says {got}, the repo has {want}")
            else:
                self.assertEqual(int(match.group(1)), expected,
                                 f"README says {match.group(1)}, the repo "
                                 f"has {expected}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
