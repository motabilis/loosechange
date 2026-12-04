# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Check that each sample skill's front matter is well formed.

This checks structure only: it does not test how an agent behaves.
"""
import re
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = sorted(path.parent for path in HERE.glob("*/SKILL.md"))
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def front_matter(text: str) -> dict[str, str]:
    """Parse the simple `key: value` front matter between the --- lines."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("SKILL.md must start with ---")
    end = lines.index("---", 1)
    fields = {}
    for line in lines[1:end]:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


class SkillFrontMatterTest(unittest.TestCase):
    def test_all_five_skills_are_present(self):
        self.assertEqual(
            [skill.name for skill in SKILLS],
            ["change-brief", "examine-change", "owner-handoff", "revise-the-method", "smallest-useful-change"],
        )

    def test_front_matter(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                fields = front_matter((skill / "SKILL.md").read_text(encoding="utf-8"))
                self.assertEqual(set(fields), {"name", "description"})
                self.assertEqual(fields["name"], skill.name)
                self.assertRegex(fields["name"], NAME)
                self.assertLessEqual(len(fields["name"]), 64)
                self.assertTrue(fields["description"])
                self.assertLessEqual(len(fields["description"]), 1024)
                self.assertIn("Use when", fields["description"])

    def test_skills_are_self_contained(self):
        # A skill is copied on its own, so it must not link outside its folder.
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                text = (skill / "SKILL.md").read_text(encoding="utf-8")
                self.assertNotIn("](../", text)

    def test_every_skill_says_when_it_is_done(self):
        for skill in SKILLS:
            with self.subTest(skill=skill.name):
                self.assertIn("## Done when", (skill / "SKILL.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
