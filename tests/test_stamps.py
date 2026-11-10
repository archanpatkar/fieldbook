"""The rules of stamps.py (core: Stamps), each tested on files in a temporary folder."""

import hashlib
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "fieldbook-bootstrap" / "scripts" / "stamps.py"


def load():
    spec = importlib.util.spec_from_file_location("stamps", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


stamps = load()

SECTIONS = """# Agents

Our own text.

<!-- fieldbook:begin how-we-work v0.5.0 -->

## How we work

- Read the book.

<!-- fieldbook:end how-we-work -->

<!-- fieldbook:begin asking-judgment v0.5.0 -->

## How we ask for judgment

- Recommend.

<!-- fieldbook:end asking-judgment -->
"""


class StampedFiles(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = Path(self.folder.name) / "book.md"
        self.path.write_text("# A template\n\nWith lines.\n")

    def tearDown(self):
        self.folder.cleanup()

    def test_a_file_without_a_stamp_counts_as_unstamped(self):
        self.assertEqual(stamps.state(self.path), "unstamped")

    def test_a_stamped_file_is_unedited(self):
        stamps.stamp(self.path, "assets/book.md", "0.5.0")
        self.assertEqual(stamps.state(self.path), "unedited")

    def test_an_edit_makes_it_edited(self):
        stamps.stamp(self.path, "assets/book.md", "0.5.0")
        self.path.write_text(self.path.read_text() + "One more line.\n")
        self.assertEqual(stamps.state(self.path), "edited")

    def test_restamping_keeps_one_stamp_and_the_text(self):
        stamps.stamp(self.path, "assets/book.md", "0.5.0")
        stamps.stamp(self.path, "assets/book.md", "0.5.1")
        text = self.path.read_text()
        self.assertEqual(text.count("fieldbook:installed"), 1)
        self.assertTrue(text.endswith("# A template\n\nWith lines.\n"))
        self.assertIn(" v0.5.1 ", text.splitlines()[0])

    def test_the_hash_is_the_shell_fallbacks(self):
        # tail -n +2 <file> | shasum -a 256 | cut -c1-12: everything after the first line.
        stamps.stamp(self.path, "assets/book.md", "0.5.0")
        after_first_line = self.path.read_bytes().split(b"\n", 1)[1]
        expected = hashlib.sha256(after_first_line).hexdigest()[:12]
        self.assertIn(f"sha:{expected}", self.path.read_text().splitlines()[0])


class HashedSections(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = Path(self.folder.name) / "AGENTS.md"
        self.path.write_text(SECTIONS)

    def tearDown(self):
        self.folder.cleanup()

    def test_sections_without_hashes_are_unhashed(self):
        self.assertEqual(
            stamps.sections(self.path),
            [("how-we-work", "unhashed"), ("asking-judgment", "unhashed")],
        )

    def test_hashing_makes_every_section_unedited_and_changes_only_markers(self):
        stamps.sections(self.path, write=True)
        self.assertEqual(
            stamps.sections(self.path),
            [("how-we-work", "unedited"), ("asking-judgment", "unedited")],
        )
        without_hashes = "\n".join(
            line.split(" sha:")[0] + " -->" if " sha:" in line else line
            for line in self.path.read_text().splitlines()
        )
        self.assertEqual(without_hashes + "\n", SECTIONS)

    def test_an_edit_marks_only_its_section(self):
        stamps.sections(self.path, write=True)
        self.path.write_text(self.path.read_text().replace("- Recommend.", "- Recommend first."))
        self.assertEqual(
            stamps.sections(self.path),
            [("how-we-work", "unedited"), ("asking-judgment", "edited")],
        )

    def test_text_outside_the_markers_is_never_hashed(self):
        stamps.sections(self.path, write=True)
        self.path.write_text(self.path.read_text().replace("Our own text.", "Our text, changed."))
        self.assertEqual({state for _, state in stamps.sections(self.path)}, {"unedited"})

    def test_a_section_hash_is_the_shell_fallbacks(self):
        # sed -n '/begin s /,/end s /p' | sed '1d;$d': the lines strictly between the markers.
        stamps.sections(self.path, write=True)
        lines = self.path.read_text().splitlines(keepends=True)
        begin = next(i for i, l in enumerate(lines) if "begin how-we-work" in l)
        end = next(i for i, l in enumerate(lines) if "end how-we-work" in l)
        expected = hashlib.sha256("".join(lines[begin + 1:end]).encode()).hexdigest()[:12]
        self.assertIn(f"sha:{expected}", lines[begin])


if __name__ == "__main__":
    unittest.main()
