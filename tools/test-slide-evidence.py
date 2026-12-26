"""Regression checks for numbered headings in sources.md."""

import runpy
import unittest
from pathlib import Path

check_ids = runpy.run_path(str(Path(__file__).with_name("validate-slide-evidence.py")))["check_ids"]
MARKUP = "".join(
    f'<section data-slide id="{name}"><div class="slide-index">{number}</div></section>'
    for name, number in (("first", "01"), ("middle", "12"), ("last", "23"))
)


class HeadingTests(unittest.TestCase):
    def test_stale_numbers(self):
        for heading, mismatch in (
            ("slide 99 footnote (#first)", "#first is slide 01"),
            ("slides 01 and 99 (#first) (#middle)", "#middle is slide 12"),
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
            "slides 01, 12, and 23 (#first) (#middle) (#last)",
            "What the slides abbreviate — (#first) (#middle)",
        ):
            with self.subTest(heading=heading):
                problems, _ = check_ids("test", MARKUP, "### Example — " + heading)
                self.assertEqual(problems, [])


if __name__ == "__main__":
    unittest.main()
