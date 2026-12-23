"""Checks that every skill folder works when it is installed on its own."""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKILLS = sorted(p.parent for p in (ROOT / "skills").glob("*/SKILL.md"))
SPEC_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


class Package(unittest.TestCase):
    def test_copies_match_the_originals(self):
        done = subprocess.run([sys.executable, str(ROOT / "scripts" / "sync.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)

    def test_frontmatter_follows_the_agent_skills_spec(self):
        self.assertEqual(len(SKILLS), 3)
        for skill in SKILLS:
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            head = text.split("\n---\n")[0].removeprefix("---\n")
            fields = dict(re.findall(r"^([a-z-]+): (.+)$", head, re.M))
            self.assertLessEqual(set(fields), SPEC_FIELDS)
            self.assertEqual(fields["name"], skill.name)
            self.assertRegex(skill.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertLessEqual(len(fields["description"].strip('"')), 1024)
            self.assertLessEqual(len(fields["compatibility"]), 500)
            self.assertLess(text.count("\n"), 500)

    def test_no_skill_depends_on_one_agent(self):
        for page in list((ROOT / "skills").rglob("*.md")) + list((ROOT / "shared").glob("*.md")):
            self.assertNotRegex(page.read_text(encoding="utf-8"), r"CLAUDE_|\$ARGUMENTS|\bClaude\b|\bCodex\b|\bCursor\b", page)

    def test_each_folder_works_alone(self):
        for skill in SKILLS:
            with tempfile.TemporaryDirectory() as temp:
                alone = pathlib.Path(temp).resolve() / skill.name
                shutil.copytree(skill, alone)
                for page in alone.rglob("*.md"):
                    for link in re.findall(r"\]\(([^)\s#]+)", page.read_text(encoding="utf-8")):
                        if not link.startswith("http"):
                            target = (page.parent / link).resolve()
                            self.assertTrue(target.is_file() and alone in target.parents, "%s -> %s" % (page, link))
                calc = str(alone / "scripts" / "cre_calc.py")
                table = re.findall(r"^\| `([a-z-]+)` \|", (alone / "SKILL.md").read_text(encoding="utf-8"), re.M)
                self.assertTrue(table)
                for command in table:
                    sample = subprocess.run([sys.executable, "-B", calc, "example", command], capture_output=True, text=True, cwd=temp)
                    done = subprocess.run([sys.executable, "-B", calc, command, "-"], input=sample.stdout,
                                          capture_output=True, text=True, cwd=temp)
                    self.assertEqual(done.returncode, 0, done.stderr)


if __name__ == "__main__":
    unittest.main()
