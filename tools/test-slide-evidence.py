"""Regression checks for slide evidence and numbered headings."""

import runpy
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

validator = runpy.run_path(str(Path(__file__).with_name("validate-slide-evidence.py")))
check_ids = validator["check_ids"]
check_deck = validator["check_deck"]
MARKUP = "".join(
    f'<section data-slide id="{name}"><div class="slide-index">{number}</div></section>'
    for name, number in (("first", "01"), ("middle", "12"), ("last", "23"))
)


class ExcerptTests(unittest.TestCase):
    def test_inline_omission(self):
        with TemporaryDirectory() as directory:
            deck = Path(directory)
            (deck / "fixtures").mkdir()
            (deck / "fixtures/router.ts").write_text(
                "createRouter({ routes: [home, detail], })", encoding="utf-8"
            )
            excerpt = (
                '<pre data-excerpt data-source="fixture:router.ts">'
                'createRouter({\n  routes: [ <span class="c">/* omitted */</span> ],\n})</pre>'
            )
            index = deck / "index.html"
            index.write_text(excerpt, encoding="utf-8")
            self.assertEqual(check_deck(directory), [])
            for token, typo in (("routes", "routez"), ("],", "];")):
                with self.subTest(token=token):
                    index.write_text(excerpt.replace(token, typo), encoding="utf-8")
                    self.assertIn("does not match 'router.ts'", "\n".join(check_deck(directory)))


class HeadingTests(unittest.TestCase):
    def test_stale_numbers(self):
        for heading, mismatch in (
            ("slide 99 footnote (#first)", "#first is slide 01"),
            ("slides 01 and 99 (#first) (#middle)", "#middle is slide 12"),
            ("slides 01 and 99 (#first), (#middle)", "#middle is slide 12"),
            ("slides 01 and 99 (#first) and (#middle)", "#middle is slide 12"),
            ("slides 01, 12, and 99 (#first) (#middle) (#last)", "#last is slide 23"),
        ):
            with self.subTest(heading=heading):
                problems, _ = check_ids("test", MARKUP, "### Example — " + heading)
                self.assertIn(mismatch, "\n".join(problems))

    def test_missing_anchor(self):
        problems, _ = check_ids("test", MARKUP, "### Example — slides 01 and 12 (#first)")
        self.assertIn("2 slides but provides fewer anchors (1)", "\n".join(problems))

    def test_valid_headings(self):
        for heading in (
            "slide 1 footnote (#first)",
            "slides 01 and 12 (#first) (#middle)",
            "slides 01 and 12 (#first), (#middle)",
            "slides 01 and 12 (#first) and (#middle)",
            "slides 01, 12, and 23 (#first) (#middle) (#last)",
            "What the slides abbreviate — (#first) (#middle)",
        ):
            with self.subTest(heading=heading):
                problems, _ = check_ids("test", MARKUP, "### Example — " + heading)
                self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
