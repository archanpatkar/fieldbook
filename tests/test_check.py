"""The gate's checks: each passes on a copy of this repository, and fails on a copy broken for it.

Each test copies the committed parts of the repository (not tests/, so the copy's gate does not
run these tests again) into a temporary folder, breaks one thing, and runs the copy's gate.
"""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COPIED = ["README.md", "AGENTS.md", "docs", "skills", "scripts"]


def committed_only(folder, names):
    """Skip what is never committed: an explorations folder's drafts (its README is committed)."""
    skipped = {"__pycache__"}
    if Path(folder).name == "explorations":
        skipped |= {name for name in names if name != "README.md"}
    return skipped


class Gate(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.repo = Path(self.folder.name)
        for name in COPIED:
            source = ROOT / name
            if source.is_dir():
                shutil.copytree(source, self.repo / name, ignore=committed_only)
            else:
                shutil.copy(source, self.repo / name)

    def tearDown(self):
        self.folder.cleanup()

    def gate(self):
        result = subprocess.run(
            [sys.executable, "-I", str(self.repo / "scripts" / "check.py")],
            capture_output=True, text=True,
        )
        failed = re.findall(r"^FAIL  (.+)$", result.stdout, re.M)
        return result.returncode, failed

    def edit(self, path, old, new):
        target = self.repo / path
        text = target.read_text()
        self.assertIn(old, text, f"fixture: {path} no longer contains {old!r}")
        target.write_text(text.replace(old, new, 1))

    def assertFailsOnly(self, check):
        code, failed = self.gate()
        self.assertEqual(code, 1)
        self.assertEqual(failed, [check])

    def test_the_copy_passes(self):
        self.assertEqual(self.gate(), (0, []))

    def test_a_broken_link_fails(self):
        self.edit("docs/README.md", "## Kinds of document", "[gone](nowhere.md)\n\n## Kinds of document")
        self.assertFailsOnly("relative links resolve")

    def test_a_drifted_copy_fails(self):
        self.edit("skills/fieldbook-decide/references/core.md", "# Fieldbook core", "# Fieldbook core, drifted")
        self.assertFailsOnly("template copies are identical")

    def test_a_second_version_fails(self):
        self.edit("skills/fieldbook-audit/SKILL.md", 'version: "', 'version: "9.')
        self.assertFailsOnly("one version for the suite")

    def test_a_placeholder_left_fails(self):
        self.edit("docs/how-we-work.md", "# How we work", "# How we work {{owner}}")
        self.assertFailsOnly("no placeholders in installed docs")

    def test_a_stale_index_fails(self):
        self.edit("docs/books/gate-check/README.md", "- Landed ", "- Landed, edited, ")
        self.assertFailsOnly("the books index is what the books say")

    def test_a_plan_status_that_disagrees_with_its_entry_fails(self):
        self.edit("docs/books/gate-check/plans/write-the-check-script.md", "- landed —", "- merged —")
        self.assertFailsOnly("plan Status matches its entry")


if __name__ == "__main__":
    unittest.main()
