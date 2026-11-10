"""The rules of books_index.py (core: Views), each tested on books in a temporary folder."""

import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "fieldbook-manage" / "scripts" / "books_index.py"


def load():
    spec = importlib.util.spec_from_file_location("books_index", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


books_index = load()

INDEX = """# Books

Each line below repeats its book's one-line Status.

## Landed

- none yet

## Partly landed

- none yet

## Taken up

Taken up, with nothing landed yet.

- none yet

## Proposed

- none yet

## Splits and joins

Recorded here as they happen.
"""


def book(title, status, landed="none yet", merged="none", taken_up="none", next_="none"):
    return f"""# {title}

## Status

- Proposed by someone
- {status}

## Where it stands

**Landed**

- {landed}

**Merged**

- {merged}

**Taken up**

- {taken_up}

**Next**

- {next_}
"""


class Books(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.books = Path(self.folder.name)
        (self.books / "README.md").write_text(INDEX)

    def tearDown(self):
        self.folder.cleanup()

    def add(self, name, text):
        (self.books / name).mkdir()
        (self.books / name / "README.md").write_text(text)

    def section_of(self, name):
        return books_index.state((self.books / name / "README.md").read_text())

    def test_nothing_landed_nothing_moving_is_proposed(self):
        self.add("a", book("A", "Proposed", next_="a plan"))
        self.assertEqual(self.section_of("a"), "Proposed")

    def test_something_merged_nothing_landed_is_taken_up(self):
        self.add("a", book("A", "Merged", merged="a plan"))
        self.assertEqual(self.section_of("a"), "Taken up")

    def test_something_landed_something_next_is_partly_landed(self):
        self.add("a", book("A", "Partly", landed="one plan", next_="another"))
        self.assertEqual(self.section_of("a"), "Partly landed")

    def test_all_landed_is_landed(self):
        self.add("a", book("A", "Landed", landed="one plan"))
        self.assertEqual(self.section_of("a"), "Landed")

    def test_a_set_aside_book_leaves_the_index(self):
        self.add("a", book("A", "Set aside: joined into b"))
        self.add("b", book("B", "Proposed"))
        sections = books_index.lines_by_section(self.books)
        everything = "\n".join(line for lines in sections.values() for line in lines)
        self.assertNotIn("[A]", everything)
        self.assertIn("[B]", everything)

    def test_lines_repeat_the_status_line_sorted_by_title(self):
        self.add("zed", book("Zed", "Proposed; two plans"))
        self.add("alpha", book("Alpha", "Proposed; one plan"))
        self.assertEqual(
            books_index.lines_by_section(self.books)["Proposed"],
            ["- [Alpha](alpha/) — Proposed; one plan", "- [Zed](zed/) — Proposed; two plans"],
        )

    def test_templates_and_archive_are_not_books(self):
        self.add("templates", book("Template", "Proposed"))
        self.add("archive", book("Archive", "Proposed"))
        self.assertEqual(books_index.lines_by_section(self.books)["Proposed"], ["- none yet"])

    def test_rebuilding_keeps_other_text_and_changes_nothing_twice(self):
        self.add("a", book("A", "Landed", landed="one plan"))
        once = books_index.rebuild(INDEX, books_index.lines_by_section(self.books))
        twice = books_index.rebuild(once, books_index.lines_by_section(self.books))
        self.assertEqual(once, twice)
        self.assertIn("Taken up, with nothing landed yet.", once)
        self.assertIn("Recorded here as they happen.", once)
        self.assertIn("- [A](a/) — Landed", once)

    def test_check_fails_on_a_stale_index_and_passes_once_rebuilt(self):
        self.add("a", book("A", "Landed", landed="one plan"))
        run = lambda *extra: subprocess.run(
            [sys.executable, "-I", str(SCRIPT), str(self.books), *extra], capture_output=True
        ).returncode
        self.assertEqual(run("--check"), 1)
        self.assertEqual(run(), 0)
        self.assertEqual(run("--check"), 0)


if __name__ == "__main__":
    unittest.main()
