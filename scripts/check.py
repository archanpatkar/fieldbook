"""The gate: checks the suite and this repository's docs hold together.

Run from anywhere: python3 -I scripts/check.py
Exits 0 when every check passes, 1 with one line per finding otherwise.
"""

import filecmp
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
BOOTSTRAP_DOCS = SKILLS / "fieldbook-bootstrap" / "assets" / "docs"

# Templates shipped by more than one skill: each skill stays self-contained, so the copies must
# stay identical. Paths are relative to skills/.
COPIES = [
    ("fieldbook-manage/assets/books/README.md", "fieldbook-bootstrap/assets/docs/books/README.md"),
    ("fieldbook-manage/assets/books/templates/book.md", "fieldbook-bootstrap/assets/docs/books/templates/book.md"),
    ("fieldbook-manage/assets/books/templates/plan.md", "fieldbook-bootstrap/assets/docs/books/templates/plan.md"),
    ("fieldbook-manage/assets/books/templates/history-entry.md", "fieldbook-bootstrap/assets/docs/books/templates/history-entry.md"),
    ("fieldbook-decide/assets/adr/README.md", "fieldbook-bootstrap/assets/docs/adr/README.md"),
    ("fieldbook-decide/assets/adr/template.md", "fieldbook-bootstrap/assets/docs/adr/template.md"),
    ("fieldbook-archive/assets/books/archive/README.md", "fieldbook-bootstrap/assets/docs/books/archive/README.md"),
    ("fieldbook-archive/references/core.md", "fieldbook-bootstrap/references/core.md"),
    ("fieldbook-audit/references/core.md", "fieldbook-bootstrap/references/core.md"),
    ("fieldbook-decide/references/core.md", "fieldbook-bootstrap/references/core.md"),
    ("fieldbook-lexicon/references/core.md", "fieldbook-bootstrap/references/core.md"),
    ("fieldbook-manage/references/core.md", "fieldbook-bootstrap/references/core.md"),
    ("fieldbook-parallel/references/core.md", "fieldbook-bootstrap/references/core.md"),
    ("fieldbook-archive/scripts/stamps.py", "fieldbook-bootstrap/scripts/stamps.py"),
    ("fieldbook-decide/scripts/stamps.py", "fieldbook-bootstrap/scripts/stamps.py"),
    ("fieldbook-lexicon/scripts/stamps.py", "fieldbook-bootstrap/scripts/stamps.py"),
    ("fieldbook-manage/scripts/stamps.py", "fieldbook-bootstrap/scripts/stamps.py"),
    ("fieldbook-decide/assets/books/templates/history-entry.md", "fieldbook-manage/assets/books/templates/history-entry.md"),
    ("fieldbook-parallel/assets/books/templates/history-entry.md", "fieldbook-manage/assets/books/templates/history-entry.md"),
]

LINK = re.compile(r"\]\(([^)\s]+)\)")
MARKER = re.compile(r"<!-- fieldbook:begin [a-z-]+ v(\d+\.\d+\.\d+)(?: sha:[0-9a-f]{12})? -->")
SKILL_VERSION = re.compile(r'^  version: "(\d+\.\d+\.\d+)"$', re.M)
RELEASE = re.compile(r"\*\*This release:\*\* (\d+\.\d+\.\d+)\.")


def rel(path):
    return path.relative_to(ROOT).as_posix()


def documents():
    """Every committed Markdown document: local explorations are left out."""
    for path in sorted(ROOT.rglob("*.md")):
        parts = path.relative_to(ROOT).parts
        if parts[0] in (".git", ".agents", ".claude") or "explorations" in parts[:-1]:
            continue
        yield path


def check_links():
    for path in documents():
        for target in LINK.findall(path.read_text()):
            target = target.split("#")[0]
            if not target or "://" in target or "<" in target or "{{" in target:
                continue
            if not (path.parent / target).exists():
                yield f"{rel(path)}: broken link {target}"


def check_copies():
    for left, right in COPIES:
        a, b = SKILLS / left, SKILLS / right
        missing = [p for p in (a, b) if not p.exists()]
        if missing:
            yield from (f"{rel(p)}: missing template copy" for p in missing)
        elif not filecmp.cmp(a, b, shallow=False):
            yield f"skills/{left} and skills/{right}: copies differ"


def check_versions():
    found = {}
    for path in sorted(SKILLS.glob("*/SKILL.md")):
        found[rel(path)] = SKILL_VERSION.findall(path.read_text())
    for path in (SKILLS / "fieldbook-bootstrap/assets/AGENTS-sections.md", ROOT / "AGENTS.md"):
        found[rel(path)] = MARKER.findall(path.read_text())
    readme = (ROOT / "README.md").read_text()
    found["README.md"] = RELEASE.findall(readme) + MARKER.findall(readme.replace("`", ""))

    release = found["README.md"][:1]
    if not release:
        yield "README.md: no '**This release:** x.y.z.' line"
        return
    for where, versions in found.items():
        if not versions:
            yield f"{where}: no version found"
        for version in versions:
            if version != release[0]:
                yield f"{where}: version {version}, but this release is {release[0]}"


def check_books_index():
    """The books index is what the books say (the index is a view)."""
    script = SKILLS / "fieldbook-manage" / "scripts" / "books_index.py"
    books = ROOT / "docs" / "books"
    result = subprocess.run(
        [sys.executable, "-I", str(script), str(books), "--check"], capture_output=True, text=True
    )
    if result.returncode != 0:
        yield f"{rel(books / 'README.md')}: not what the books say; run {rel(script)} docs/books"


PLAN_STATUS = re.compile(r"^- ([a-z ]+?)(?::| —)[^\n]*?\(\[entry\]\(([^)]+)\)\)", re.M)
KINDS = {"proposed", "taken up", "merged", "sent back", "landed", "set aside"}


def check_plan_status():
    """Each plan's Status links the entry of its latest move, and they agree."""
    for plan in sorted((ROOT / "docs" / "books").glob("*/plans/*.md")):
        status = "\n".join(section_text(plan.read_text(), "Status").split("\n- ")[:2])
        found = PLAN_STATUS.search(" ".join(status.split()).replace(" - ", "\n- "))
        if not found:
            yield f"{rel(plan)}: Status names no state with its entry"
            continue
        state, link = found.group(1), found.group(2)
        entry = (plan.parent / link).resolve()
        if state not in KINDS:
            yield f"{rel(plan)}: Status '{state}' is not a plan state"
        elif not entry.exists():
            continue  # the link check reports it
        else:
            kinds = [b[2:].strip() for b in section_text(entry.read_text(), "Status").splitlines()
                     if b.startswith("- ")]
            if len(kinds) < 2 or kinds[1] != state:
                yield f"{rel(plan)}: Status '{state}', but {rel(entry)} records '{kinds[1:2]}'"


def section_text(text, heading):
    match = re.search(rf"^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    return match.group(1).strip() if match else ""


def check_tests():
    """The scripts' tests pass. A copy without tests/ (as the tests make) skips this."""
    tests = ROOT / "tests"
    if not tests.is_dir():
        return
    result = subprocess.run(
        [sys.executable, "-I", "-m", "unittest", "discover", "-s", str(tests)],
        capture_output=True, text=True, cwd=ROOT,
    )
    if result.returncode != 0:
        summary = result.stderr.strip().splitlines()[-1] if result.stderr.strip() else "failed"
        yield f"tests/: {summary}; run python3 -I -m unittest discover -s tests"


def check_placeholders():
    for path in [ROOT / "AGENTS.md", *(p for p in documents() if p.is_relative_to(ROOT / "docs"))]:
        for number, line in enumerate(path.read_text().splitlines(), 1):
            if "{{" in line:
                yield f"{rel(path)}:{number}: placeholder left: {line.strip()}"


CHECKS = [
    ("relative links resolve", check_links),
    ("template copies are identical", check_copies),
    ("one version for the suite", check_versions),
    ("no placeholders in installed docs", check_placeholders),
    ("the books index is what the books say", check_books_index),
    ("plan Status matches its entry", check_plan_status),
    ("the scripts' tests pass", check_tests),
]


def main():
    failed = 0
    for name, check in CHECKS:
        findings = list(check())
        print(f"{'FAIL' if findings else 'pass'}  {name}")
        for finding in findings:
            print(f"      {finding}")
        failed += bool(findings)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
